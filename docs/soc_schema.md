# Auth0 SOC schema (gold)

`cdl.auth0.auth0_soc_gold` is the one table the SOC queries and Splunk receives: one row per Auth0 event, deduplicated, with sensitive values tokenized or removed. Built by `sql/30_auth0_soc_gold.sql` from the base table in `sql/01_auth0_events_view.sql`.

- **Status:** `live` = populated today from Auth0 data; `planned` = column exists but stays NULL until the enrichment source is added.
- **Tier:** C1 internal, C2 confidential identifier (restricted index), C3 pseudonymized personal data. No C4 (secret) data is in this table.
- **Bronze source:** column in `cdl.auth0.bronze_auth0`; `details.x` means parsed from `detail_data_details`.

## When

| Field | Type | Bronze source | Tier | Status | Why the analyst needs it |
|---|---|---|---|---|---|
| `event_time` | timestamp | `detail_data_date` | C1 | live | Timeline; Splunk `_time` |
| `ingest_time` | timestamp | first `_z_ts_received` | C1 | live | When the CDL received it |
| `ingest_lag_sec` | bigint | derived | C1 | live | Rules out pipeline delay during an investigation |
| `delivery_count` | bigint | count per `log_id` | C1 | live | Keeps evidence of EventBridge redeliveries after dedupe |

## What happened

| Field | Type | Bronze source | Tier | Status | Why |
|---|---|---|---|---|---|
| `log_id` | string | `detail_data_log_id` | C1 | live | Unique event ID; pivot back to the raw record |
| `event_code` | string | `detail_data_type` | C1 | live | Auth0 event type (`s`, `fp`, `sapi`…) |
| `event_name` | string | event catalog | C1 | live | Readable description |
| `event_category` | string | event catalog | C1 | live | authentication, mfa, token_exchange, admin_change, attack_protection, account_management, system |
| `outcome` | string | event catalog | C1 | live | success / failure / blocked / warning / info |
| `cim_datamodel` | string | event catalog | C1 | live | Splunk CIM model (Authentication, Change) |
| `cim_action` | string | derived | C1 | live | CIM `action` (success/failure, created/modified/deleted/read) |
| `auth_flow` | string | derived from code | C1 | live | interactive_login, password_grant, client_credentials, refresh_token, mfa… |
| `severity` | string | catalog priority | C1 | live | Triage order (high / medium / low) |
| `reason` | string | `details.error.message`, `detail_data_description` | C1 | live | Why it failed. Emails, phones, SSNs, JWTs and tokens are redacted |

## Who

| Field | Type | Bronze source | Tier | Status | Why |
|---|---|---|---|---|---|
| `user_key` | string | salted hash of `detail_data_user_name`, else `detail_data_user_id` | C3 | live | One pivot per person across all events |
| `user_masked` | string | `detail_data_user_name` | C3 | live | Readable hint (`j***@example.com`) without the raw value |
| `user_domain` | string | `detail_data_user_name` | C3 | live | Corporate vs consumer accounts |
| `user_id` | string | `detail_data_user_id` | C2 | live | Auth0 user ID. If it embeds an email (enterprise connections), the part after the last `\|` is hashed |
| `actor_type` | string | derived | C1 | live | user, admin or service (M2M) |
| `actor_key` | string | `details.request.auth.user.user_id`, else `detail_data_client_id` | C2 | live | Who made an admin change (person or M2M client) |
| `admin_actor_id` | string | `details.request.auth.user.user_id` | C2 | live | Human admin behind a change |
| `connection`, `strategy`, `connection_type` | string | `detail_data_connection`, `_strategy`, `_strategy_type` | C1 | live | Database, social or enterprise SSO |

## From where

| Field | Type | Bronze source | Tier | Status | Why |
|---|---|---|---|---|---|
| `src_ip` | string | `detail_data_ip` | C2 | live | Main pivot |
| `ip_prefix` | string | derived (/24 IPv4, /64 IPv6) | C2 | live | Groups addresses from one network |
| `client_ip` | string | `detail_data_client_ip` | C2 | live | Original client behind a proxy |
| `geo_country`, `geo_region` | string | `location_info_country_code`, `_subdivision_code` | C2 | live | Impossible travel, unexpected countries |
| `asn`, `isp` | string | ASN database | C2 | planned | Hosting provider vs residential |
| `ip_reputation` | string | threat-intel feed | C1 | planned | Known bad infrastructure |
| `is_tor_vpn` | boolean | Tor exit / VPN list | C1 | planned | Anonymized access |
| `user_agent` | string | `detail_data_user_agent` | C2 | live | Client software |
| `ua_browser`, `ua_os` | string | parsed `user_agent` | C2 | live | Device context |
| `ua_is_automation` | boolean | parsed `user_agent` | C1 | live | Scripts and bots (curl, python…) |
| `tls_ja3`, `tls_ja4` | string | `security_context_ja3`, `_ja4` | C2 | live | Client TLS fingerprint |

## To what

| Field | Type | Bronze source | Tier | Status | Why |
|---|---|---|---|---|---|
| `tenant_name`, `environment_name` | string | `detail_data_tenant_name`, `_environment_name` | C1 | live | Prod vs non-prod |
| `app_client_id`, `app_name` | string | `detail_data_client_id`, `_client_name` | C1 | live | Which application |
| `app_criticality` | string | app inventory (tracker) | C1 | planned | Severity bump for crown-jewel apps |
| `app_phi_scope` | string | app inventory (tracker) | C1 | planned | Patient-facing apps need stricter handling |
| `api_audience`, `scope` | string | `detail_data_audience`, `_scope` | C1 | live | What access was granted |
| `dest_host` | string | `detail_data_hostname` | C1 | live | Login domain used |
| `sdk_name`, `sdk_version` | string | `detail_data_auth0_client_name`, `_version` | C1 | live | Unusual SDKs suggest scripted abuse |

## How and risk

| Field | Type | Bronze source | Tier | Status | Why |
|---|---|---|---|---|---|
| `mfa_used` | boolean | `details.prompts[].performed_amr`, MFA events | C1 | live | Did MFA happen on this login |
| `mfa_factor` | string | `details.authenticator.type` | C1 | live | push, sms, otp, webauthn… |
| `risk_confidence`, `risk_untrusted_ip`, `risk_new_device`, `risk_impossible_travel` | string | `details.riskAssessment` | C1 | live (needs Adaptive MFA) | Auth0's own risk verdict. **low = risky** |
| `protection_action` | string | Attack Protection event codes | C1 | live | What Attack Protection did |
| `is_new_ip_for_user` | boolean | derived from login history | C1 | live | Account takeover signal |
| `is_new_country_for_user` | boolean | derived from login history | C1 | live | Account takeover signal |
| `is_first_login_for_user` | boolean | derived from login history | C1 | live | No history yet: treat new-IP/country flags with care |

## Admin changes

| Field | Type | Bronze source | Tier | Status | Why |
|---|---|---|---|---|---|
| `api_method` | string | `details.request.method` | C1 | live | create / modify / delete / read |
| `api_path` | string | `details.request.path` (redacted) | C1 | live | Exactly what was changed; emails in query strings are redacted |
| `api_status` | int | `details.response.statusCode` | C1 | live | Did the change succeed |
| `change_object` | string | derived from `api_path` | C1 | live | application, connection, role, user, log_stream, security_policy, mfa_policy, code… |
| `accessed_secrets` | string | `details.accessedSecrets` | C1 | live | Which secrets a read returned |

## Correlation and routing

| Field | Type | Bronze source | Tier | Status | Why |
|---|---|---|---|---|---|
| `session_id` | string | `details.session_id` | C2 | live | Ties events of one login session |
| `tracking_id` | string | `detail_data_tracking_id` | C2 | live | Auth0 transaction tracking |
| `eb_id` | string | `id` | C1 | live | EventBridge envelope ID |
| `pii_leak` | boolean | derived | C1 | live | A text column still looks like an email, JWT or bearer token after redaction |
| `forward_to_splunk` | boolean | derived | C1 | live | `false` for `resource_cleanup` (housekeeping noise) and for any row with `pii_leak`. Splunk export must filter on it |

## How sensitive values are handled

| Data | Handling | Where |
|---|---|---|
| Username (email, phone, username) | Salted SHA-256 (`user_key`) plus masked hint (`user_masked`) | Base table |
| Email embedded in `user_id`, `admin_actor_id`, `actor_key` | Connection prefix kept, rest hashed | Base table, `user_id` expression |
| Free text: `description`, `error_message`, `api_path` | `redact_pii()`: JWTs, bearer tokens, emails, SSNs, phone numbers replaced with `[REDACTED_*]` | Base table |
| Passwords, OTPs, secrets, request/response bodies | Never parsed into any column | Base table |
| Anything redaction missed | `pii_leak` re-scan of every text column; row held back from Splunk | Gold table, DQ-14 |

## Never in this table

`_z_raw` and the other `_z_*` columns, raw `details`, request/response/body objects, raw usernames and emails, city, latitude and longitude. They stay in bronze or the base table for forensics only.

## Notes

- Flags like `is_new_ip_for_user` are computed over the history available in the CDL. In the first weeks most logins look "new"; give them about 30 days of data before relying on them.
- When an enrichment source is added, fill the planned column in `30_auth0_soc_gold.sql`; no schema change is needed downstream.
