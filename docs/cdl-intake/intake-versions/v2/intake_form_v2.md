# CDL Intake Form, version 2

20 platform questions (contacts count as one block) plus a 9-column source table. R = required, O = optional, C = conditional.

### Section A. About the platform

| # | Question | Type | Req |
|---|---|---|---|
| A1 | Platform name (one application per form; submit related systems with different owners separately) | Short text | R |
| A2 | What does it do and who uses it? (1 to 2 sentences) | Short text | R |
| A3 | Is this a new request or an addition to a platform already in the CDL? | Dropdown: New platform / Add sources to an existing platform (give intake ID) | R |
| A4 | CMDB / ServiceNow application ID, if known | Short text | O |
| A5 | Contacts: Business owner (R), Technical contact: the person who can change the server or app configuration (R), Security contact: the security owner for the app in the CMDB; if unknown, write Unknown and the CDL team will look it up (O) | Name, team, email per role | R |
| A6 | Where is the platform hosted? | Dropdown: Company data center / AWS / Azure / Google Cloud / Vendor-hosted SaaS / Mix / Not sure | R |
| A7 | Where are the servers or cloud accounts, and whose data does it handle? | Dropdown: US only / EU only / Both US and EU / Hosted in US, but handles EU people's data / Other region / Not sure | R |

### Section B. Risk and sensitivity

| # | Question | Type | Req |
|---|---|---|---|
| B1 | Who uses this platform? (select all) | Multi-select: Employees / Contractors or vendors / Customers or patients / Other systems only | R |
| B2 | Can people reach it from the public internet (without VPN or office network)? | Yes / No / Not sure | R |
| B3 | Does it support a medical device or product regulated by FDA, EU MDR or similar? | Yes / No / Not sure | R |
| B4 | What sensitive data does it store or process? (select all) | Multi-select: PHI / PII / Payment card / None / Not sure | R |
| B5 | Data classification under policy I1-05, if known. Hint: patient data (PHI) or payment card data is Highly Restricted. Who confirmed it? | Dropdown: Highly Restricted / Restricted / Internal Use Only / Public / Not sure | O |
| B6 | Do test or development environments contain real patient or customer data? | Yes / No / No test environments / Not sure | R |
| B7 | How critical is this platform to the business? | Dropdown: Critical (outage stops the business or patient care) / Important / Standard / Not sure | R |

### Section C. Why and when

| # | Question | Type | Req |
|---|---|---|---|
| C1 | What is the main reason you need these logs? | Dropdown: Security monitoring / Fraud / Compliance or audit / Operations / Business reporting | R |
| C2 | What will the logs mainly be used for? (plus "other uses", optional multi-select) | Dropdown: Alerts on threats / Investigating incidents / Fraud monitoring / Compliance or audit reports / Keeping logs longer than today / Just storing them / Other | R |
| C3 | Is there a deadline? | Dropdown: None / Audit finding / Regulatory commitment / Product launch / Fixing an issue / Other | R |
| C4 | Deadline date, reference ID, and what the finding or commitment requires (one sentence) | Date + short text | C (R if C3 is not None; reference ID required for Audit finding or Regulatory commitment) |

### Section D. Readiness

| # | Question | Type | Req |
|---|---|---|---|
| D1 | Which environments does the platform have? | Multi-select: Dev / QA / Stage / Prod | R |
| D2 | Do architecture or design documents (ADD/SDD) exist? | Yes / In progress / No / Not sure | O |
| D4 | Who needs to search this data in Splunk after onboarding? | Multi-select: SOC only / My team / Audit or compliance / Other / Not sure | R |
| D3 | Do you need logs kept for a set period? (shown if C2 = compliance or keeping logs longer) | Dropdown: No specific need / Up to 1 year / 1 to 3 years / Over 3 years / Required by regulation (name it) | C |

### Section E. Log sources (one row per source)

| Column | Type | Req |
|---|---|---|
| Source name (for example "eHR application audit log", "eHR database audit trail") | Short text | R |
| Product / technology (vendor, product, version, DB engine) | Short text | R |
| What kind of events does it record? | Dropdown: Sign-ins and access / User or admin actions (audit trail) / Patient or customer record access / Security alerts / Errors and debugging / Performance and health / Not sure | R |
| How can the logs be sent or accessed? | Dropdown: Built-in cloud log export / API / Syslog / Files on a server / Database table / Already sent by an agent / Not sure | R |
| Could the log contain patient or personal data? | Yes / No / Not sure | R |
| Location | US / EU | C (R if A7 = Both or EU-data option) |
| Is this logging or auditing switched on today? | Yes / No / Not sure | R |
| Where is it collected today? | Splunk / Other central platform / Not collected / Not sure | R |
| Roughly how much per day? | Under 1 GB / 1 to 10 GB / 10 to 100 GB / Over 100 GB / Not sure | O |
| Notes | Short text | O |

### What happens next

> 1. **Intake review.** The CDL team reviews requests at the regular intake review meeting (starting January). We score each log source for security value and effort. The decision is one of: Onboard now, Phase 2, or Deferred. We will contact you if we have questions.
> 2. **Where your data goes.** Logs are sent to the Cyber Data Lake first, then forwarded to Splunk for security monitoring. They are not sent to Splunk directly. EU data stays in the EU lake.
> 3. **Onboarding path, if approved.** Dev, then QA, then Stage, then Production.
>    - Stage needs an approved Change Request (CR). Your team raises the CR and makes the configuration change, and the CDL team validates it.
>    - Production needs a Privacy Risk Assessment (PRA) completed by the CDL team, plus SLC documents, a Data Processing Agreement (DPA) and other approvals from your team.
>    - These approval steps have fixed lead times and cannot be sped up.
> 4. **What we will ask from your team during onboarding:** design documents (ADD/SDD), sample logs, field details, and confirmation that masking or hashing at the source is turned off (the CDL masks sensitive data centrally).
>
> [ ] **R:** I understand that approved logs go to the CDL before Splunk, that onboarding moves through Dev, QA, Stage and Production with the approvals above, and that my team owns the CR, SLC and DPA steps.

