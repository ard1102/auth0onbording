# Auth0 to CDL onboarding

- Auth0_Onboarding_Process.docx: onboarding process (SOP)
- Auth0_CDL_Onboarding_Tracker.xlsx: onboarding tracker (example data)
- code/: normalizer, DLT pipeline, event catalog, tests
- sql/01_auth0_events_view.sql: day-1 base table (dedupe, parse, pseudonymize)
- sql/10_data_quality_checks.sql: DQ-01 to DQ-13
- sql/20_threat_use_cases.sql: TU-01 to TU-22
- docs/day1_use_cases.md: what each check and use case does, plus the enrichment backlog
- sql/30_auth0_soc_gold.sql: SOC gold table (one row per event, what Splunk receives)
- docs/soc_schema.md: SOC schema field reference (source, tier, live or planned, why)

- `Auth0_SOC_Field_Mapping_Tracker.xlsx`: field map (bronze to base to gold/Splunk), masking rules, derived-field SQL, use case coverage. Regenerate with `tools/tracker/build.py`.
