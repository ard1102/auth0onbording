import json, sys
sys.path.insert(0, "/home/claude/work")
from auth0_normalize import normalize, validate_gold, token, scrub_text

KEY = b"test-key-from-databricks-secret-scope"
T = "2026-12-02T16:00:00.000Z"

def eb(data):
    return {"version": "0", "id": "eb-1", "detail-type": "Auth0 log",
            "source": "aws.partner/auth0.com/acme-prod-abc123/auth0.logs",
            "account": "111122223333", "time": T, "region": "us-east-1",
            "detail": {"log_id": data["log_id"], "data": data}}

base = {"tenant_name": "acme-prod", "environment_name": "prod", "$event_schema": {"version": "1.0.0"},
        "date": T, "ip": "203.0.113.45", "user_agent": "Chrome 131.0.0 / Windows 10", "is_mobile": False,
        "client_id": "AbC123", "client_name": "Patient Portal", "hostname": "login.acme.com",
        "connection": "Username-Password-Authentication", "connection_id": "con_1", "strategy": "auth0",
        "strategy_type": "database"}

cases = {
 "s_risk": {**base, "type": "s", "log_id": "L1", "user_id": "auth0|u1", "user_name": "Jane.Doe@Example.com",
            "details": {"session_id": "sess1", "prompts": [{"name": "login", "user_name": "jane.doe@example.com",
                        "performed_amr": ["pwd", "mfa"], "identity": "u1"}],
                        "riskAssessment": {"confidence": "low", "assessments": {
                            "UntrustedIP": {"confidence": "high", "code": "not_found_on_deny_list"},
                            "NewDevice": {"confidence": "low", "code": "no_match"},
                            "ImpossibleTravel": {"confidence": "low", "code": "impossible_travel_from_last_login"}}}}},
 "fp": {**base, "type": "fp", "log_id": "L2", "user_id": "auth0|u1", "user_name": "jane.doe@example.com",
        "description": "Wrong email or password.", "security_context": {"ja3": "abc", "ja4": "t13d"},
        "details": {"error": {"message": "Wrong email or password.", "reason": None}}},
 "ss_signup_with_secrets": {**base, "type": "ss", "log_id": "L3", "user_id": "auth0|u2", "user_name": "bob@example.org",
        "details": {"body": {"email": "bob@example.org", "password": "*****", "given_name": "Bob",
                             "phone_number": "+13125550101", "user_metadata": {"dob": "1980-01-01", "card": "4111 1111 1111 1111"}}}},
 "sapi_client_update": {**base, "type": "sapi", "log_id": "L4", "user_id": "google-oauth2|admin1", "user_name": "",
        "description": "Update a client", "ip": "198.51.100.7",
        "details": {"accessedSecrets": ["client_secret"],
                    "request": {"method": "patch", "path": "/api/v2/clients/AbC123", "ip": "198.51.100.7",
                                "auth": {"user": {"user_id": "google-oauth2|admin1", "email": "admin@acme.com", "name": "Admin One"},
                                         "strategy": "jwt", "credentials": {"jti": "xyz"}},
                                "body": {"client_secret": "supersecretvalue", "callbacks": ["https://a"]}},
                    "response": {"statusCode": 200, "body": {"client_secret": "supersecretvalue"}}}},
 "mgmt_api_read": {**base, "type": "mgmt_api_read", "log_id": "L5", "user_id": "", "description": "Get client by id",
        "details": {"accessedSecrets": ["client_secret"], "request": {"method": "get", "path": "/api/v2/clients/AbC123",
                    "auth": {"user": {"email": "admin@acme.com"}}}, "response": {"statusCode": 200,
                    "body": {"client_secret": "eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiIxMjM0NTY3ODkwIn0.abcdefghijklmnop"}}}},
 "gd_auth_succeed": {**base, "type": "gd_auth_succeed", "log_id": "L6", "user_id": "auth0|u1", "user_name": "jane.doe@example.com",
        "details": {"authenticator": {"type": "sms", "phone_number": "+1 312-555-0199"},
                    "enrollment": {"phone_number": "+13125550199", "name": "Jane iPhone"}, "device_id": "dev1",
                    "request": {"body": {"code": "123456"}}}},
 "scp_email_in_details": {**base, "type": "scp", "log_id": "L7", "user_id": "auth0|u1", "user_name": "jane.doe@example.com",
        "description": "Password changed for jane.doe@example.com", "details": {"email": "jane.doe@example.com"}},
 "pwd_leak": {**base, "type": "pwd_leak", "log_id": "L8", "user_name": "victim@example.com", "description": "Blocked login with leaked password",
        "details": {}},
 "limit_mu": {**base, "type": "limit_mu", "log_id": "L9", "description": "IP blocked", "details": {"flow": "login"}},
 "unknown": {**base, "type": "brand_new_code", "log_id": "L10", "details": {"note": "call +13125550100 or ssn 123-45-6789"}},
}

fails = 0
for name, data in cases.items():
    rec = normalize(eb(json.loads(json.dumps(data))), KEY, ingest_time="2026-12-02T16:00:05Z")
    viol = validate_gold(rec)
    blob = json.dumps(rec)
    leaks = [s for s in ["supersecretvalue", "123456\"", "jane.doe@example.com", "Jane.Doe@Example.com", "bob@example.org",
                         "+13125550101", "4111 1111 1111 1111", "1980-01-01", "admin@acme.com", "Admin One",
                         "Jane iPhone", "+1 312-555-0199", "eyJhbGci", "123-45-6789", "victim@example.com"] if s in blob]
    print(f"--- {name}: code={rec['event_code']} cat={rec['event_category']} outcome={rec['outcome']} cim={rec.get('cim_datamodel')} class={rec['data_classification']}")
    print("    violations:", viol, "| raw-value leaks:", leaks)
    print("    dropped:", rec.get("pii_fields_dropped"), "| redactions:", rec.get("residual_redactions"))
    exp_unknown = name == "unknown"
    if leaks or (viol and not exp_unknown) or (exp_unknown and viol != ["unknown_event_code"]):
        fails += 1

# correlation: same identity -> same token regardless of case/whitespace
a = normalize(eb({**cases["s_risk"]}), KEY)["user_token"]
b = normalize(eb({**cases["fp"]}), KEY)["user_token"]
assert a == b == token("jane.doe@example.com", KEY), "token correlation broken"
print("\ncorrelation token stable:", a)
# dedupe key + sample record
print(json.dumps(normalize(eb(json.loads(json.dumps(cases["sapi_client_update"]))), KEY, "2026-12-02T16:00:05Z"), indent=1))
print("\nFAILED CASES:", fails)
sys.exit(1 if fails else 0)
