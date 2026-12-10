-- =====================================================================
-- Auth0 SOC gold table (Databricks SQL materialized view)
-- The one table the SOC queries and Splunk receives. One row per event.
-- Field reference: docs/soc_schema.md
--
-- Built from cdl.auth0.auth0_events_v (01_auth0_events_view.sql).
-- Enrichment columns (asn, isp, ip_reputation, is_tor_vpn, app_criticality,
-- app_phi_scope) are present but NULL until those feeds exist, so Splunk
-- field extractions and dashboards do not change when they are added.
--
-- Sensitive data: free text is redacted and embedded emails in IDs are hashed in
-- the base table; pii_leak re-checks every text column here and sets
-- forward_to_splunk = false on any hit (reported by DQ-14).
--
-- Not included on purpose: raw details, request/response bodies, _z_* columns,
-- raw usernames, city and latitude/longitude (kept in the CDL base table only).
-- =====================================================================

CREATE OR REPLACE MATERIALIZED VIEW cdl.auth0.auth0_soc_gold
  SCHEDULE EVERY 15 MINUTES
AS
WITH logins AS (
  -- first-seen flags: computed over interactive and password-grant successes only
  SELECT e.*,
         coalesce(e.error_message, e.description)                             AS reason_src,
         CASE WHEN e.event_code IN ('s', 'sepft') THEN
           min(CASE WHEN e.event_code IN ('s', 'sepft') THEN e.event_time END)
             OVER (PARTITION BY e.user_key, e.src_ip) = e.event_time END        AS is_new_ip_for_user,
         CASE WHEN e.event_code IN ('s', 'sepft') THEN
           min(CASE WHEN e.event_code IN ('s', 'sepft') THEN e.event_time END)
             OVER (PARTITION BY e.user_key, e.geo_country) = e.event_time END   AS is_new_country_for_user,
         CASE WHEN e.event_code IN ('s', 'sepft') THEN
           min(CASE WHEN e.event_code IN ('s', 'sepft') THEN e.event_time END)
             OVER (PARTITION BY e.user_key) = e.event_time END                  AS is_first_login_for_user
  FROM cdl.auth0.auth0_events_v e
)
SELECT
  -- When
  l.event_time,
  l.ingest_time,
  l.ingest_lag_sec,
  l.delivery_count,

  -- What happened
  l.log_id,
  l.event_code,
  l.event_name,
  l.event_category,
  l.outcome,
  l.cim_datamodel,
  CASE
    WHEN l.cim_datamodel = 'Authentication' AND l.outcome = 'success' THEN 'success'
    WHEN l.cim_datamodel = 'Authentication' AND l.outcome IN ('failure', 'blocked') THEN 'failure'
    WHEN l.api_method = 'post'           THEN 'created'
    WHEN l.api_method IN ('patch', 'put') THEN 'modified'
    WHEN l.api_method = 'delete'         THEN 'deleted'
    WHEN l.api_method = 'get'            THEN 'read'
    WHEN l.event_code = 'sdu'            THEN 'deleted'
    WHEN l.event_code IN ('ss', 'si', 'sui') THEN 'created'
    WHEN l.cim_datamodel = 'Change'      THEN 'modified'
    ELSE l.outcome
  END                                                       AS cim_action,
  CASE
    WHEN l.event_code IN ('s', 'f', 'fp', 'fu', 'fcoa', 'scoa') THEN 'interactive_login'
    WHEN l.event_code IN ('sepft', 'fepft')                   THEN 'password_grant'
    WHEN l.event_code IN ('seccft', 'feccft')                 THEN 'client_credentials'
    WHEN l.event_code IN ('sertft', 'fertft', 'ferrt')        THEN 'refresh_token'
    WHEN l.event_code IN ('seacft', 'feacft')                 THEN 'authorization_code'
    WHEN l.event_code IN ('sede', 'fede')                     THEN 'device_code'
    WHEN l.event_code IN ('ssa', 'fsa')                       THEN 'silent_auth'
    WHEN l.event_code IN ('ss', 'fs')                         THEN 'signup'
    WHEN l.event_code IN ('cls', 'cs', 'fepotpft')            THEN 'passwordless'
    WHEN l.event_code IN ('secte', 'fecte')                   THEN 'custom_token_exchange'
    WHEN l.event_code LIKE 'gd\\_%'                           THEN 'mfa'
  END                                                       AS auth_flow,
  CASE l.detection_priority WHEN 'P1' THEN 'high' WHEN 'P2' THEN 'medium' ELSE 'low' END AS severity,
  coalesce(l.error_message, l.description)                  AS reason,

  -- Who
  l.user_key,
  l.user_masked,
  l.user_domain,
  l.user_id,
  CASE
    WHEN l.event_code IN ('sapi', 'mgmt_api_read', 'fapi') AND l.admin_actor_id IS NOT NULL THEN 'admin'
    WHEN l.event_code IN ('sapi', 'mgmt_api_read', 'fapi') THEN 'service'
    WHEN l.event_code IN ('seccft', 'feccft') THEN 'service'
    WHEN l.user_key IS NOT NULL THEN 'user'
    ELSE 'unknown'
  END                                                       AS actor_type,
  l.actor_key,
  l.admin_actor_id,
  l.connection,
  l.strategy,
  l.strategy_type                                           AS connection_type,

  -- From where
  l.src_ip,
  l.ip_prefix,
  l.client_ip,
  l.geo_country,
  l.geo_region,
  CAST(NULL AS STRING)                                      AS asn,            -- planned: ASN database
  CAST(NULL AS STRING)                                      AS isp,            -- planned: ASN database
  CAST(NULL AS STRING)                                      AS ip_reputation,  -- planned: threat-intel feed
  CAST(NULL AS BOOLEAN)                                     AS is_tor_vpn,     -- planned: Tor exit / VPN list
  l.user_agent,
  CASE WHEN l.user_agent LIKE '% / %' THEN trim(substring_index(l.user_agent, ' / ', 1))
       ELSE nullif(regexp_extract(l.user_agent, '(Edg|Chrome|Firefox|Safari|okhttp|curl|python-requests)[/ ]?[0-9.]*', 0), '')
  END                                                       AS ua_browser,
  CASE WHEN l.user_agent LIKE '% / %' THEN trim(substring_index(l.user_agent, ' / ', -1))
       WHEN l.user_agent RLIKE 'Windows' THEN 'Windows'
       WHEN l.user_agent RLIKE 'iPhone|iPad|iOS' THEN 'iOS'
       WHEN l.user_agent RLIKE 'Android' THEN 'Android'
       WHEN l.user_agent RLIKE 'Mac OS X|Macintosh' THEN 'macOS'
       WHEN l.user_agent RLIKE 'Linux' THEN 'Linux'
  END                                                       AS ua_os,
  l.user_agent RLIKE '(?i)(curl|wget|python|go-http-client|java/|axios|node-fetch|postman|httpclient|headless)' AS ua_is_automation,
  l.tls_ja3,
  l.tls_ja4,

  -- To what
  l.tenant_name,
  l.environment_name,
  l.app_client_id,
  l.app_name,
  CAST(NULL AS STRING)                                      AS app_criticality, -- planned: app inventory
  CAST(NULL AS STRING)                                      AS app_phi_scope,   -- planned: app inventory
  l.api_audience,
  l.scope,
  l.dest_host,
  l.sdk_name,
  l.sdk_version,

  -- How and risk
  CASE WHEN l.auth_amr_raw LIKE '%mfa%' OR l.event_code IN ('gd_auth_succeed', 'gd_recovery_succeed') THEN true
       WHEN l.event_code IN ('s', 'sepft') THEN false
  END                                                       AS mfa_used,
  l.mfa_factor,
  l.risk_confidence,
  l.risk_untrusted_ip,
  l.risk_new_device,
  l.risk_impossible_travel,
  CASE WHEN l.event_category = 'attack_protection' THEN l.event_code END AS protection_action,
  l.is_new_ip_for_user,
  l.is_new_country_for_user,
  l.is_first_login_for_user,

  -- Admin changes
  l.api_method,
  l.api_path,
  l.api_status,
  CASE regexp_extract(l.api_path, '^/api/v2/([^/?]+)', 1)
    WHEN 'clients'           THEN 'application'
    WHEN 'client-grants'     THEN 'grant'
    WHEN 'connections'       THEN 'connection'
    WHEN 'roles'             THEN 'role'
    WHEN 'users'             THEN 'user'
    WHEN 'organizations'     THEN 'organization'
    WHEN 'log-streams'       THEN 'log_stream'
    WHEN 'attack-protection' THEN 'security_policy'
    WHEN 'guardian'          THEN 'mfa_policy'
    WHEN 'actions'           THEN 'code'
    WHEN 'rules'             THEN 'code'
    WHEN 'hooks'             THEN 'code'
    WHEN 'tenants'           THEN 'tenant_settings'
    WHEN 'resource-servers'  THEN 'api'
    WHEN ''                  THEN NULL
    ELSE regexp_extract(l.api_path, '^/api/v2/([^/?]+)', 1)
  END                                                       AS change_object,
  l.accessed_secrets,

  -- Correlation
  l.session_id,
  l.tracking_id,
  l.eb_id,

  -- PII gate: last check on every free-text column before Splunk.
  -- A hit means redaction missed something: the row is held back (see DQ-14).
  concat_ws(' ', l.reason_src, l.user_id, l.admin_actor_id, l.actor_key, l.api_path,
            l.user_agent, l.app_name, l.connection, l.scope, l.session_id, l.tracking_id)
    RLIKE '[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\\.[A-Za-z]{2,}|eyJ[A-Za-z0-9_-]{8,}\\.[A-Za-z0-9_-]{8,}\\.|(?i)bearer\\s+[A-Za-z0-9._-]{16,}'
                                                            AS pii_leak,

  -- Routing
  l.event_code <> 'resource_cleanup'
    AND NOT coalesce(concat_ws(' ', l.reason_src, l.user_id, l.admin_actor_id, l.actor_key, l.api_path,
                               l.user_agent, l.app_name, l.connection, l.scope, l.session_id, l.tracking_id)
          RLIKE '[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\\.[A-Za-z]{2,}|eyJ[A-Za-z0-9_-]{8,}\\.[A-Za-z0-9_-]{8,}\\.|(?i)bearer\\s+[A-Za-z0-9._-]{16,}', false)
                                                            AS forward_to_splunk
FROM logins l;
