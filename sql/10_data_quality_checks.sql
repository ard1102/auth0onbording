-- =====================================================================
-- Auth0 day-1 data quality checks (Databricks SQL)
-- Run on a schedule (hourly or daily). Each query returns rows only when
-- something needs attention, unless noted as a metric.
-- Source: cdl.auth0.auth0_events_v (see 01_auth0_events_view.sql) and,
-- for retry and drift checks, the bronze table.
-- =====================================================================

-- DQ-01 Heartbeat: tenants/environments silent for more than 30 minutes
SELECT tenant_name, environment_name,
       max(event_time) AS last_event,
       round((unix_timestamp(current_timestamp()) - unix_timestamp(max(event_time))) / 60, 1) AS minutes_silent
FROM cdl.auth0.auth0_events_v
WHERE event_time >= current_timestamp() - INTERVAL 7 DAYS
GROUP BY tenant_name, environment_name
HAVING max(event_time) < current_timestamp() - INTERVAL 30 MINUTES;

-- DQ-02 Volume anomaly: last full hour vs the same hour-of-day over the previous 7 days
-- Bucketed on ingest_time so late-arriving events do not make the last hour look low.
WITH hourly AS (
  SELECT tenant_name, date_trunc('HOUR', ingest_time) AS hr, count(*) AS n
  FROM cdl.auth0.auth0_events_v
  WHERE ingest_time >= current_timestamp() - INTERVAL 8 DAYS
    AND event_code <> 'resource_cleanup'
  GROUP BY tenant_name, date_trunc('HOUR', ingest_time)
),
cur AS (
  SELECT * FROM hourly WHERE hr = date_trunc('HOUR', current_timestamp() - INTERVAL 1 HOUR)
),
base AS (
  SELECT tenant_name, hour(hr) AS hod, avg(n) AS avg_n
  FROM hourly
  WHERE hr < date_trunc('HOUR', current_timestamp() - INTERVAL 1 HOUR)
  GROUP BY tenant_name, hour(hr)
)
SELECT c.tenant_name, c.hr, c.n AS events_last_hour, round(b.avg_n, 1) AS baseline_avg,
       round(c.n / b.avg_n, 2) AS ratio
FROM cur c JOIN base b ON c.tenant_name = b.tenant_name AND hour(c.hr) = b.hod
WHERE b.avg_n >= 20 AND (c.n < 0.5 * b.avg_n OR c.n > 3 * b.avg_n);

-- DQ-03 EventBridge redelivery: same envelope id delivered more than once (bronze)
SELECT date_trunc('HOUR', _z_ts_received) AS hr,
       count(*)                           AS rows_received,
       count(DISTINCT id)                 AS distinct_events,
       count(*) - count(DISTINCT id)      AS redeliveries,
       round((count(*) - count(DISTINCT id)) / count(*), 3) AS redelivery_rate
FROM cdl.auth0.bronze_auth0
WHERE _z_ts_received >= current_timestamp() - INTERVAL 24 HOURS
GROUP BY 1
HAVING count(*) > count(DISTINCT id)
ORDER BY hr DESC;

-- DQ-04 Ingest lag on first delivery (metric). Target p95 < 300 seconds.
SELECT date_trunc('HOUR', event_time) AS hr,
       percentile(ingest_lag_sec, 0.5)  AS p50_lag_sec,
       percentile(ingest_lag_sec, 0.95) AS p95_lag_sec,
       max(ingest_lag_sec)              AS max_lag_sec
FROM cdl.auth0.auth0_events_v
WHERE event_time >= current_timestamp() - INTERVAL 24 HOURS
GROUP BY 1
ORDER BY hr DESC;

-- DQ-05 Unknown event codes (new Auth0 features or catalog out of date)
SELECT event_code, count(*) AS n, min(event_time) AS first_seen
FROM cdl.auth0.auth0_events_v
WHERE NOT known_event_code
  AND event_time >= current_timestamp() - INTERVAL 7 DAYS
GROUP BY event_code;

-- DQ-06 Event codes that went silent: seen in the prior 7 days, not in the last 24 hours
-- (a feature switched off, or a broken stream filter)
SELECT p.event_code, p.n_prior_7d
FROM (SELECT event_code, count(*) AS n_prior_7d
      FROM cdl.auth0.auth0_events_v
      WHERE event_time BETWEEN current_timestamp() - INTERVAL 8 DAYS AND current_timestamp() - INTERVAL 1 DAY
      GROUP BY event_code
      HAVING count(*) >= 20) p
LEFT ANTI JOIN (SELECT DISTINCT event_code
                FROM cdl.auth0.auth0_events_v
                WHERE event_time >= current_timestamp() - INTERVAL 1 DAY) c
  ON p.event_code = c.event_code;

-- DQ-07 Critical field completeness, checked only where each field is expected (last 24h)
-- Target: must-have fields >= 99%. NULL means the field is not expected for that category.
SELECT event_category, count(*) AS n,
       round(avg(CASE WHEN src_ip IS NOT NULL THEN 1 ELSE 0 END), 3) AS src_ip_pct,
       CASE WHEN event_category IN ('authentication', 'token_exchange')
            THEN round(avg(CASE WHEN app_client_id IS NOT NULL THEN 1 ELSE 0 END), 3) END AS app_client_id_pct,
       CASE WHEN event_category IN ('authentication', 'mfa', 'account_management')
            THEN round(avg(CASE WHEN user_key IS NOT NULL THEN 1 ELSE 0 END), 3) END AS user_key_pct,
       CASE WHEN event_category IN ('authentication', 'token_exchange')
            THEN round(avg(CASE WHEN geo_country IS NOT NULL THEN 1 ELSE 0 END), 3) END AS geo_pct,
       CASE WHEN event_category = 'admin_change'
            THEN round(avg(CASE WHEN api_path IS NOT NULL THEN 1 ELSE 0 END), 3) END AS api_path_pct
FROM cdl.auth0.auth0_events_v
WHERE event_time >= current_timestamp() - INTERVAL 24 HOURS
  AND event_code <> 'resource_cleanup'
GROUP BY event_category
ORDER BY n DESC;

-- DQ-08 Sensitive data exposure in bronze details, by event code (must be handled before Splunk)
SELECT detail_data_type AS event_code,
       sum(CASE WHEN detail_data_details RLIKE '[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\\.[A-Za-z]{2,}' THEN 1 ELSE 0 END) AS rows_with_email,
       sum(CASE WHEN detail_data_details RLIKE '\\+[0-9]{8,15}' THEN 1 ELSE 0 END)                                 AS rows_with_phone,
       sum(CASE WHEN detail_data_details RLIKE 'eyJ[A-Za-z0-9_-]{8,}\\.[A-Za-z0-9_-]{8,}\\.' THEN 1 ELSE 0 END)    AS rows_with_jwt,
       sum(CASE WHEN get_json_object(detail_data_details, '$.response.body') IS NOT NULL THEN 1 ELSE 0 END)        AS rows_with_response_body,
       sum(CASE WHEN get_json_object(detail_data_details, '$.body') IS NOT NULL
                  OR get_json_object(detail_data_details, '$.request.body') IS NOT NULL THEN 1 ELSE 0 END)        AS rows_with_request_body
FROM cdl.auth0.bronze_auth0
WHERE _z_ts_received >= current_timestamp() - INTERVAL 24 HOURS
GROUP BY detail_data_type
HAVING rows_with_email + rows_with_phone + rows_with_jwt + rows_with_response_body + rows_with_request_body > 0
ORDER BY rows_with_email DESC;

-- DQ-09 Schema drift: top-level details keys seen in the last 24h but not in the prior 30 days
-- (nested keys are not compared; DQ-13 catches broken nested paths)
WITH recent AS (
  SELECT DISTINCT detail_data_type AS event_code, k
  FROM cdl.auth0.bronze_auth0
  LATERAL VIEW explode(json_object_keys(detail_data_details)) t AS k
  WHERE _z_ts_received >= current_timestamp() - INTERVAL 24 HOURS
    AND detail_data_details IS NOT NULL
),
prior AS (
  SELECT DISTINCT detail_data_type AS event_code, k
  FROM cdl.auth0.bronze_auth0
  LATERAL VIEW explode(json_object_keys(detail_data_details)) t AS k
  WHERE _z_ts_received BETWEEN current_timestamp() - INTERVAL 31 DAYS AND current_timestamp() - INTERVAL 24 HOURS
    AND detail_data_details IS NOT NULL
)
SELECT r.event_code, r.k AS new_details_key
FROM recent r LEFT ANTI JOIN prior p ON r.event_code = p.event_code AND r.k = p.k;

-- DQ-10 Timestamp sanity: events in the future or arriving more than 1 day late
SELECT event_code,
       sum(CASE WHEN event_time > current_timestamp() + INTERVAL 5 MINUTES THEN 1 ELSE 0 END) AS future_events,
       sum(CASE WHEN ingest_lag_sec > 86400 THEN 1 ELSE 0 END)                                AS late_over_1d,
       sum(CASE WHEN event_time IS NULL THEN 1 ELSE 0 END)                                    AS null_event_time
FROM cdl.auth0.auth0_events_v
WHERE ingest_time >= current_timestamp() - INTERVAL 24 HOURS
GROUP BY event_code
HAVING future_events + late_over_1d + null_event_time > 0;

-- DQ-11 Password grant source IPs: is src_ip the real user, or a backend server?
-- If one or a few IPs carry most sepft/fepft events for an app, the backend is not
-- sending auth0-forwarded-for. IP-based rules then need a backend allowlist.
WITH per_ip AS (
  SELECT app_client_id, app_name, src_ip, count(*) AS n
  FROM cdl.auth0.auth0_events_v
  WHERE event_code IN ('sepft', 'fepft')
    AND event_time >= current_timestamp() - INTERVAL 7 DAYS
  GROUP BY app_client_id, app_name, src_ip
),
per_app AS (
  SELECT app_client_id, app_name, sum(n) AS total, count(*) AS distinct_ips, max(n) AS top_ip_events
  FROM per_ip GROUP BY app_client_id, app_name
)
SELECT app_client_id, app_name, total, distinct_ips,
       round(top_ip_events / total, 3) AS top_ip_share,
       CASE WHEN top_ip_events / total >= 0.5 OR distinct_ips <= 3 THEN 'likely backend IP' ELSE 'likely real client IPs' END AS verdict
FROM per_app
ORDER BY total DESC;

-- DQ-12 Event catalog integrity: duplicate codes would double count every joined row
SELECT event_code, count(*) AS copies
FROM cdl.auth0.event_catalog
GROUP BY event_code
HAVING count(*) > 1;

-- DQ-13 Parse rates: confirms the JSON paths in the base view match the real data
-- A rate near 0 on a code with volume means the path is wrong for this tenant.
SELECT event_code, count(*) AS n,
       round(avg(CASE WHEN api_path IS NOT NULL THEN 1 ELSE 0 END), 3)         AS api_path_rate,
       round(avg(CASE WHEN api_method IS NOT NULL THEN 1 ELSE 0 END), 3)       AS api_method_rate,
       round(avg(CASE WHEN actor_key IS NOT NULL THEN 1 ELSE 0 END), 3)        AS actor_key_rate,
       round(avg(CASE WHEN accessed_secrets IS NOT NULL THEN 1 ELSE 0 END), 3) AS accessed_secrets_rate,
       round(avg(CASE WHEN mfa_factor IS NOT NULL THEN 1 ELSE 0 END), 3)       AS mfa_factor_rate,
       round(avg(CASE WHEN risk_confidence IS NOT NULL THEN 1 ELSE 0 END), 3)  AS risk_rate,
       round(avg(CASE WHEN session_id IS NOT NULL THEN 1 ELSE 0 END), 3)       AS session_id_rate
FROM cdl.auth0.auth0_events_v
WHERE event_time >= current_timestamp() - INTERVAL 7 DAYS
  AND (event_code IN ('sapi', 'mgmt_api_read', 's', 'mfar') OR event_code LIKE 'gd\_%')
GROUP BY event_code
ORDER BY n DESC;

-- DQ-14 PII gate: gold rows held back from Splunk because a text column still
-- looks like an email, JWT or bearer token. Expected result: no rows.
-- Any row means a redaction rule needs extending for that event code.
SELECT event_code, count(*) AS held_back, min(event_time) AS first_seen, max(event_time) AS last_seen
FROM cdl.auth0.auth0_soc_gold
WHERE pii_leak
  AND event_time >= current_timestamp() - INTERVAL 24 HOURS
GROUP BY event_code
ORDER BY held_back DESC;
