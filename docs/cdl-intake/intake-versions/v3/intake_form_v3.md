# CDL Intake Form, version 3

Two parts. **Part 1** is filled in by the requestor (app or platform owner), about 15 minutes. **Part 2** is filled in by the technical owner of each log source (DBA, server or app admin), about 5 minutes per source. The CDL team sends Part 2 to the technical owners named in Part 1.

R = required, O = optional, C = conditional.

## Part 1: Requestor

### Section A. About the platform

| # | Question | Type | Req |
|---|---|---|---|
| A1 | Platform name. One platform per form. A platform's owner is the team that approves changes to it. Not sure whether a related system belongs here? List it as a source and add a note; the CDL team will decide whether to split it. | Short text | R |
| A2 | What does it do and who uses it? (1 to 2 sentences) | Short text | R |
| A3 | Is this a new platform, or adding sources to a platform already in the CDL? | Dropdown: New platform / Add sources to an existing platform (give intake ID) | R |
| A4 | Business owner: the person who owns the data and has the right to share it (name, team, email) | Short text | R |
| A5 | Security contact for the platform, if known. If unknown, write Unknown and the CDL team will look it up. | Short text | O |
| A6 | Where is the platform hosted? | Dropdown: Company data center / AWS / Azure / Google Cloud / Vendor-hosted SaaS / Mix / Not sure | R |
| A7 | Where are the servers or cloud accounts, and whose data does it handle? | Dropdown: US only / EU only / Both US and EU / Hosted in US, but handles EU people's data / Other region / Not sure | R |

### Section B. Risk and sensitivity

| # | Question | Type | Req |
|---|---|---|---|
| B1 | Who signs in to this platform directly? Count people whose data it holds only if they sign in to it. (select all) | Multi-select: Employees / Contractors or vendors / Customers or patients / Other systems only | R |
| B2 | Can people reach it from the public internet without VPN or the office network? | Yes / No / Not sure | R |
| B3 | Is this platform part of a medical device or product regulated by FDA, EU MDR or similar? Receiving readings from devices does not count. | Yes / No / Not sure | R |
| B4 | What sensitive data does the platform store or process? (select all) | Multi-select: Patient health data (PHI) / Personal data (PII) / Payment card data / None / Not sure | R |
| B5 | Data classification under policy I1-05, if known. Hint: patient health data or payment card data is Highly Restricted. | Dropdown: Highly Restricted / Restricted / Internal Use Only / Public / Not sure | O |
| B6 | Who confirmed the classification? | Dropdown: Privacy office / My judgement using the hint / Not confirmed | C (if B5 answered) |
| B7 | Do any test, training or development environments contain real patient or customer data? | Yes / No / No such environments / Not sure | R |

### Section C. Why and when

| # | Question | Type | Req |
|---|---|---|---|
| C1 | What do you need these logs for? Select all, and mark the main one. | Multi-select: Alerts on threats / Investigating incidents / Fraud monitoring / Compliance or audit evidence / Keeping logs longer than today / Operations or troubleshooting / Other | R |
| C2 | Is there a deadline? | Dropdown: None / Audit finding / Regulatory commitment / Product launch / Fixing an issue / Other | R |
| C3 | Deadline date | Date | C (if C2 is not None) |
| C4 | Reference ID, or "Pending, will send by [date]" | Short text | C (if Audit finding or Regulatory commitment) |
| C5 | Finding owner in Internal Audit or Compliance, and what the finding requires (one sentence) | Short text | C (if Audit finding or Regulatory commitment) |
| C6 | Do the logs need to be kept for a set period? | Dropdown: No specific need / Up to 1 year / 1 to 3 years / Over 3 years / Not sure | R |
| C7 | Who set that period? | Dropdown: Regulation (name it) / Audit finding / Legal / My own estimate / Not sure | C (if C6 is a period) |

### Section D. Readiness

| # | Question | Type | Req |
|---|---|---|---|
| D1 | Which environments does the platform have? Use your own names. Not having a Stage environment does not block you. | Multi-select: Dev / Test or QA / Stage or pre-prod / Training / Prod / Other (name) | R |
| D2 | Do architecture or design documents (ADD/SDD) exist? | Yes / In progress / No / Not sure | O |
| D3 | Who needs to search this data after onboarding? | Multi-select: SOC only / My team / Audit or compliance / Other / Not sure | R |

### Section E. Log sources (one row per source)

| Column | Type | Req |
|---|---|---|
| Source name (for example "eHR user access audit log", "eHR database audit") | Short text | R |
| Product or technology (vendor, product, version if known) | Short text | R |
| What does it record? (select all) | Multi-select: Sign-ins and sign-outs / Who viewed or changed records or data / Admin and configuration changes / Security alerts / Errors and debugging / Performance and health / Not sure | R |
| Could the log contain patient or personal data? | Yes / No / Not sure | R |
| Technical owner: the team or person who can change this system's configuration (name, team, email) | Short text | R |
| Notes | Short text | O |

### What happens next

> 1. **Intake review.** The CDL team reviews requests at the intake review meeting [cadence to be confirmed]. We score each log source for security value and effort and decide: Onboard now, Phase 2, or Deferred. You will hear back within [turnaround to be confirmed].
> 2. **Technical details.** We will send a short Part 2 to each technical owner you listed.
> 3. **Where your data goes.** Logs go to the Cyber Data Lake first, then to Splunk for security monitoring. EU data stays in the EU lake.
> 4. **Patient and personal data.** During onboarding we will agree with you and the Privacy office how patient and personal data in logs is protected. Nothing changes without Privacy approval. Access for non-SOC teams to patient data in Splunk is also decided with Privacy.
> 5. **Onboarding steps, if approved.** Lower environments first (dev or test), then pre-prod if you have one, then production.
>    - **Change request (CR):** your team raises a CR for configuration changes; the CDL team tests the result.
>    - **Privacy Risk Assessment (PRA):** completed by the CDL team.
>    - **SLC documents and Data Processing Agreement (DPA):** your team's approvals for production. The CDL team will explain each one when you get there.
>    - These approval steps have lead times that cannot be shortened [typical times to be confirmed].
> 6. **Deadlines.** If you have an audit deadline, tell your auditor early. We can help agree interim evidence while onboarding is in progress.
> 7. **Cost.** [Chargeback policy to be confirmed.]
>
> [ ] **R:** I understand that logs go to the CDL before Splunk and that onboarding has approval steps. The CDL team will explain each step my team is asked to do.

## Part 2: Technical owner (one per log source)

| # | Question | Type | Req |
|---|---|---|---|
| T1 | Source name (pre-filled from Part 1) | Short text | R |
| T2 | Product, version and, for databases, the engine (for example SQL Server 2019) | Short text | R |
| T3 | Is this logging or auditing switched on today? | Yes, fully / Partly (say what) / No / Not sure | R |
| T4 | How can the logs be sent or accessed? (select all) | Multi-select: Built-in cloud log export / API / Syslog / Files on a server / Database table / Vendor integration / Already sent by an agent (name it) / Not sure | R |
| T5 | Log format | Dropdown: JSON / CEF or LEEF / Syslog text / CSV / Windows event log / Database rows / Vendor format / Not sure | O |
| T6 | Which environments produce this log? | Multi-select: Dev / Test or QA / Stage / Training / Prod | R |
| T7 | Is it already sent somewhere central today? | Splunk / Another tool (name it) / No / Not sure | R |
| T8 | Roughly how much per day? | Under 1 GB / 1 to 10 GB / 10 to 100 GB / Over 100 GB / Not sure | O |
| T9 | Fields that may hold patient or personal data (for example patient name, MRN, query text) | Short text | O |
| T10 | Can the system mask or drop fields before sending? | Yes / No / Not sure | O |
| T11 | Anything that would make collection hard (agent install restrictions, change freeze, vendor support needed) | Short text | O |
