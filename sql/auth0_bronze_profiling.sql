-- Auth0 bronze profiling checks (Databricks SQL)
-- Replace cdl.auth0.bronze_auth0 with your table name before running.
-- Each query is independent; run one at a time.

-- 1. Duplicates (Auth0 log streams deliver at least once)
SELECT count(*) - count(DISTINCT detail_data_log_id) AS dups
FROM cdl.auth0.bronze_auth0;

-- 2. Event code mix: compare to the event catalog and Feature Inventory
SELECT detail_data_type AS event_code, count(*) AS n
FROM cdl.auth0.bronze_auth0
GROUP BY 1
ORDER BY 2 DESC;

-- 3. Null rate of key fields by event code
SELECT detail_data_type AS event_code,
       count(*) AS n,
       avg(CASE WHEN detail_data_ip IS NULL THEN 1 ELSE 0 END)        AS ip_null_rate,
       avg(CASE WHEN detail_data_user_id IS NULL THEN 1 ELSE 0 END)   AS user_id_null_rate,
       avg(CASE WHEN detail_data_client_id IS NULL THEN 1 ELSE 0 END) AS client_id_null_rate
FROM cdl.auth0.bronze_auth0
GROUP BY 1
ORDER BY n DESC;

-- 4. Ingest lag (event time to received), p95 in seconds
SELECT percentile(unix_timestamp(_z_ts_received) - unix_timestamp(detail_data_date), 0.95) AS p95_lag_sec
FROM cdl.auth0.bronze_auth0;

-- 5. Keys hidden inside the details JSON string
SELECT k AS details_key, count(*) AS n
FROM (SELECT explode(json_object_keys(detail_data_details)) AS k
      FROM cdl.auth0.bronze_auth0
      WHERE detail_data_details IS NOT NULL)
GROUP BY k
ORDER BY n DESC;

-- 6. Raw email addresses inside details (should be tokenized before Splunk)
SELECT count(*) AS rows_with_email
FROM cdl.auth0.bronze_auth0
WHERE detail_data_details RLIKE '[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\\.[A-Za-z]{2,}';

-- 7. Base fields missing from the flattened columns: present in the raw payload?
SELECT count(*) AS rows_with_missing_base_fields
FROM cdl.auth0.bronze_auth0
WHERE _z_raw LIKE '%"is_mobile"%'
   OR _z_raw LIKE '%"organization_id"%';
