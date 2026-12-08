"""Auth0 event code -> normalized classification.

Source of truth for codes: github.com/auth0/auth0-log-schemas (171 schemas)
plus codes that appear only in the Auth0 log stream filter docs.
"""
import json, os

# Codes documented in Auth0 log-stream filter lists but without a schema file in the repo
DOC_ONLY = {
    "fapi": "Failed Management API operation",
    "fc": "Failed connector login",
    "coff": "AD/LDAP connector offline",
    "con": "AD/LDAP connector online",
    "admin_update_launch": "Auth0 update launched",
    "sys_os_update_start": "Auth0 OS update started",
    "sys_os_update_end": "Auth0 OS update ended",
    "sys_update_start": "Auth0 update started",
    "sys_update_end": "Auth0 update ended",
    "signup_pwd_leak": "Breached password used during signup",
    "limit_phone": "Phone message/voice limit reached",
}

AUTH = {"s","f","fp","fu","fc","fco","fcoa","scoa","fens","sens","w","ssa","fsa","slo","flo",
        "ss","fs","sdel","sdelsa","fdelsa","sd","fd","scv","cls","cs","pla","mfar",
        "oidc_backchannel_logout_failed","oidc_backchannel_logout_succeeded",
        "universal_logout_failed","universal_logout_succeeded","federated_logout_failed",
        "passkey_challenge_failed","passkey_challenge_started","organization_access_denied",
        "ciba_start_failed","ciba_start_succeeded","fpar","fdeac","fdeaz","fdecc"}
TOKEN = {"seacft","feacft","seccft","feccft","sede","fede","seoobft","feoobft","seotpft","feotpft",
         "sepft","fepft","fepotpft","sercft","fercft","sertft","fertft","ferrt","secte","fecte",
         "sdeleacft","fdeleacft","sepkoobft","sepkotpft","sepkrcft","seta","feta",
         "idjag_exchange_failed","idjag_exchange_succeeded","jwt_bearer_exchange_failed",
         "success_on_behalf_of_token_exchange","failed_on_behalf_of_token_exchange",
         "ciba_exchange_failed","ciba_exchange_succeeded","srrt"}
ATTACK = {"limit_mu","limit_wc","limit_sul","limit_delegation","limit_phone","limit_signup_otp",
          "pwd_leak","signup_pwd_leak","reset_pwd_leak","api_limit","api_limit_warning","acls_summary"}
ADMIN = {"sapi","mgmt_api_read","fapi","gd_tenant_update","gd_email_settings_update","gd_phone_settings_update",
         "kms_key_management_failure","kms_key_management_success","kms_key_state_changed",
         "ss_sso_failure","ss_sso_info","ss_sso_success","custom_domain_verification_failed","fcpro"}
SYSTEM = {"depnote","appi","resource_cleanup","acul_sdk_notice","actions_execution_failed",
          "rich_consents_access_error","wn","coff","con","admin_update_launch",
          "sys_os_update_start","sys_os_update_end","sys_update_start","sys_update_end",
          "flows_execution_completed","flows_execution_failed"}
# everything else that is not gd_* -> account / user lifecycle

INFO = {"pla","mfar","cls","cs","gd_start_auth","gd_start_enroll","passkey_challenge_started",
        "ciba_start_succeeded","acls_summary","appi","resource_cleanup","acul_sdk_notice","depnote",
        "kms_key_state_changed","ss_sso_info","directory_sync_started","ublkdu","coff","con",
        "admin_update_launch","sys_os_update_start","sys_os_update_end","sys_update_start","sys_update_end"}
WARN = {"w","wn","wum","api_limit_warning"}
BLOCKED = {"limit_mu","limit_wc","limit_sul","limit_delegation","limit_phone","limit_signup_otp",
           "pwd_leak","signup_pwd_leak","reset_pwd_leak","api_limit","gd_otp_rate_limit_exceed",
           "organization_access_denied"}
SUCCESS = {"sapi","mgmt_api_read","gd_tenant_update","gd_email_settings_update","gd_phone_settings_update",
           "gd_unenroll","gd_update_device_account","gd_auth_email_verification","organization_member_added","ublkdu"}
SUCCESS_WORDS = ("succeeded","success","succeed","completed","complete")
FAIL_WORDS = ("failed","failure","error","rejected","denied")

# Detection priority: P1 = direct alert candidates, P2 = correlation/threshold inputs
P1 = {"limit_wc","limit_mu","limit_sul","pwd_leak","signup_pwd_leak","reset_pwd_leak","ferrt",
      "gd_auth_rejected","gd_unenroll","gd_tenant_update","gd_phone_settings_update","gd_email_settings_update",
      "mgmt_api_read","sapi","fapi","gd_recovery_succeed","gd_recovery_failed","sdu","fcpro",
      "kms_key_state_changed","kms_key_management_failure","ublkdu","limit_phone","gd_otp_rate_limit_exceed",
      "organization_access_denied","ss_sso_success"}
P2 = {"s","f","fp","fu","ss","fs","seccft","feccft","sepft","fepft","sertft","fertft","gd_auth_failed",
      "gd_auth_succeed","gd_send_pn","gd_send_sms","gd_send_voice","gd_enrollment_complete","mfar","pla",
      "scp","fcp","scpr","sce","scpn","scu","fco","fcoa","api_limit","acls_summary","w","sui","si",
      "connected_accounts_connection_succeeded","my_account_authentication_method_succeeded","fsa","ssa"}


def category(code):
    if code in ATTACK: return "attack_protection"
    if code in ADMIN: return "admin_change"
    if code.startswith("gd_"): return "mfa"
    if code in TOKEN: return "token_exchange"
    if code in AUTH: return "authentication"
    if code in SYSTEM: return "system"
    return "account_management"


def outcome(code, desc=""):
    if code in BLOCKED: return "blocked"
    if code in SUCCESS: return "success"
    if code in WARN: return "warning"
    if code in INFO: return "info"
    lc = code.lower()
    if any(w in lc for w in FAIL_WORDS): return "failure"
    if any(w in lc for w in SUCCESS_WORDS): return "success"
    if lc.startswith("gd_send_"): return "success"
    if lc.startswith("f"): return "failure"
    if lc.startswith("s"): return "success"
    return "info"


def cim(code, cat):
    if cat in ("authentication", "token_exchange", "attack_protection") and code not in ("api_limit","api_limit_warning","acls_summary"):
        return "Authentication"
    if cat == "mfa":
        if code.startswith(("gd_auth","gd_recovery","gd_otp","gd_webauthn_challenge")): return "Authentication"
        if code.startswith(("gd_send_","gd_start_auth")): return ""  # MFA delivery telemetry, tag only
        return "Change"
    if cat in ("account_management", "admin_change"):
        return "Change"
    return ""


def ocsf(code, cat):
    if code in ("sapi", "mgmt_api_read", "fapi", "api_limit", "api_limit_warning"): return 6003  # API Activity
    if cim(code, cat) == "Authentication" or cat == "mfa" and cim(code, cat) == "": return 3002  # Authentication
    if cat in ("account_management", "mfa"): return 3001  # Account Change
    if cat == "admin_change": return 6003
    return 0  # Base Event


def build(schema_dir):
    rows = []
    for f in sorted(os.listdir(schema_dir)):
        code = f.replace(".schema.json", "")
        d = json.load(open(os.path.join(schema_dir, f)))
        rows.append((code, " ".join(d.get("description", "").split()), "schema"))
    have = {r[0] for r in rows}
    for c, d in DOC_ONLY.items():
        if c not in have:
            rows.append((c, d, "docs_only"))
    out = {}
    for code, desc, src in rows:
        cat = category(code)
        out[code] = {
            "event_code": code, "event_name": desc, "event_category": cat,
            "action": outcome(code, desc), "cim_datamodel": cim(code, cat),
            "ocsf_class_uid": ocsf(code, cat),
            "detection_priority": "P1" if code in P1 else ("P2" if code in P2 else "P3"),
            "source": src,
        }
    return out


if __name__ == "__main__":
    import sys, csv
    m = build(sys.argv[1])
    json.dump(m, open("event_map.json", "w"), indent=1)
    with open("auth0_event_catalog.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(next(iter(m.values())).keys()))
        w.writeheader(); [w.writerow(v) for v in m.values()]
    from collections import Counter
    print(len(m), Counter(v["event_category"] for v in m.values()))
    print(Counter(v["action"] for v in m.values()))
    print(Counter(v["detection_priority"] for v in m.values()))
