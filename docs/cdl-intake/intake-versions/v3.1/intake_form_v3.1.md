# CDL Intake Form, version 3.1

This form has two parts. **Part 1** is completed by the requestor (the application or platform owner) and takes about 15 minutes. **Part 2** is completed by the technical owner of each log source and takes about 10 to 15 minutes per source, or up to 25 minutes if other teams need to be consulted. The CDL team sends Part 2 to the technical owners named in Part 1.

R = required, O = optional, C = conditional.

## Part 1: Requestor

### Section A. About the platform

| # | Question | Type | Req |
|---|---|---|---|
| A1 | Platform name. Please use one form per platform. If you are unsure whether a related system belongs here, list it as a log source and add a note; the CDL team will advise whether it needs its own request. | Short text | R |
| A2 | Briefly describe what the platform does and who uses it (1 to 2 sentences). | Short text | R |
| A3 | Is this a new platform, or are you adding log sources to a platform already in the CDL? | Dropdown: New platform / Adding sources to an existing platform (provide the intake ID) | R |
| A4 | Business owner (name, team, email). This is usually you, the application owner. | Short text | R |
| A5 | Data owner, if different from the business owner: the person who can approve sharing this data (name, team, email). In clinical systems this is often the CMIO, a clinical operations lead or a data steward. If you are unsure, leave it blank and the CDL team will confirm with the Privacy office. | Short text | O |
| A6 | Security contact for the platform, if known. If not, write Unknown and the CDL team will look it up. | Short text | O |
| A7 | Where is the platform hosted? | Dropdown: Company data center / AWS / Azure / Google Cloud / Vendor-hosted SaaS / Mix / Not sure | R |
| A8 | Where are the servers or cloud accounts located, and whose data does the platform handle? | Dropdown: US only / EU only / Both US and EU / Hosted in US but handles EU residents' data / Other region / Not sure | R |

### Section B. Risk and sensitivity

| # | Question | Type | Req |
|---|---|---|---|
| B1 | Who signs in to the platform directly? Please count only people who log in to it, not everyone whose data it holds. (Select all that apply.) | Multi-select: Employees / Contractors or vendors / Customers or patients / Other systems only | R |
| B2 | Can users reach the platform from the public internet without VPN or the company network? | Yes / No / Not sure | R |
| B3 | Is the platform part of a medical device or product regulated by the FDA, EU MDR or a similar body? Receiving readings from devices does not count. | Yes / No / Not sure | R |
| B4 | What types of sensitive data does the platform store or process? (Select all that apply.) | Multi-select: Patient health data (PHI) / Personal data (PII) / Payment card data / None / Not sure | R |
| B5 | Data classification under policy I1-05, if known. As a guide, patient health data and payment card data are Highly Restricted. | Dropdown: Highly Restricted / Restricted / Internal Use Only / Public / Not sure | O |
| B6 | How was the classification decided? | Dropdown: Confirmed by the Privacy office / My judgement using the guide / Not yet confirmed | C (if B5 answered) |
| B7 | Do any test, training or development environments contain real patient or customer data? | Yes / No / No such environments / Not sure | R |

### Section C. Purpose and timing

| # | Question | Type | Req |
|---|---|---|---|
| C1 | What do you need these logs for? Select all that apply and mark the main purpose. | Multi-select: Alerts on threats / Investigating incidents / Fraud monitoring / Compliance or audit evidence / Keeping logs longer than today / Operations or troubleshooting / Other | R |
| C2 | Is there a deadline driving this request? | Dropdown: None / Audit finding / Regulatory commitment / Product launch / Remediation of an issue / Other | R |
| C3 | Deadline date | Date | C (if C2 is not None) |
| C4 | Reference ID, or "Pending, will send by [date]" | Short text | C (if Audit finding or Regulatory commitment) |
| C5 | Owner of the finding or commitment (for example in Internal Audit or Compliance) and, in one sentence, what it requires. If you do not have this yet, write "Will send with the reference ID". | Short text | C (if Audit finding or Regulatory commitment) |
| C6 | Do the logs need to be kept for a specific period? If you are not sure, the CDL team will confirm with Records or Legal. | Dropdown: No specific need / Up to 1 year / 1 to 3 years / Over 3 years / Not sure | R |
| C7 | Who set that period? | Dropdown: Regulation (please name it) / Audit finding / Legal / My own estimate / Not sure | C (if C6 is a period) |

### Section D. Readiness

| # | Question | Type | Req |
|---|---|---|---|
| D1 | Which environments does the platform have? Please use your own names. Not having a Stage environment does not block onboarding. | Multi-select: Dev / Test or QA / Stage or pre-prod / Training / Prod / Other (please name) | R |
| D2 | Do architecture or design documents (ADD/SDD) exist? | Yes / In progress / No / Not sure | O |
| D3 | Who will need to search this data after onboarding? | Multi-select: SOC only / My team / Audit or compliance / Other / Not sure | R |

### Section E. Log sources (one row per source)

| Column | Type | Req |
|---|---|---|
| Source name (for example "eHR user access audit log" or "eHR database audit") | Short text | R |
| Product or technology (vendor, product and version, if known) | Short text | R |
| What does it record? Select all that apply; "Not sure" is fine, as the technical owner will confirm in Part 2. | Multi-select: Sign-ins and sign-outs / Who viewed or changed records or data / Admin and configuration changes / Security alerts / Errors and debugging / Performance and health / Not sure | R |
| Could the log contain patient or personal data? | Yes / No / Not sure | R |
| Technical owner (lead): the team that approves configuration changes to this system (name, team, email). If another team runs it day to day, please name both. | Short text | R |
| Notes, including any other teams involved | Short text | O |

### What happens next

> 1. **Intake review.** The CDL team reviews requests at the intake review meeting [cadence to be confirmed]. Each log source is assessed for security value and effort, and the outcome is one of: Onboard now, Phase 2, or Deferred. You can expect a decision within [turnaround to be confirmed].
> 2. **Technical details.** We will send Part 2 to each technical owner you listed and copy you on each one. If a Part 2 has not been returned after [5] working days, we will let you know.
> 3. **Where your data goes.** Logs are sent to the Cyber Data Lake first and then forwarded to Splunk for security monitoring. Data from EU systems stays in the EU lake.
> 4. **Patient and personal data.** During onboarding, we will agree with you and the Privacy office how patient and personal data in the logs is protected. Nothing changes without Privacy approval. Access to patient data in Splunk for teams outside the SOC is also decided with Privacy.
> 5. **Onboarding steps, if approved.** Onboarding starts in a lower environment (dev or test), moves to pre-prod if you have one, and then to production.
>    - **Change request (CR):** your team raises a CR for any configuration changes, and the CDL team validates the result.
>    - **Privacy Risk Assessment (PRA):** completed by the CDL team.
>    - **SLC documents and Data Processing Agreement (DPA):** approvals your team provides before production. The CDL team will walk you through each one when you reach that stage.
>    - These approval steps have lead times that cannot be shortened [typical times to be confirmed].
> 6. **Deadlines.** If this request is tied to an audit deadline, we recommend letting your auditor know early. We can help you agree interim evidence while onboarding is in progress.
> 7. **Cost.** [Chargeback policy to be confirmed.]
>
> [ ] **R:** I understand that logs are sent to the CDL before Splunk and that onboarding includes approval steps. The CDL team will explain each step my team is asked to complete.

## Part 2: Technical owner (one per log source)

| # | Question | Type | Req |
|---|---|---|---|
| T1 | Source name and the system it is collected from (pre-filled from Part 1) | Short text | R |
| T2 | Product, version and edition, and for databases the engine (for example SQL Server 2019 Enterprise) | Short text | R |
| T3 | For each environment you have, is this logging switched on today? Please answer against the target settings the CDL team has pre-filled for this source type. (For example: Prod: Yes, Test: Partly, Training: No, Dev: Not sure) | Short text | R |
| T4 | How can the logs be sent or accessed? (Select all that apply.) | Multi-select: Built-in cloud log export / API / Syslog / Files on a server / Database table / Vendor integration / Already sent by an agent (please name it) / Not sure | R |
| T5 | How quickly are the logs available? | Dropdown: Real time / Within an hour / Daily batch / Not sure | R |
| T6 | Log format | Dropdown: JSON / CEF or LEEF / Syslog text / CSV / Windows event log / Database rows / Vendor format / Not sure | O |
| T7 | Are these logs already sent somewhere central today? (Select all that apply, and note if only some logs or environments are sent.) | Multi-select: Splunk / Another tool (please name it) / Partly (please say which) / No / Not sure | R |
| T8 | Approximate daily volume | Dropdown: Under 1 GB / 1 to 10 GB / 10 to 100 GB / Over 100 GB / Not sure | O |
| T9 | Fields that may contain patient or personal data (for example patient name, MRN or query text). Please answer only for fields you know; otherwise write Not sure. | Short text | O |
| T10 | Other teams needed to collect this source (for example DBA, Epic database team, Splunk team) | Short text | O |
| T11 | Is there anything that could affect collection? (Select all that apply.) | Multi-select: Change freeze (please give dates) / No new agents allowed / Vendor support or licence needed / Performance testing needed / Another team must approve (please name) / Other | O |
