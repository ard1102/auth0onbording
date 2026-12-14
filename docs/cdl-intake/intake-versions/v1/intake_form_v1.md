# CDL Intake Form (current version)


## A. Platform
1. Application / platform name  (guidance: e.g. 'Customer Identity Platform')
2. Platform description  (guidance: What it does and who uses it, in 1 to 2 sentences)
3. Business contact  (guidance: Name, team, email. Owns the business need)
4. Technical contact  (guidance: Name, team, email. First point of contact for configuration and issues)
5. Security contact  (guidance: Name, team, email. Security owner for the platform)
6. Region  (guidance: Where the platform's devices and data are hosted. Decides US or EU lake)  [dropdown: US | EU | US and EU]

## B. Classification
7. Is the platform internet-facing?  (guidance: Reachable from the public internet)  [dropdown: Yes | No | Unknown]
8. Is the platform customer-facing?  (guidance: Used directly by external customers or patients)  [dropdown: Yes | No | Unknown]
9. Is the platform identity-related?  (guidance: Authentication, authorization, user or account management)  [dropdown: Yes | No | Unknown]
10. Does it support regulated products or devices?  (guidance: e.g. medical devices or products under regulatory oversight)  [dropdown: Yes | No | Unknown]
11. Does the telemetry contain regulated data?  (guidance: GDPR, HIPAA, PCI or other. Name them)  [dropdown: Yes | No | Unknown]
12. Privacy sensitivity classification (Ref policy I1-05)  (guidance: Attach supporting evidence)  [dropdown: Highly Restricted | Restricted | Internal Use Only | Public | Does Not Apply (No Structured Data)]

## C. Purpose and drivers
13. Business purpose  (guidance: Why is this telemetry being requested? Compliance, audit, detection, other)
14. Primary driver  (guidance: Security, fraud, compliance, operational or business)  [dropdown: Security | Fraud | Compliance | Operational | Business]
15. Expected outcomes  (guidance: What will the data be used for? Pick the main one; list others in the cell comment or next to it)  [dropdown: Telemetry storage only | Threat detection | Incident response | Fraud monitoring | Compliance reporting | Investigations | Extended retention (business telemetry) | Other]
16. Deadline or commitment type  (guidance: Audit finding, regulatory commitment, product launch, remediation, other)  [dropdown: None | Audit finding | Regulatory commitment | Product launch | Remediation effort | Other deadline]
17. Target date and reference  (guidance: Date plus the finding, ticket or commitment ID)

## D. Current state
18. Request type  (guidance: Net-new onboarding or enhancement to existing onboarding)  [dropdown: Net-new onboarding | Enhancement to existing onboarding]
19. Is the telemetry already collected centrally?  (guidance: Splunk, another platform, or not at all)  [dropdown: Splunk | Other centralized platform | Not collected centrally | Unknown]
20. Is there a Splunk App or TA available?  (guidance: Name it if known; otherwise 'Unknown')

## E. Telemetry sources used by the platform (one row each)

## E. Telemetry sources table (one row per source)
Columns: Telemetry source | Technology / vendor | Already collected in [Splunk | Other centralized platform | Not collected centrally | Unknown] | Est. daily volume (GB/day) | Notes

# Internal scoring rubric (CDL only, not shown to requestor)
Security Value High: Identity or authentication events; cloud control plane; internet-facing or customer-facing platform; regulated data or regulated products; directly enables priority detections; tied to an audit finding or regulatory commitment
Security Value Medium: Supports investigations and incident response; enables some detections when correlated with other sources; internal business-critical application
Security Value Low: Operational or debug data with no clear detection use; storage only; duplicates telemetry already collected
Effort Low: Existing connector or onboarding pattern; standard or native format (JSON, CEF, cloud-native event bus); no custom parsing; low volume; single region
Effort Medium: Known source type with new configuration; some parsing or field mapping; moderate volume; masking of a few sensitive fields
Effort High: Custom connector needed (Ziz build); custom or unstructured format; high volume; legacy device needing an agent; heavy PII or PHI masking; both US and EU regions
Matrix (Value x Effort Low/Med/High): High: Onboard Now/Onboard Now/Phase 2; Medium: Onboard Now/Phase 2/Deferred; Low: Phase 2/Deferred/Deferred. Deadline can move up one level.

# Intake Analysis columns (CDL fills per source)
Intake ID, Platform, Telemetry source, Region, Primary driver, Security Value, Effort, Detection opportunity?, Existing pattern or connector?, Already in Splunk?, Deadline/commitment, Target date, Suggested recommendation, Final decision, Rationale, Status, Review date, Owner