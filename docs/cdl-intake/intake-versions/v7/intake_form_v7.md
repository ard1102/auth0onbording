# CDL Intake Form, version 7

Tell us who you are and what you expect from the Cyber Data Lake (CDL). About 10 minutes. If your application has a PRA or DPP, attach it and skip the questions marked "skip if attached".

Detailed technical questions (log formats, collection, mappings, retention, access) come later, during onboarding, once the request is approved.

R = required, O = optional, C = only if it applies.

## Part 1: Requestor

### Section 1. Who you are

| # | Question | Type | Req |
|---|---|---|---|
| 1 | Application or platform name | Short text | R |
| 2 | Business purpose: what it does and who uses it (1 to 2 sentences) | Short text | R |
| 3a | Business owner (name, team, email) | Short text | R |
| 3b | Technical contact (name, team, email) | Short text | R |
| 3c | Security contact (name, team, email), if known | Short text | O |
| 3d | Onboarding contact, if different from the technical contact (name, team, email, phone) | Short text | O |
| 3e | Issues and incidents contact: who we reach if logs stop or there is a security incident (team or on-call, email, phone, hours covered) | Short text | R |
| 4 | Is this a net-new onboarding request or an enhancement to an existing onboarding? | Dropdown: Net-new / Enhancement to existing onboarding | R |

### Section 2. Your documents

| # | Question | Type | Req |
|---|---|---|---|
| 5 | Does the application have a Privacy Risk Assessment (PRA)? Please attach or link it. | Dropdown: Yes, attached or linked / In progress / No / Not sure | R |
| 6 | Does it have a Data Protection Plan (DPP)? Please attach or link it. | Dropdown: Yes, attached or linked / In progress / No / Not sure | R |
| 7 | Skip if PRA or DPP attached: data classification | Dropdown: Highly Restricted / Restricted / Internal Use Only / Public / Not sure | C |
| 7a | Skip if PRA or DPP attached: where is it hosted, and whose data does it handle? | Dropdown: US only / EU only / Both US and EU / US-based but handles EU residents' data / Other / Not sure | C |
| 8 | Does the platform match any of these? (select all) | Multi-select: Internet-facing / Customer-facing / Identity-related / Supports regulated products or devices / None of these / Not sure | R |

### Section 3. What you expect from us

| # | Question | Type | Req |
|---|---|---|---|
| 9 | What is driving this request? (select all) | Multi-select: Security / Fraud / Compliance / Operational / Business | R |
| 10 | What outcomes do you expect? (select all) | Multi-select: Telemetry storage only / Threat detection / Incident response / Fraud monitoring / Compliance reporting / Investigations / Other | R |
| 11 | Is there a required target date, audit finding, regulatory commitment, product launch, remediation effort or other deadline? | Dropdown: None / Audit finding / Regulatory commitment / Product launch / Remediation effort / Other deadline | R |
| 11a | Only if there is a deadline: date and reference (or "pending") | Short text | C |

### Section 4. Your telemetry sources (one row per source)

| Column | Type | Req |
|---|---|---|
| Telemetry source (for example "Auth0 tenant logs", "CloudTrail", "Application logs") | Short text | R |
| Key technology or vendor | Short text | R |
| Already collected in Splunk or another centralized platform? | Dropdown: Splunk / Other centralized platform / Not collected centrally / Not sure | R |
| High-level volume estimate | Dropdown: Under 1 GB per day / 1 to 10 GB / 10 to 100 GB / Over 100 GB / Not sure | O |
| Notes | Short text | O |

### What happens next

> 1. The CDL team reviews your request at the intake review meeting and decides, for each telemetry source: Onboard now, Phase 2 or Deferred.
> 2. If approved, onboarding starts. We will work with your technical contact on log formats, collection, mappings, retention, access and detection content.
> 3. Logs go to the Cyber Data Lake first, then to Splunk for security monitoring.
