# Auth0 day-1 monitoring: data quality and threat use cases

Everything here runs on Auth0 events alone, from the first day of ingestion. IP reputation, Tor/VPN lists, ASN and HR data are not in the CDL yet; the backlog at the end lists what each enrichment adds later.

## How to run

1. Create the base table: `sql/01_auth0_events_view.sql`, a materialized view refreshed every 15 minutes. It dedupes EventBridge redeliveries, parses `details`, joins the event catalog and pseudonymizes usernames. Only its owner needs READ on the `cdl-auth0` secret scope.
2. Load `code/auth0_event_catalog.csv` as `cdl.auth0.event_catalog`.
3. Schedule `sql/10_data_quality_checks.sql` hourly and `sql/20_threat_use_cases.sql` at each query's window (15 min to 1 day).
4. Before promoting a detection to alerting, backtest it on the available history (widen its `INTERVAL`) and tune thresholds on 14 days of baseline.

## Data quality checks

| ID | Check | Fires when | Why it matters |
|---|---|---|---|
| DQ-01 | Heartbeat | A tenant/environment is silent for 30+ minutes | A paused stream or broken rule looks like "no attacks" |
| DQ-02 | Volume anomaly | Last hour is below 50% or above 300% of the same hour last week | Partial outages and floods |
| DQ-03 | EventBridge redelivery | Same envelope `id` received more than once | Target not acknowledging; inflates counts and lag |
| DQ-04 | Ingest lag (metric) | p95 above 300 s on first delivery | Detections run late |
| DQ-05 | Unknown event codes | Code not in the catalog | New Auth0 feature; catalog needs refresh |
| DQ-06 | Silent event codes | Seen last week, absent today | Feature or filter switched off |
| DQ-07 | Critical field completeness | Must-have field below 99% | Detections depend on these fields |
| DQ-08 | Sensitive data in details | Emails, phones, JWTs or bodies present | Must be tokenized or dropped before Splunk |
| DQ-09 | Schema drift | New `details` keys appear | Parsing and masking rules may miss them |
| DQ-10 | Timestamp sanity | Future, null or more than 1 day late | Breaks timelines and windows |
| DQ-11 | Password grant source IPs | One IP carries most `sepft`/`fepft` for an app | `src_ip` is a backend, so IP-based rules need an allowlist |
| DQ-12 | Catalog integrity | Duplicate code in the catalog | Double counts every joined row |
| DQ-13 | Parse rates | Parsed field near 0% on a code with volume | A JSON path is wrong for this tenant |
| DQ-14 | PII gate | A gold row was held back from Splunk because a text column still looks like an email, JWT or token | A redaction rule needs extending |

## Threat use cases

| ID | Use case | Auth0 events | ATT&CK | Alert window | Initial threshold |
|---|---|---|---|---|---|
| TU-01 | Credential stuffing | `f`, `fp`, `fu`, `fcoa` | T1110.004 | 15 min | 1 IP, 10+ users, 20+ failures |
| TU-02 | Password spray | `fp`, `fepft`, `fcoa` | T1110.003 | 1 h | 25+ users, at most 2 tries each |
| TU-03 | Brute force on one account | `fp`, `fepft` | T1110.001 | 15 min | 10+ failures |
| TU-04 | Success after failure burst | failures then `s`, same IP and same user | T1110, T1078 | 1 h | 10+ failures, 3+ users |
| TU-05 | Attack Protection fired | `limit_*`, `*pwd_leak`, OTP limits | T1110, T1078 | 1 h | Any |
| TU-06 | Impossible travel | `s` with geolocation | T1078 | 1 h (24 h history) | 500+ km at 900+ km/h |
| TU-07 | New country for user | `s`, `sepft` | T1078 | 1 h (30 d history) | Country not seen before |
| TU-08 | Account takeover chain | new-IP login within 1 h of `scp`/`scpr`/`sce`/`scpn`/`scu`/MFA change | T1098, T1078 | 1 h | Any, users with history only |
| TU-09 | MFA fatigue | `gd_send_pn`, `gd_auth_rejected`, `gd_auth_succeed` | T1621 | 10 min | 5+ pushes or 3+ rejects; critical if accepted |
| TU-10 | MFA factor swap | `gd_unenroll` then `gd_enrollment_complete` | T1098.005 | 1 h | Any within 2 h |
| TU-11 | Sensitive tenant config change | `sapi` on log streams, attack protection, MFA, settings, connections, clients, APIs, Actions/Rules/Hooks, branding, email, domains, ACLs, keys, user exports, password tickets, user MFA reset | T1562.008, T1556, T1530 | 1 h | Any write |
| TU-12 | Privilege escalation | `sapi` on roles, permissions, client grants | T1098.003 | 1 h | Any grant |
| TU-13 | Admin or M2M actor from new IP, or new actor | `sapi`, `mgmt_api_read` | T1078.004 | 1 h (30 d history) | Any |
| TU-14 | Secret read | `mgmt_api_read` | T1552 | 1 h | Any |
| TU-15 | Refresh token reuse | `ferrt` | T1550.001 | 1 h | 2+ per user or 2+ IPs (P2) |
| TU-16 | Password grant from new network | `sepft`, `fepft` | T1078 | 1 h (30 d history) | New /24 for that app; only after DQ-11 |
| TU-17 | Scripted interactive logins | `s`, `f`, `fp`, `fu`, `ss`, `fs` with tool user agents | T1110 | 1 h | 5+ events |
| TU-18 | Signup abuse / SMS pumping | `ss`, `fs`, `gd_send_sms`, `gd_send_voice` | Fraud | 1 h | 20+ signups or 50+ OTP sends per network |
| TU-19 | M2M credentials from new network | `seccft` | T1078.004 | 1 h (30 d history) | New network for that client |
| TU-20 | Auth0 rate limits hit | `api_limit`, `api_limit_warning` | Availability | 1 h | Any |
| TU-21 | Adaptive MFA risky login | `s`, `mfar` with risk = low | T1078 | 1 h | Any (needs Adaptive MFA) |
| TU-22 | Other P1 events (catch-all) | MFA recovery, MFA settings, KMS keys, SSO setup, user deletion, `fapi`… | various | 1 h | Any |

All queries were run against synthetic attack data in Spark 3.5 before release: every statement executes and each use case fires on its scenario. Run DQ-11 and DQ-13 on real data first: they confirm the IP and JSON-path assumptions the rules depend on.

Why the password grant gets special handling: `sepft` is the largest event code in the current data. It sends passwords straight to the API and bypasses the hosted login page. But if the calling backend does not forward the user's IP, `src_ip` is the server, so the IP-based rules (TU-01, 04, 06, 17) exclude `sepft`/`fepft` until DQ-11 confirms real client IPs or a backend allowlist exists.

## Enrichment backlog (later updates)

| Enrichment | Source | Improves |
|---|---|---|
| IP reputation, Tor exit nodes, VPN/proxy, hosting ASN | Threat-intel feed, Tor exit list, ASN database | TU-01 to TU-04, TU-13, TU-16, TU-19 severity; new "login from Tor/anonymizer" use case |
| App inventory (criticality, PHI scope) | Onboarding tracker | Severity for every use case |
| Admin allowlist | IAM / tenant owners | TU-11 to TU-14 false positives |
| User baseline table (30-day IPs, countries, devices) | Built in the CDL from these events | Faster TU-07, TU-08, TU-13, TU-16 |
| HR / identity context (employee vs customer, leavers) | HR or IdP | Admin and insider use cases |
