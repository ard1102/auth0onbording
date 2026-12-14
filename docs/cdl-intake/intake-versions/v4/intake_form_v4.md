# CDL Intake Form, version 4

This form works for any kind of log source: applications, databases, servers, network and security devices, cloud services, identity systems, endpoints, IoT and medical devices, and containers.

It has two parts. **Part 1** is completed by the requestor (the owner of the platform, service or device estate) and takes about 15 minutes. **Part 2** is completed by the technical owner of each log source and takes about 10 to 15 minutes per source, or up to 25 minutes if other teams need to be consulted. The CDL team sends Part 2 to the technical owners named in Part 1.

R = required, O = optional, C = conditional.

## Part 1: Requestor

### Section A. About the request

| # | Question | Type | Req |
|---|---|---|---|
| A1 | Name of the platform, service or device estate (for example "Customer portal", "Corporate firewalls", "Infusion pump fleet", "Payments Kubernetes cluster"). Please use one form per platform or estate. If you are unsure whether something belongs here, list it as a log source and add a note. | Short text | R |
| A2 | Briefly describe what it does and who or what relies on it (1 to 2 sentences). | Short text | R |
| A3 | What kind of request is this? | Dropdown: New platform or estate / Adding sources to something already in the CDL (provide the intake ID) | R |
| A4 | Business owner (name, team, email). The person accountable for the platform or estate. | Short text | R |
| A5 | Data owner, if different from the business owner: the person who can approve sharing this data (name, team, email). If you are unsure, leave it blank and the CDL team will confirm with the Privacy office. | Short text | O |
| A6 | Security contact, if known. If not, write Unknown and the CDL team will look it up. | Short text | O |
| A7 | Where does it run? (Select all that apply.) | Multi-select: Company data center / Office, plant, lab or clinical site / AWS / Azure / Google Cloud / Vendor-hosted SaaS / On devices in the field / Not sure | R |
| A8 | Where is it located, and whose data does it handle? | Dropdown: US only / EU only / Both US and EU / Located in US but handles EU residents' data / Other region / Not sure | R |

### Section B. Risk and sensitivity

| # | Question | Type | Req |
|---|---|---|---|
| B1 | Who uses or connects to it directly? (Select all that apply.) | Multi-select: Employees / Contractors or vendors / Customers or patients / Other systems or devices only / Not applicable | R |
| B2 | Is it reachable from the public internet, or does it sit at the network edge? | Yes / No / Not sure | R |
| B3 | Is it part of a medical device or product regulated by the FDA, EU MDR or a similar body? Receiving data from such devices does not count. | Yes / No / Not sure | R |
| B4 | What types of sensitive data does it store, process or see? (Select all that apply.) | Multi-select: Patient health data (PHI) / Personal data (PII) / Payment card data / Credentials or secrets / None / Not sure | R |
| B5 | Data classification under policy I1-05, if known. As a guide, patient health data and payment card data are Highly Restricted. | Dropdown: Highly Restricted / Restricted / Internal Use Only / Public / Not sure | O |
| B6 | How was the classification decided? | Dropdown: Confirmed by the Privacy office / My judgement using the guide / Not yet confirmed | C (if B5 answered) |
| B7 | Do any test, training or development environments contain real customer, patient or employee data? | Yes / No / No such environments / Not sure | R |

### Section C. Purpose and timing

| # | Question | Type | Req |
|---|---|---|---|
| C1 | What do you need these logs for? Select all that apply and mark the main purpose. | Multi-select: Alerts on threats / Investigating incidents / Fraud monitoring / Compliance or audit evidence / Keeping logs longer than today / Operations or troubleshooting / Other | R |
| C2 | Is there a deadline driving this request? | Dropdown: None / Audit finding / Regulatory commitment / Product launch / Remediation of an issue / Other | R |
| C3 | Deadline date | Date | C (if C2 is not None) |
| C4 | Reference ID, or "Pending, will send by [date]" | Short text | C (if Audit finding or Regulatory commitment) |
| C5 | Owner of the finding or commitment and, in one sentence, what it requires. If you do not have this yet, write "Will send with the reference ID". | Short text | C (if Audit finding or Regulatory commitment) |
| C6 | Do the logs need to be kept for a specific period? If you are not sure, the CDL team will confirm with Records or Legal. | Dropdown: No specific need / Up to 1 year / 1 to 3 years / Over 3 years / Not sure | R |
| C7 | Who set that period? | Dropdown: Regulation (please name it) / Audit finding / Legal / My own estimate / Not sure | C (if C6 is a period) |

### Section D. Readiness

| # | Question | Type | Req |
|---|---|---|---|
| D1 | Which environments exist? Please use your own names. Not having a Stage environment does not block onboarding. For device estates or network gear with only one environment, choose Prod. | Multi-select: Dev / Test or QA / Stage or pre-prod / Training / Prod / Other (please name) | R |
| D2 | Do architecture or design documents exist? | Yes / In progress / No / Not sure | O |
| D3 | Who will need to search this data after onboarding? | Multi-select: SOC only / My team / Audit or compliance / Other / Not sure | R |

### Section E. Log sources (one row per source)

| Column | Type | Req |
|---|---|---|
| Source name (for example "Customer portal access log", "Firewall traffic logs", "Pump management console audit", "EKS control plane logs") | Short text | R |
| Source category | Dropdown: Application / Database / Operating system or server / Network or security device / Cloud service or SaaS / Identity / Endpoint or EDR / IoT or medical device / Container or Kubernetes / Other | R |
| Product or technology (vendor, product and version, if known) | Short text | R |
| What does it record? Select all that apply; "Not sure" is fine, as the technical owner will confirm in Part 2. | Multi-select: Sign-ins and sign-outs / Who viewed or changed records or data / Admin and configuration changes / Network traffic or connections / DNS or web requests / Process, file or device activity / Cloud API activity / Security alerts / Errors and debugging / Performance and health / Not sure | R |
| Could the log contain customer, patient or personal data? | Yes / No / Not sure | R |
| Technical owner (lead): the team that approves configuration changes to this source (name, team, email). If another team runs it day to day, please name both. | Short text | R |
| Notes, including any other teams involved | Short text | O |

### What happens next

> 1. **Intake review.** The CDL team reviews requests at the intake review meeting [cadence to be confirmed]. Each log source is assessed for security value and effort, and the outcome is one of: Onboard now, Phase 2, or Deferred. You can expect a decision within [turnaround to be confirmed].
> 2. **Technical details.** We will send Part 2 to each technical owner you listed and copy you on each one. If a Part 2 has not been returned after [5] working days, we will let you know.
> 3. **Where your data goes.** Logs are sent to the Cyber Data Lake first and then forwarded to Splunk for security monitoring. Data from EU systems stays in the EU lake.
> 4. **Sensitive data.** During onboarding, we will agree with you and the Privacy office how customer, patient and personal data in the logs is protected. Nothing changes without Privacy approval. Access to sensitive data in Splunk for teams outside the SOC is also decided with Privacy.
> 5. **Onboarding steps, if approved.** Onboarding starts in a lower environment where one exists, moves to pre-prod if you have one, and then to production.
>    - **Change request (CR):** your team raises a CR for any configuration changes, and the CDL team validates the result.
>    - **Privacy Risk Assessment (PRA):** completed by the CDL team.
>    - **SLC documents and Data Processing Agreement (DPA):** approvals your team provides before production. The CDL team will walk you through each one when you reach that stage.
>    - These approval steps have lead times that cannot be shortened [typical times to be confirmed].
> 6. **Deadlines.** If this request is tied to an audit deadline, we recommend letting your auditor know early. We can help you agree interim evidence while onboarding is in progress.
> 7. **Cost.** [Chargeback policy to be confirmed.]
>
> [ ] **R:** I understand that logs are sent to the CDL before Splunk and that onboarding includes approval steps. The CDL team will explain each step my team is asked to complete.

## Part 2: Technical owner (one per log source)

Core questions, answered for every source. Then answer only the extra questions for your source category.

| # | Question | Type | Req |
|---|---|---|---|
| T1 | Source name, category and the system it is collected from (pre-filled from Part 1) | Short text | R |
| T2 | Product, version and edition (for devices, model and firmware; for databases, the engine) | Short text | R |
| T3 | For each environment you have, is this logging switched on today? Please answer against the target settings the CDL team has pre-filled for this source category. (For example: Prod: Yes, Test: Partly, Dev: No) | Short text | R |
| T4 | How can the logs be sent or accessed? (Select all that apply.) | Multi-select: Native cloud export (for example CloudTrail, Azure diagnostic settings) / Event stream (Kafka, Event Hubs, EventBridge) / API / Syslog / Flow export (NetFlow, IPFIX) / Files on a server / Database table / Vendor console or integration / Already sent by an agent (please name it) / Not sure | R |
| T5 | How quickly are the logs available? | Dropdown: Real time / Within an hour / Daily batch / Not sure | R |
| T6 | Log format | Dropdown: JSON / CEF or LEEF / Syslog text / CSV / Windows event log / Database rows / Vendor format / Not sure | O |
| T7 | Are these logs already sent somewhere central today? (Select all that apply, and note if only some logs, sites or environments are sent.) | Multi-select: Splunk / Another tool (please name it) / Partly (please say which) / No / Not sure | R |
| T8 | Approximate daily volume | Dropdown: Under 1 GB / 1 to 10 GB / 10 to 100 GB / Over 100 GB / Not sure | O |
| T9 | Fields that may contain customer, patient or personal data (for example user name, patient ID, IP address tied to a person, query text). Please answer only for fields you know; otherwise write Not sure. | Short text | O |
| T10 | Other teams needed to collect this source (for example network team, DBA, cloud platform team, vendor) | Short text | O |
| T11 | Is there anything that could affect collection? (Select all that apply.) | Multi-select: Change freeze (please give dates) / No new agents allowed / Vendor support or licence needed / Performance testing needed / Validated or regulated system (changes need requalification) / Another team must approve (please name) / Other | O |
| X1 | Application or Database: is user activity logged with a user ID, and are reads of sensitive records captured or only changes? | Short text | C (Application, Database) |
| X2 | Operating system or server: how many hosts per environment (rough), and which operating systems? | Short text | C (Operating system or server) |
| X3 | Network or security device: how many devices, which sites or network segments, and is traffic logging on for all rules or only some? | Short text | C (Network or security device) |
| X4 | Cloud service or SaaS: which accounts, subscriptions or tenants, and which regions? Is a native log export already enabled? | Short text | C (Cloud service or SaaS, Container or Kubernetes) |
| X5 | Identity: which tenants or directories, and are both user sign-ins and admin changes available? | Short text | C (Identity) |
| X6 | Endpoint or EDR: how many endpoints, which management console, and does the vendor offer a log stream or API? | Short text | C (Endpoint or EDR) |
| X7 | IoT or medical device: how many devices at which sites, do logs come from the devices or a gateway or management console, and are the devices regulated (changes need vendor or quality approval)? | Short text | C (IoT or medical device) |
| X8 | Container or Kubernetes: which clusters, and are control plane audit logs, node logs and application container logs all needed? | Short text | C (Container or Kubernetes) |
