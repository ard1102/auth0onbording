-- =====================================================================
-- Auth0 day-1 threat use cases (Databricks SQL)
-- Built only on Auth0 events. IP reputation, Tor/VPN, ASN and HR data are
-- NOT available yet; see docs/day1_use_cases.md for the enrichment backlog.
--
-- Source: cdl.auth0.auth0_events_v (01_auth0_events_view.sql)
-- Schedule: run each query hourly unless its header says otherwise.
--   History windows (30 days) are for context; every query only RETURNS
--   hits from its alert window, so an hourly schedule does not re-alert.
-- Backtest: widen the alert window INTERVAL to replay history.
-- Thresholds: starting points. Tune on 14 days of baseline per tenant.
-- Privacy: outputs use user_key (pseudonymous) and user_masked, never raw usernames.
--
-- Password grant (sepft / fepft) caveat: if a backend calls the password grant
-- without the auth0-forwarded-for header, src_ip is the server, not the user.
-- Until DQ-11 confirms real client IPs and a backend allowlist exists, the
-- IP-based rules below exclude sepft/fepft.
-- =====================================================================

-- TU-01 Credential stuffing: one IP failing logins for many different users
-- Schedule: every 15 min. ATT&CK T1110.004
SELECT src_ip, geo_country,
       count(*)                 AS failed_attempts,
       count(DISTINCT user_key) AS distinct_users,
       collect_set(event_code)  AS codes,
       collect_set(app_name)    AS apps,
       min(event_time) AS first_seen, max(event_time) AS last_seen
FROM cdl.auth0.auth0_events_v
WHERE event_code IN ('f', 'fp', 'fu', 'fcoa')
  AND event_time >= current_timestamp() - INTERVAL 15 MINUTES
  AND src_ip IS NOT NULL
GROUP BY src_ip, geo_country
HAVING count(DISTINCT user_key) >= 10 AND count(*) >= 20;

-- TU-02 Password spray: many users, few attempts each, same app
-- ATT&CK T1110.003
SELECT app_name,
       count(*)                 AS failed_attempts,
       count(DISTINCT user_key) AS distinct_users,
       count(DISTINCT src_ip)   AS distinct_ips,
       round(count(*) / count(DISTINCT user_key), 2) AS attempts_per_user
FROM cdl.auth0.auth0_events_v
WHERE event_code IN ('fp', 'fepft', 'fcoa')
  AND event_time >= current_timestamp() - INTERVAL 1 HOUR
GROUP BY app_name
HAVING count(DISTINCT user_key) >= 25
   AND count(*) / count(DISTINCT user_key) <= 2;

-- TU-03 Brute force on one account (password failures only)
-- Schedule: every 15 min. ATT&CK T1110.001
SELECT user_key, max(user_masked) AS user_masked,
       count(*) AS failed_attempts, count(DISTINCT src_ip) AS distinct_ips,
       collect_set(src_ip) AS ips
FROM cdl.auth0.auth0_events_v
WHERE event_code IN ('fp', 'fepft')
  AND event_time >= current_timestamp() - INTERVAL 15 MINUTES
  AND user_key IS NOT NULL
GROUP BY user_key
HAVING count(*) >= 10;

-- TU-04 Successful login for a user who failed from the same IP during a failure burst
-- ATT&CK T1110, T1078
WITH w AS (
  SELECT src_ip, user_key, user_masked, event_code, event_time
  FROM cdl.auth0.auth0_events_v
  WHERE event_code IN ('f', 'fp', 'fu', 's')
    AND event_time >= current_timestamp() - INTERVAL 1 HOUR
    AND src_ip IS NOT NULL AND user_key IS NOT NULL
),
ip_fail AS (
  SELECT src_ip, count(*) AS fails, count(DISTINCT user_key) AS failed_users, min(event_time) AS first_fail
  FROM w WHERE event_code IN ('f', 'fp', 'fu')
  GROUP BY src_ip HAVING count(*) >= 10 AND count(DISTINCT user_key) >= 3
),
user_fail AS (
  SELECT DISTINCT src_ip, user_key FROM w WHERE event_code IN ('f', 'fp', 'fu')
)
SELECT f.src_ip, f.fails, f.failed_users, s.user_key, s.user_masked, s.event_time AS success_time
FROM ip_fail f
JOIN w s         ON s.src_ip = f.src_ip AND s.event_code = 's' AND s.event_time > f.first_fail
JOIN user_fail u ON u.src_ip = s.src_ip AND u.user_key = s.user_key;

-- TU-05 Attack Protection fired (any occurrence)
-- ATT&CK T1110, T1078
SELECT event_code, event_name, src_ip, geo_country, user_key, user_masked, app_name, event_time, description
FROM cdl.auth0.auth0_events_v
WHERE event_code IN ('limit_wc', 'limit_mu', 'limit_sul', 'pwd_leak', 'signup_pwd_leak', 'reset_pwd_leak',
                     'gd_otp_rate_limit_exceed', 'limit_phone', 'limit_signup_otp')
  AND event_time >= current_timestamp() - INTERVAL 1 HOUR;

-- TU-06 Impossible travel: consecutive interactive logins too far apart for the time between them
-- Uses Auth0 location_info (IP geolocation). ATT&CK T1078
WITH logins AS (
  SELECT user_key, user_masked, event_time, src_ip, geo_country, geo_lat, geo_lon,
         lag(event_time)  OVER (PARTITION BY user_key ORDER BY event_time) AS prev_time,
         lag(src_ip)      OVER (PARTITION BY user_key ORDER BY event_time) AS prev_ip,
         lag(geo_country) OVER (PARTITION BY user_key ORDER BY event_time) AS prev_country,
         lag(geo_lat)     OVER (PARTITION BY user_key ORDER BY event_time) AS prev_lat,
         lag(geo_lon)     OVER (PARTITION BY user_key ORDER BY event_time) AS prev_lon
  FROM cdl.auth0.auth0_events_v
  WHERE event_code = 's'
    AND event_time >= current_timestamp() - INTERVAL 24 HOURS
    AND user_key IS NOT NULL AND geo_lat IS NOT NULL AND geo_lon IS NOT NULL
),
dist AS (
  SELECT *,
         2 * 6371 * asin(least(1.0, sqrt(
           pow(sin(radians(geo_lat - prev_lat) / 2), 2) +
           cos(radians(prev_lat)) * cos(radians(geo_lat)) * pow(sin(radians(geo_lon - prev_lon) / 2), 2)
         ))) AS km,
         (unix_timestamp(event_time) - unix_timestamp(prev_time)) / 3600.0 AS hours
  FROM logins
  WHERE prev_time IS NOT NULL
)
SELECT user_key, user_masked, prev_time, prev_ip, prev_country, event_time, src_ip, geo_country,
       round(km) AS km, round(hours, 2) AS hours, round(km / greatest(hours, 0.01)) AS km_per_hour
FROM dist
WHERE km >= 500 AND km / greatest(hours, 0.01) > 900
  AND event_time >= current_timestamp() - INTERVAL 1 HOUR;

-- TU-07 Login from a country never seen for this user in the prior 30 days
-- ATT&CK T1078
WITH hist AS (
  SELECT DISTINCT user_key, geo_country
  FROM cdl.auth0.auth0_events_v
  WHERE event_code IN ('s', 'sepft')
    AND event_time BETWEEN current_timestamp() - INTERVAL 31 DAYS AND current_timestamp() - INTERVAL 1 HOUR
    AND geo_country IS NOT NULL AND user_key IS NOT NULL
),
users_with_history AS (SELECT DISTINCT user_key FROM hist)
SELECT e.user_key, e.user_masked, e.geo_country, e.src_ip, e.app_name, e.event_time
FROM cdl.auth0.auth0_events_v e
JOIN users_with_history u ON u.user_key = e.user_key
LEFT ANTI JOIN hist h ON h.user_key = e.user_key AND h.geo_country = e.geo_country
WHERE e.event_code IN ('s', 'sepft')
  AND e.event_time >= current_timestamp() - INTERVAL 1 HOUR
  AND e.geo_country IS NOT NULL;

-- TU-08 Account takeover chain: password/email/phone/username or MFA changed
--        within 1 hour before or after a login from an IP new for that user
-- Covers both orders: login then change, and reset (scpr/scp) then login.
-- ATT&CK T1098, T1078
WITH ip_hist AS (
  SELECT DISTINCT user_key, src_ip
  FROM cdl.auth0.auth0_events_v
  WHERE event_code = 's'
    AND event_time BETWEEN current_timestamp() - INTERVAL 31 DAYS AND current_timestamp() - INTERVAL 3 HOURS
    AND user_key IS NOT NULL
),
users_with_history AS (SELECT DISTINCT user_key FROM ip_hist),
new_ip_logins AS (
  SELECT e.user_key, e.src_ip, e.geo_country, e.event_time AS login_time
  FROM cdl.auth0.auth0_events_v e
  JOIN users_with_history u ON u.user_key = e.user_key
  LEFT ANTI JOIN ip_hist h ON h.user_key = e.user_key AND h.src_ip = e.src_ip
  WHERE e.event_code = 's'
    AND e.event_time >= current_timestamp() - INTERVAL 3 HOURS
),
changes AS (
  SELECT log_id, user_key, user_masked, event_code, event_name, event_time AS change_time
  FROM cdl.auth0.auth0_events_v
  WHERE event_code IN ('scp', 'scpr', 'sce', 'scpn', 'scu', 'gd_unenroll', 'gd_enrollment_complete')
    AND event_time >= current_timestamp() - INTERVAL 1 HOUR
    AND user_key IS NOT NULL
)
SELECT c.log_id, c.user_key, c.user_masked, c.event_code, c.event_name, c.change_time,
       collect_set(l.src_ip) AS new_ips, collect_set(l.geo_country) AS countries, min(l.login_time) AS first_new_ip_login
FROM changes c
JOIN new_ip_logins l
  ON l.user_key = c.user_key
 AND l.login_time BETWEEN c.change_time - INTERVAL 1 HOUR AND c.change_time + INTERVAL 1 HOUR
GROUP BY c.log_id, c.user_key, c.user_masked, c.event_code, c.event_name, c.change_time;

-- TU-09 MFA fatigue / push bombing, flagging an accepted push after the spam
-- Schedule: every 10 min. ATT&CK T1621
SELECT user_key, max(user_masked) AS user_masked,
       count(CASE WHEN event_code = 'gd_send_pn' THEN 1 END)       AS pushes_sent,
       count(CASE WHEN event_code = 'gd_auth_rejected' THEN 1 END) AS pushes_rejected,
       count(CASE WHEN event_code = 'gd_auth_succeed' THEN 1 END)  AS mfa_success,
       collect_set(src_ip) AS ips
FROM cdl.auth0.auth0_events_v
WHERE event_code IN ('gd_send_pn', 'gd_auth_rejected', 'gd_auth_succeed')
  AND event_time >= current_timestamp() - INTERVAL 10 MINUTES
  AND user_key IS NOT NULL
GROUP BY user_key
HAVING count(CASE WHEN event_code = 'gd_send_pn' THEN 1 END) >= 5
    OR count(CASE WHEN event_code = 'gd_auth_rejected' THEN 1 END) >= 3;
-- Severity: raise to critical when mfa_success > 0 (user gave in to the spam).

-- TU-10 MFA factor removed and a new one enrolled within 2 hours (factor swap)
-- ATT&CK T1098.005, T1556.006
SELECT u.user_key, u.user_masked, u.event_time AS unenroll_time, e.event_time AS enroll_time,
       e.mfa_factor AS new_factor, e.src_ip AS enroll_ip
FROM cdl.auth0.auth0_events_v u
JOIN cdl.auth0.auth0_events_v e
  ON e.user_key = u.user_key
 AND e.event_code = 'gd_enrollment_complete'
 AND e.event_time BETWEEN u.event_time AND u.event_time + INTERVAL 2 HOURS
WHERE u.event_code = 'gd_unenroll'
  AND u.event_time >= current_timestamp() - INTERVAL 3 HOURS
  AND e.event_time >= current_timestamp() - INTERVAL 1 HOUR;

-- TU-11 Sensitive tenant configuration changed (defense evasion, persistence, exfiltration)
-- ATT&CK T1562.008, T1556, T1098, T1530
SELECT event_time, actor_key, admin_auth_strategy, src_ip, api_method, api_path, api_status, tenant_name, environment_name
FROM cdl.auth0.auth0_events_v
WHERE event_code = 'sapi'
  AND event_time >= current_timestamp() - INTERVAL 1 HOUR
  AND api_method IN ('post', 'patch', 'put', 'delete')
  AND (api_path LIKE '/api/v2/log-streams%'
    OR api_path LIKE '/api/v2/attack-protection%'
    OR api_path LIKE '/api/v2/guardian/%'
    OR api_path LIKE '/api/v2/tenants/settings%'
    OR api_path LIKE '/api/v2/connections%'
    OR api_path LIKE '/api/v2/clients%'
    OR api_path LIKE '/api/v2/resource-servers%'
    OR api_path LIKE '/api/v2/actions/%'
    OR api_path LIKE '/api/v2/rules%'
    OR api_path LIKE '/api/v2/hooks%'
    OR api_path LIKE '/api/v2/branding%'
    OR api_path LIKE '/api/v2/prompts%'
    OR api_path LIKE '/api/v2/emails/provider%'
    OR api_path LIKE '/api/v2/custom-domains%'
    OR api_path LIKE '/api/v2/network-acls%'
    OR api_path LIKE '/api/v2/keys/%'
    OR api_path LIKE '/api/v2/jobs/users-exports%'
    OR api_path LIKE '/api/v2/tickets/password-change%'
    OR api_path RLIKE '^/api/v2/users/[^/]+/(authenticators|multifactor|authentication-methods)');

-- TU-12 Privilege escalation: roles, permissions or client grants added
-- ATT&CK T1098.003
SELECT event_time, actor_key, src_ip, api_method, api_path, api_status
FROM cdl.auth0.auth0_events_v
WHERE event_code = 'sapi'
  AND event_time >= current_timestamp() - INTERVAL 1 HOUR
  AND api_method IN ('post', 'patch', 'put')
  AND (api_path RLIKE '^/api/v2/users/[^/]+/(roles|permissions)'
    OR api_path RLIKE '^/api/v2/roles/[^/]+/(permissions|users)'
    OR api_path RLIKE '^/api/v2/organizations/[^/]+/members/[^/]+/roles'
    OR api_path RLIKE '^/api/v2/client-grants');

-- TU-13 Admin or M2M actor using the Management API from a new IP, or a brand-new actor
-- ATT&CK T1078.004
WITH hist AS (
  SELECT DISTINCT actor_key, src_ip
  FROM cdl.auth0.auth0_events_v
  WHERE event_code IN ('sapi', 'mgmt_api_read')
    AND event_time BETWEEN current_timestamp() - INTERVAL 31 DAYS AND current_timestamp() - INTERVAL 1 HOUR
    AND actor_key IS NOT NULL
),
actors AS (SELECT DISTINCT actor_key FROM hist)
SELECT e.actor_key, e.src_ip, e.geo_country,
       CASE WHEN a.actor_key IS NULL THEN 'new_actor' ELSE 'new_ip' END AS reason,
       count(*) AS calls, min(e.event_time) AS first_seen, collect_set(e.api_path) AS paths
FROM cdl.auth0.auth0_events_v e
LEFT JOIN actors a ON a.actor_key = e.actor_key
LEFT ANTI JOIN hist h ON h.actor_key = e.actor_key AND h.src_ip = e.src_ip
WHERE e.event_code IN ('sapi', 'mgmt_api_read')
  AND e.event_time >= current_timestamp() - INTERVAL 1 HOUR
  AND e.actor_key IS NOT NULL AND e.src_ip IS NOT NULL
GROUP BY e.actor_key, e.src_ip, e.geo_country, CASE WHEN a.actor_key IS NULL THEN 'new_actor' ELSE 'new_ip' END;

-- TU-14 Secrets read through the Management API (mgmt_api_read is emitted only when a secret is returned)
-- ATT&CK T1552
SELECT event_time, actor_key, admin_auth_strategy, src_ip, api_path, accessed_secrets
FROM cdl.auth0.auth0_events_v
WHERE event_code = 'mgmt_api_read'
  AND event_time >= current_timestamp() - INTERVAL 1 HOUR;

-- TU-15 Refresh token reuse (stolen or replayed token). Severity P2: mobile retry races cause single hits.
-- ATT&CK T1550.001
SELECT user_key, max(user_masked) AS user_masked, count(*) AS reuse_events,
       collect_set(src_ip) AS ips, collect_set(app_name) AS apps, min(event_time) AS first_seen
FROM cdl.auth0.auth0_events_v
WHERE event_code = 'ferrt'
  AND event_time >= current_timestamp() - INTERVAL 1 HOUR
GROUP BY user_key
HAVING count(*) >= 2 OR count(DISTINCT src_ip) >= 2;

-- TU-16 Password grant from a new network for that app
-- Password grant skips the hosted login page, a common credential-abuse path.
-- Meaningful only once DQ-11 shows src_ip is the real client (not a backend). ATT&CK T1078
WITH hist AS (
  SELECT DISTINCT app_client_id, ip_prefix
  FROM cdl.auth0.auth0_events_v
  WHERE event_code IN ('sepft', 'fepft')
    AND event_time BETWEEN current_timestamp() - INTERVAL 31 DAYS AND current_timestamp() - INTERVAL 1 HOUR
    AND ip_prefix IS NOT NULL
)
SELECT e.app_client_id, e.app_name, e.ip_prefix,
       count(*) AS events, count(DISTINCT e.user_key) AS users,
       min(e.event_time) AS first_seen, collect_set(e.user_agent) AS user_agents
FROM cdl.auth0.auth0_events_v e
LEFT ANTI JOIN hist h ON h.app_client_id = e.app_client_id AND h.ip_prefix = e.ip_prefix
WHERE e.event_code IN ('sepft', 'fepft')
  AND e.event_time >= current_timestamp() - INTERVAL 1 HOUR
  AND e.ip_prefix IS NOT NULL
GROUP BY e.app_client_id, e.app_name, e.ip_prefix;

-- TU-17 Scripted clients on interactive login and signup flows
-- ATT&CK T1110
SELECT src_ip, user_agent, count(*) AS events,
       count(DISTINCT user_key) AS users, collect_set(event_code) AS codes
FROM cdl.auth0.auth0_events_v
WHERE event_code IN ('s', 'f', 'fp', 'fu', 'ss', 'fs')
  AND event_time >= current_timestamp() - INTERVAL 1 HOUR
  AND user_agent RLIKE '(?i)(curl|wget|python|go-http-client|java/|axios|node-fetch|postman|httpclient|headless)'
GROUP BY src_ip, user_agent
HAVING count(*) >= 5;

-- TU-18 Signup abuse / SMS pumping: bursts from one network
SELECT ip_prefix, geo_country,
       count(CASE WHEN event_code = 'ss' THEN 1 END) AS signups,
       count(CASE WHEN event_code = 'fs' THEN 1 END) AS failed_signups,
       count(CASE WHEN event_code IN ('gd_send_sms', 'gd_send_voice') THEN 1 END) AS otp_sends
FROM cdl.auth0.auth0_events_v
WHERE event_code IN ('ss', 'fs', 'gd_send_sms', 'gd_send_voice')
  AND event_time >= current_timestamp() - INTERVAL 1 HOUR
  AND ip_prefix IS NOT NULL
GROUP BY ip_prefix, geo_country
HAVING count(CASE WHEN event_code = 'ss' THEN 1 END) >= 20
    OR count(CASE WHEN event_code IN ('gd_send_sms', 'gd_send_voice') THEN 1 END) >= 50;

-- TU-19 Machine-to-machine client credentials used from a new network
-- ATT&CK T1078.004
WITH hist AS (
  SELECT DISTINCT app_client_id, ip_prefix
  FROM cdl.auth0.auth0_events_v
  WHERE event_code = 'seccft'
    AND event_time BETWEEN current_timestamp() - INTERVAL 31 DAYS AND current_timestamp() - INTERVAL 1 HOUR
    AND ip_prefix IS NOT NULL
),
clients AS (SELECT DISTINCT app_client_id FROM hist)
SELECT e.app_client_id, e.app_name, e.src_ip, e.geo_country, count(*) AS tokens, min(e.event_time) AS first_seen
FROM cdl.auth0.auth0_events_v e
JOIN clients c ON c.app_client_id = e.app_client_id
LEFT ANTI JOIN hist h ON h.app_client_id = e.app_client_id AND h.ip_prefix = e.ip_prefix
WHERE e.event_code = 'seccft'
  AND e.event_time >= current_timestamp() - INTERVAL 1 HOUR
  AND e.ip_prefix IS NOT NULL
GROUP BY e.app_client_id, e.app_name, e.src_ip, e.geo_country;

-- TU-20 Auth0 rate limits hit (API abuse or misbehaving integration)
SELECT event_code, app_client_id, app_name, src_ip, count(*) AS n, min(event_time) AS first_seen
FROM cdl.auth0.auth0_events_v
WHERE event_code IN ('api_limit', 'api_limit_warning')
  AND event_time >= current_timestamp() - INTERVAL 1 HOUR
GROUP BY event_code, app_client_id, app_name, src_ip;

-- TU-21 Adaptive MFA flagged a risky login (low confidence = HIGH risk; do not invert)
-- Returns nothing if Adaptive MFA is not licensed (risk fields stay NULL). ATT&CK T1078
SELECT event_time, event_code, user_key, user_masked, src_ip, geo_country, app_name,
       risk_confidence, risk_untrusted_ip, risk_new_device, risk_impossible_travel
FROM cdl.auth0.auth0_events_v
WHERE event_code IN ('s', 'mfar')
  AND event_time >= current_timestamp() - INTERVAL 1 HOUR
  AND (risk_confidence = 'low' OR risk_impossible_travel = 'low' OR risk_untrusted_ip = 'low');

-- TU-22 Catch-all: any other high-priority (P1) event not covered by a rule above
-- e.g. MFA recovery codes, MFA tenant/phone/email settings, KMS keys, self-service SSO, user deletion, fapi
SELECT event_time, event_code, event_name, user_key, user_masked, actor_key, src_ip, app_name, description
FROM cdl.auth0.auth0_events_v
WHERE detection_priority = 'P1'
  AND event_code NOT IN ('limit_wc', 'limit_mu', 'limit_sul', 'pwd_leak', 'signup_pwd_leak', 'reset_pwd_leak',
                         'gd_otp_rate_limit_exceed', 'limit_phone', 'gd_auth_rejected', 'gd_unenroll',
                         'sapi', 'mgmt_api_read', 'ferrt')
  AND event_time >= current_timestamp() - INTERVAL 1 HOUR;
