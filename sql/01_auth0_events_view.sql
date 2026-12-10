-- =====================================================================
-- Auth0 day-1 base table (Databricks SQL materialized view)
-- One row per Auth0 event: deduplicated, typed, key details fields parsed.
-- Every data quality check and threat query in this repo reads it.
--
-- Why a materialized view: dedupe (ROW_NUMBER) runs once per refresh instead
-- of on every query, and secret() is evaluated only by the refresh owner.
-- Analysts query the result and never need access to the secret scope.
-- Schedule the refresh every 5-15 minutes (or use SCHEDULE EVERY below).
--
-- Before running:
--   1. Replace cdl.auth0.bronze_auth0 with your bronze table.
--   2. Create the secret used to pseudonymize usernames:
--        databricks secrets put-secret cdl-auth0 user_salt
--      Grant READ on that scope ONLY to the owner of this materialized view.
--      (salted SHA-256 lets usernames be correlated without exposing them)
--   3. The redact_pii() SQL function below is created in the same schema,
--      grant EXECUTE on it to the owner of this materialized view.
--   4. Load code/auth0_event_catalog.csv as cdl.auth0.event_catalog
--      (columns: event_code, event_name, event_category, action,
--       cim_datamodel, ocsf_class_uid, detection_priority, source)
-- =====================================================================

-- ---------------------------------------------------------------------
-- PII redaction for free-text fields (description, error message, API path).
-- Order matters: tokens first, then emails, then SSNs and phone numbers.
-- ---------------------------------------------------------------------
CREATE OR REPLACE FUNCTION cdl.auth0.redact_pii(txt STRING)
RETURNS STRING
RETURN regexp_replace(regexp_replace(regexp_replace(regexp_replace(regexp_replace(
         txt,
         'eyJ[A-Za-z0-9_-]{8,}\\.[A-Za-z0-9_-]{8,}\\.[A-Za-z0-9_-]{8,}', '[REDACTED_JWT]'),
         '(?i)bearer\\s+[A-Za-z0-9._-]{16,}', 'Bearer [REDACTED_TOKEN]'),
         '[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\\.[A-Za-z]{2,}', '[REDACTED_EMAIL]'),
         '\\b[0-9]{3}-[0-9]{2}-[0-9]{4}\\b', '[REDACTED_SSN]'),
         '\\+[0-9][0-9 -]{7,16}[0-9]', '[REDACTED_PHONE]');

CREATE OR REPLACE MATERIALIZED VIEW cdl.auth0.auth0_events_v
  SCHEDULE EVERY 15 MINUTES
AS
WITH ranked AS (
  SELECT
    b.*,
    ROW_NUMBER() OVER (PARTITION BY detail_data_log_id ORDER BY _z_ts_received ASC, id ASC) AS rn,
    COUNT(*)     OVER (PARTITION BY detail_data_log_id)                             AS delivery_count
  FROM cdl.auth0.bronze_auth0 b
  WHERE detail_data_log_id IS NOT NULL
)
SELECT
  -- When
  r.detail_data_log_id                                                   AS log_id,
  r.detail_data_date                                                     AS event_time,
  r._z_ts_received                                                       AS ingest_time,
  unix_timestamp(r._z_ts_received) - unix_timestamp(r.detail_data_date)  AS ingest_lag_sec,
  r.delivery_count,
  r.id                                                                   AS eb_id,

  -- What
  r.detail_data_type                                                     AS event_code,
  c.event_name,
  coalesce(c.event_category, 'unknown')                                  AS event_category,
  coalesce(c.action, 'unknown')                                          AS outcome,
  c.cim_datamodel,
  c.detection_priority,
  c.event_code IS NOT NULL                                               AS known_event_code,
  cdl.auth0.redact_pii(r.detail_data_description)                         AS description,
  cdl.auth0.redact_pii(get_json_object(r.detail_data_details, '$.error.message')) AS error_message,

  -- Who
  -- user_id: enterprise connections can embed an email (samlp|conn|jane@corp.com),
  -- keep the connection prefix, hash the rest
  CASE WHEN r.detail_data_user_id LIKE '%@%'
       THEN concat(regexp_extract(r.detail_data_user_id, '^(.*\\|)', 1),
                   sha2(concat(secret('cdl-auth0', 'user_salt'), lower(r.detail_data_user_id)), 256))
       ELSE nullif(r.detail_data_user_id, '')
  END                                                                    AS user_id,
  CASE WHEN nullif(r.detail_data_user_name, '') IS NOT NULL
       THEN sha2(concat(secret('cdl-auth0', 'user_salt'), lower(trim(r.detail_data_user_name))), 256)
  END                                                                    AS user_hash,
  CASE WHEN r.detail_data_user_name LIKE '%@%'
       THEN regexp_replace(r.detail_data_user_name, '^(.)[^@]*@', '$1***@')
       WHEN nullif(r.detail_data_user_name, '') IS NOT NULL
       THEN concat(left(r.detail_data_user_name, 1), '***')
  END                                                                    AS user_masked,
  lower(regexp_extract(r.detail_data_user_name, '@(.+)$', 1))            AS user_domain,
  -- user_key: one consistent pivot per person (hash of username, else user_id)
  coalesce(
    CASE WHEN nullif(r.detail_data_user_name, '') IS NOT NULL
         THEN sha2(concat(secret('cdl-auth0', 'user_salt'), lower(trim(r.detail_data_user_name))), 256) END,
    CASE WHEN r.detail_data_user_id LIKE '%@%'
         THEN concat(regexp_extract(r.detail_data_user_id, '^(.*\\|)', 1),
                     sha2(concat(secret('cdl-auth0', 'user_salt'), lower(r.detail_data_user_id)), 256))
         ELSE nullif(r.detail_data_user_id, '')
    END)                                                                AS user_key,
  r.detail_data_connection                                               AS connection,
  r.detail_data_strategy                                                 AS strategy,
  r.detail_data_strategy_type                                            AS strategy_type,

  -- From where
  nullif(r.detail_data_ip, '')                                           AS src_ip,
  CASE WHEN nullif(r.detail_data_ip, '') IS NULL THEN NULL
       WHEN r.detail_data_ip LIKE '%:%' THEN concat_ws(':', slice(split(r.detail_data_ip, ':'), 1, 4))
       ELSE substring_index(r.detail_data_ip, '.', 3)
  END                                                                    AS ip_prefix,
  nullif(r.detail_data_client_ip, '')                                    AS client_ip,
  r.detail_data_user_agent                                               AS user_agent,
  r.detail_data_location_info_country_code                               AS geo_country,
  r.detail_data_location_info_subdivision_code                           AS geo_region,
  r.detail_data_location_info_city_name                                  AS geo_city,
  r.detail_data_location_info_latitude                                   AS geo_lat,
  r.detail_data_location_info_longitude                                  AS geo_lon,
  r.detail_data_security_context_ja3                                     AS tls_ja3,
  r.detail_data_security_context_ja4                                     AS tls_ja4,

  -- To what
  r.detail_data_tenant_name                                              AS tenant_name,
  r.detail_data_environment_name                                         AS environment_name,
  r.detail_data_client_id                                                AS app_client_id,
  r.detail_data_client_name                                              AS app_name,
  r.detail_data_audience                                                 AS api_audience,
  r.detail_data_scope                                                    AS scope,
  r.detail_data_hostname                                                 AS dest_host,
  r.detail_data_auth0_client_name                                        AS sdk_name,
  r.detail_data_auth0_client_version                                     AS sdk_version,

  -- Correlation
  get_json_object(r.detail_data_details, '$.session_id')                 AS session_id,
  r.detail_data_tracking_id                                              AS tracking_id,

  -- MFA and risk
  get_json_object(r.detail_data_details, '$.authenticator.type')         AS mfa_factor,
  get_json_object(r.detail_data_details, '$.prompts[*].performed_amr')   AS auth_amr_raw,
  get_json_object(r.detail_data_details, '$.riskAssessment.confidence')  AS risk_confidence,
  get_json_object(r.detail_data_details, '$.riskAssessment.assessments.UntrustedIP.confidence')      AS risk_untrusted_ip,
  get_json_object(r.detail_data_details, '$.riskAssessment.assessments.NewDevice.confidence')        AS risk_new_device,
  get_json_object(r.detail_data_details, '$.riskAssessment.assessments.ImpossibleTravel.confidence') AS risk_impossible_travel,

  -- Admin / Management API
  lower(get_json_object(r.detail_data_details, '$.request.method'))      AS api_method,
  cdl.auth0.redact_pii(get_json_object(r.detail_data_details, '$.request.path')) AS api_path,
  CAST(get_json_object(r.detail_data_details, '$.response.statusCode') AS INT) AS api_status,
  CASE WHEN get_json_object(r.detail_data_details, '$.request.auth.user.user_id') LIKE '%@%'
       THEN concat(regexp_extract(get_json_object(r.detail_data_details, '$.request.auth.user.user_id'), '^(.*\\|)', 1),
                   sha2(concat(secret('cdl-auth0', 'user_salt'),
                               lower(get_json_object(r.detail_data_details, '$.request.auth.user.user_id'))), 256))
       ELSE get_json_object(r.detail_data_details, '$.request.auth.user.user_id')
  END                                                                    AS admin_actor_id,
  get_json_object(r.detail_data_details, '$.request.auth.strategy')      AS admin_auth_strategy,
  CASE WHEN r.detail_data_type IN ('sapi', 'mgmt_api_read', 'fapi')
       THEN coalesce(CASE WHEN get_json_object(r.detail_data_details, '$.request.auth.user.user_id') LIKE '%@%'
                            THEN concat(regexp_extract(get_json_object(r.detail_data_details, '$.request.auth.user.user_id'), '^(.*\\|)', 1),
                                        sha2(concat(secret('cdl-auth0', 'user_salt'),
                                                    lower(get_json_object(r.detail_data_details, '$.request.auth.user.user_id'))), 256))
                            ELSE get_json_object(r.detail_data_details, '$.request.auth.user.user_id')
                       END,
                     r.detail_data_client_id)
  END                                                                    AS actor_key,
  get_json_object(r.detail_data_details, '$.accessedSecrets')            AS accessed_secrets
FROM ranked r
LEFT JOIN cdl.auth0.event_catalog c
  ON r.detail_data_type = c.event_code
WHERE r.rn = 1;

-- Notes
-- * Raw details, request/response bodies and _z_raw are intentionally NOT
--   exposed. Query bronze directly only for forensics.
-- * user_id, admin_actor_id and actor_key: when they embed an email (enterprise
--   connections, e.g. samlp|conn|user@corp) the part after the last | is hashed.
-- * description, error_message and api_path go through redact_pii().
-- * actor_key = admin user id, or the client id when the Management API was
--   called with a machine-to-machine token.
-- * Confirm the JSON paths against sample data with DQ-13 (parse rates).
