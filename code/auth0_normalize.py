"""Auth0 -> CDL silver/gold normalizer with compliance controls.

Pure-Python so it runs unchanged inside Databricks (mapInPandas / UDF on the
raw JSON string) and in local unit tests.

Pipeline position:  EventBridge -> Firehose -> S3 -> Auto Loader (bronze, raw, restricted)
                    -> normalize() (silver) -> gold export -> Splunk HEC
"""
import copy, hashlib, hmac, ipaddress, json, re
from datetime import datetime, timezone

PII_POLICY_VERSION = "auth0-pii-v1.0"
TOKEN_KEY_VERSION = "k1"  # bump on HMAC key rotation; tokens are not comparable across versions

# ---------------------------------------------------------------- classification
try:
    EVENT_MAP = json.load(open("event_map.json"))
except FileNotFoundError:  # in Databricks load from a lookup table instead
    EVENT_MAP = {}

# ---------------------------------------------------------------- sensitivity tiers
# C4 Restricted-Secret : never leaves bronze. Dropped in silver.
C4_DROP = [
    "details.body", "details.query", "details.code", "details.request.body", "details.response.body",
    "details.request.auth.credentials", "details.refresh_token", "details.access_token_jti",
    "details.token_thumbprint", "body", "query", "mtls_thumbprint_sha256",
]
# C3 Restricted-PII/PHI : tokenized (HMAC-SHA256) + optional masked display, raw value dropped.
C3_TOKENIZE = {
    # path in raw event               : output field name prefix
    "email": "email",
    "details.email": "email",
    "details.phone_number": "phone",
    "details.authenticator.phone_number": "mfa_phone",
    "details.enrollment.phone_number": "mfa_phone",
    "details.enrollment.name": "mfa_device_name",
    "details.invitation.invitee.email": "invitee_email",
    "details.invitation.inviter.name": "inviter_name",
    "details.request.auth.user.email": "actor_email",
    "details.request.auth.user.name": "actor_name",
}
# Captured from C4 containers BEFORE they are dropped (identity still needed for detection)
C4_CONTAINER_IDENTITY = {
    "details.body.email": "email", "details.body.newEmail": "new_email",
    "details.body.username": "target_username", "details.body.newUsername": "new_username",
    "details.body.oldUsername": "old_username", "details.body.phone_number": "phone",
    "details.body.new_phone_number": "new_phone", "details.body.old_phone_number": "old_phone",
    "details.query.email": "email", "details.query.username": "target_username",
}
# C2 Confidential-Identifier : retained (security index only), plus a reduced-precision copy.
# ip, client_ip, user_agent, user_id, identity_user_id, session_id, device_id, ja3, ja4

# ---------------------------------------------------------------- residual scanners
RX = {
    "email": re.compile(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}"),
    "phone": re.compile(r"(?<![\w.])\+\d[\d \-]{7,16}\d(?![\w.])"),
    "jwt": re.compile(r"eyJ[A-Za-z0-9_\-]{8,}\.[A-Za-z0-9_\-]{8,}\.[A-Za-z0-9_\-]{8,}"),
    "bearer": re.compile(r"(?i)bearer\s+[A-Za-z0-9._\-]{16,}"),
    "ssn": re.compile(r"(?<!\d)\d{3}-\d{2}-\d{4}(?!\d)"),
    "pan": re.compile(r"(?<!\d)(?:\d[ -]?){12,18}\d(?!\d)"),
}


def _luhn(num):
    d = [int(c) for c in re.sub(r"\D", "", num)][::-1]
    if not 13 <= len(d) <= 19:
        return False
    s = sum(d[0::2]) + sum(sum(divmod(2 * x, 10)) for x in d[1::2])
    return s % 10 == 0


def scrub_text(s):
    """Redact residual sensitive values in free text. Returns (text, hits)."""
    hits = []
    if not isinstance(s, str) or not s:
        return s, hits
    for name in ("jwt", "bearer", "email", "ssn", "phone"):
        if RX[name].search(s):
            hits.append(name)
            s = RX[name].sub(f"[REDACTED_{name.upper()}]", s)
    def pan_sub(m):
        if _luhn(m.group(0)):
            hits.append("pan")
            return "[REDACTED_PAN]"
        return m.group(0)
    s = RX["pan"].sub(pan_sub, s)
    return s, hits


# ---------------------------------------------------------------- helpers
def _get(d, path):
    cur = d
    for p in path.split("."):
        if not isinstance(cur, dict) or p not in cur:
            return None
        cur = cur[p]
    return cur


def _pop(d, path):
    parts = path.split(".")
    cur = d
    for p in parts[:-1]:
        if not isinstance(cur, dict) or p not in cur:
            return None
        cur = cur[p]
    return cur.pop(parts[-1], None) if isinstance(cur, dict) else None


def token(value, key):
    """Deterministic pseudonym. Same input -> same token across all events (correlation safe)."""
    if value in (None, ""):
        return None
    v = str(value).strip().lower()
    return "tok_" + hmac.new(key, v.encode(), hashlib.sha256).hexdigest()[:32]


def mask_identifier(v):
    if not v:
        return None
    v = str(v)
    if "@" in v:
        local, _, dom = v.partition("@")
        return (local[:1] + "***@" + dom) if local else "***@" + dom
    digits = re.sub(r"\D", "", v)
    if v.startswith("+") or (len(digits) >= 7 and len(digits) == len(v.replace(" ", "").replace("-", ""))):
        return "***" + digits[-2:]
    return v[:1] + "***"


def id_type(v):
    if not v:
        return None
    if "@" in str(v):
        return "email"
    if re.fullmatch(r"\+?[\d \-()]{7,}", str(v)):
        return "phone"
    return "username"


def truncate_ip(ip):
    try:
        a = ipaddress.ip_address(ip)
        net = ipaddress.ip_network(f"{ip}/{24 if a.version == 4 else 48}", strict=False)
        return str(net)
    except Exception:
        return None


def _epoch(iso):
    try:
        return datetime.fromisoformat(iso.replace("Z", "+00:00")).timestamp()
    except Exception:
        return None


# ---------------------------------------------------------------- main
def unwrap(raw):
    """Accept EventBridge envelope, Auth0 webhook item, or Management API /logs item."""
    evt = json.loads(raw) if isinstance(raw, (str, bytes)) else raw
    if isinstance(evt, dict) and isinstance(evt.get("detail"), dict) and "data" in evt["detail"]:
        env = {"eb_id": evt.get("id"), "eb_source": evt.get("source"),
               "eb_detail_type": evt.get("detail-type"), "eb_time": evt.get("time"),
               "eb_account": evt.get("account"), "eb_region": evt.get("region")}
        data = evt["detail"]["data"]
        data.setdefault("log_id", evt["detail"].get("log_id"))
        return data, env
    if isinstance(evt, dict) and "data" in evt and "log_id" in evt:  # webhook format
        return evt["data"], {}
    return evt, {}


def normalize(raw, key, ingest_time=None):
    data, env = unwrap(raw)
    work = copy.deepcopy(data)
    code = work.get("type") or "unknown"
    meta = EVENT_MAP.get(code, {})
    det = work.get("details") if isinstance(work.get("details"), dict) else {}
    hits = []

    out = {
        # --- time / provenance
        "event_time": work.get("date"),
        "_time": _epoch(work.get("date") or ""),
        "ingest_time": ingest_time or datetime.now(timezone.utc).isoformat(),
        "log_id": work.get("log_id"),
        "vendor": "Okta", "product": "Auth0",
        "tenant_name": work.get("tenant_name"),
        "environment_name": work.get("environment_name"),
        "schema_version": _get(work, "$event_schema.version"),
        **env,
        # --- classification
        "event_code": code,
        "event_name": meta.get("event_name"),
        "event_category": meta.get("event_category", "unknown"),
        "outcome": meta.get("action", "unknown"),  # success|failure|blocked|warning|info; CIM action derived in Splunk
        "cim_datamodel": meta.get("cim_datamodel", ""),
        "ocsf_class_uid": meta.get("ocsf_class_uid", 0),
        "detection_priority": meta.get("detection_priority", "P3"),
        "known_event_code": code in EVENT_MAP,
        # --- principal (C2 retained, C3 tokenized)
        "user_id": work.get("user_id") or None,
        "identity_user_id": work.get("identity_user_id") or None,
        "user_token": token(work.get("user_name"), key),
        "user_masked": mask_identifier(work.get("user_name")),
        "user_id_type": id_type(work.get("user_name")),
        "user_domain": (work.get("user_name") or "").partition("@")[2].lower() or None,
        "connection": work.get("connection") or None,
        "connection_id": work.get("connection_id") or None,
        "strategy": work.get("strategy") or None,
        "strategy_type": work.get("strategy_type") or None,
        "organization_id": work.get("organization_id") or None,
        "organization_name": work.get("organization_name") or None,
        "agent_id": work.get("agent_id"),
        # --- application / destination
        "app_client_id": work.get("client_id") or None,
        "app_name": work.get("client_name") or None,
        "app_is_first_party": work.get("client_is_first_party"),
        "dest_host": work.get("hostname") or None,
        "audience": work.get("audience"),
        "scope": " ".join(work["scope"]) if isinstance(work.get("scope"), list) else work.get("scope"),
        "sdk_name": _get(work, "auth0_client.name"),
        "sdk_version": _get(work, "auth0_client.version"),
        # --- network (C2)
        "src_ip": work.get("ip") or None,
        "src_ip_trunc": truncate_ip(work.get("ip")) if work.get("ip") else None,
        "client_ip": work.get("client_ip") or None,
        "user_agent": work.get("user_agent") or None,
        "is_mobile": work.get("is_mobile"),
        "tls_ja3": _get(work, "security_context.ja3"),
        "tls_ja4": _get(work, "security_context.ja4"),
        # --- session / correlation
        "session_id": det.get("session_id"),
        "transaction_id": det.get("transaction_id"),
        "device_id": det.get("device_id"),
        # --- MFA / risk
        "mfa_factor": _get(det, "authenticator.type"),
        "mfa_remember_browser": det.get("remember_browser"),
        "auth_amr": ",".join(sorted({a for p in (det.get("prompts") or []) if isinstance(p, dict)
                                     for a in (p.get("performed_amr") or [])})) or None,
        "risk_confidence": _get(det, "riskAssessment.confidence"),
        "risk_untrusted_ip": _get(det, "riskAssessment.assessments.UntrustedIP.confidence"),
        "risk_new_device": _get(det, "riskAssessment.assessments.NewDevice.confidence"),
        "risk_impossible_travel": _get(det, "riskAssessment.assessments.ImpossibleTravel.confidence"),
        "bot_requires_verification": det.get("requiresVerification"),
        "phone_risk_level": _get(det, "phone_risk_assessment.risk_level"),
        "refresh_token_family": det.get("familyId"),
        # --- admin / management API
        "api_method": _get(det, "request.method"),
        "api_path": _get(det, "request.path"),
        "api_status": _get(det, "response.statusCode"),
        "api_actor_user_id": _get(det, "request.auth.user.user_id"),
        "api_actor_strategy": _get(det, "request.auth.strategy"),
        "accessed_secrets": bool(det.get("accessedSecrets")) if "accessedSecrets" in det else None,
        # --- error
        "error_message": _get(det, "error.message"),
        "error_reason": _get(det, "error.reason"),
        "description": work.get("description"),
    }

    # identity values living inside C4 containers: capture as tokens before dropping
    for path, name in {**C4_CONTAINER_IDENTITY, **C3_TOKENIZE}.items():
        v = _get(work, path)
        if v not in (None, ""):
            out.setdefault(f"{name}_token", token(v, key))
            out.setdefault(f"{name}_masked", mask_identifier(v))

    # C4 drop + C3 drop (raw)
    dropped = []
    for path in C4_DROP + list(C3_TOKENIZE):
        if _pop(work, path) is not None:
            dropped.append(path)
    # metadata blobs anywhere in details are free-form: drop
    for k in ("user_metadata", "app_metadata", "session_metadata"):
        if _pop(work, f"details.{k}") is not None:
            dropped.append(f"details.{k}")
    # prompts carry user_name / identity per step
    for p in (_get(work, "details.prompts") or []):
        if isinstance(p, dict):
            for k in ("user_name", "identity"):
                if p.pop(k, None) is not None:
                    dropped.append(f"details.prompts[].{k}")

    # residual scan on every remaining free-text value
    def walk(o):
        if isinstance(o, dict):
            return {k: walk(v) for k, v in o.items()}
        if isinstance(o, list):
            return [walk(v) for v in o]
        if isinstance(o, str):
            t, h = scrub_text(o)
            hits.extend(h)
            return t
        return o

    for f in ("description", "error_message", "error_reason", "api_path"):
        out[f], h = scrub_text(out[f])
        hits.extend(h)
    det_clean = walk(work.get("details") or {})
    out["details_json"] = json.dumps(det_clean, separators=(",", ":"), sort_keys=True) if det_clean else None

    # compliance metadata
    c3_present = any(k.endswith("_token") for k in out if out[k]) or bool(out["user_token"])
    out["data_classification"] = "C3" if c3_present else ("C2" if out["src_ip"] or out["user_id"] else "C1")
    out["phi_context"] = None  # set by enrichment join: app_client_id -> app inventory phi_scope flag
    out["pii_policy_version"] = PII_POLICY_VERSION
    out["token_key_version"] = TOKEN_KEY_VERSION
    out["pii_fields_dropped"] = sorted(set(dropped)) or None
    out["residual_redactions"] = sorted(set(hits)) or None
    return {k: v for k, v in out.items() if v is not None}


# ---------------------------------------------------------------- gold-layer validation
GOLD_REQUIRED_ALL = ["log_id", "event_time", "_time", "event_code", "event_category", "outcome", "tenant_name"]
GOLD_REQUIRED_BY_CAT = {
    "authentication": ["src_ip", "app_client_id"],
    "token_exchange": ["src_ip", "app_client_id"],
    "attack_protection": [],
    "admin_change": [],
    "mfa": ["user_id"],
}
ALLOWED_PLAINTEXT = {"src_ip", "client_ip", "src_ip_trunc", "user_domain", "user_agent", "dest_host"}


def validate_gold(rec):
    """Returns list of violations. Empty list == pass."""
    v = []
    for f in GOLD_REQUIRED_ALL:
        if rec.get(f) in (None, ""):
            v.append(f"missing:{f}")
    for f in GOLD_REQUIRED_BY_CAT.get(rec.get("event_category"), []):
        if rec.get(f) in (None, ""):
            v.append(f"missing_expected:{f}")
    if rec.get("event_code") in ("sapi", "mgmt_api_read") and not rec.get("api_path"):
        v.append("missing_expected:api_path")
    for k, val in rec.items():
        if k in ALLOWED_PLAINTEXT or not isinstance(val, str):
            continue
        for name in ("email", "jwt", "bearer", "ssn"):
            m = RX[name].search(val)
            if m and "REDACTED" not in m.group(0):
                v.append(f"pii_leak:{name}:{k}")
        for m in RX["pan"].finditer(val):
            if _luhn(m.group(0)):
                v.append(f"pii_leak:pan:{k}")
    if not rec.get("known_event_code"):
        v.append("unknown_event_code")
    return v
