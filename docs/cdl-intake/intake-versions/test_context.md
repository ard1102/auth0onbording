# Context (shared)
- Cyber Data Lake (CDL) on Databricks, two lakes: US and EU (EU device data stays in EU). Medallion: bronze raw (immutable), silver, gold. Data then forwarded to Splunk where the SOC monitors.
- Intake = decide whether and when to onboard (prioritization). Onboarding = implementation after approval. Intake item = an application/platform; its telemetry sources are listed.
- Intake review meetings start in January. Manager wants a LIGHTWEIGHT form, based on the old Splunk onboarding form.
- Onboarding path after approval: dev -> QA -> stage (needs approved CR, app team changes config, CDL validates) -> prod (CDL completes PRA; app team completes SLC docs, DPA, other approvals). These gates have fixed lead times.
- A vendor called "Ziz" builds and maintains pipeline connectors.
- Proposed additions already identified (not yet in form): environments available + real PHI in non-prod; hosting + DB engine; log category (audit/access vs debug); PHI/PII in log content per source; retention requirement; ADD/SDD available; "What happens next" section with acknowledgement of lower-to-prod path.

# Scenario
New request from Prem (application team): "Onboarding eHR DB & Application log into the splunk." eHR = electronic health record system, so patient data (PHI, HIPAA). Prem expected Splunk directly; it will now go CDL then Splunk.
