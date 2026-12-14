# CDL Intake Form, version 5

This form works for any kind of log source: applications, databases, servers, network and security devices, cloud services, identity systems, endpoints, IoT and medical devices, and containers.

It has two parts. **Part 1** is completed by the requestor (the owner of the platform, service or device estate) and takes about 20 to 30 minutes. **Part 2** is completed by the technical owner of each log source and takes about 10 to 20 minutes per source. The CDL team sends Part 2 to the technical owners named in Part 1, together with the target settings page for each source's category.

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
| A7 | Where does it run? (Select all that apply.) | Multi-select: Company data center / Office, plant, lab or clinical site / Customer sites (for example hospitals) / AWS / Azure / Google Cloud / Vendor-hosted SaaS / On devices in the field / Not sure | R |
| A8 | Where is it located, and whose data does it handle? | Dropdown: US only / EU only / Both US and EU / Located in US but handles EU residents' data / Other region / Not sure | R |

### Section B. Risk and sensitivity

For network or security devices, answer B1 and B4 for the traffic that passes through or is inspected.

| # | Question | Type | Req |
|---|---|---|---|
| B1 | Who uses or connects to it directly? (Select all that apply.) | Multi-select: Employees / Contractors or vendors / Customers or patients / Other systems or devices only / Not applicable | R |
| B2 | Is it reachable from the public internet, or does it sit at the network edge? | Yes / No / Not sure | R |
| B3 | Is it part of a medical device or product regulated by the FDA, EU MDR or a similar body? Receiving data from such devices does not count, and a login service used by a device's app is not itself the device. | Yes / No / Not sure | R |
| B4 | What types of sensitive data does it store, process or see? (Select all that apply.) | Multi-select: Patient health data (PHI) / Personal data (PII) / Payment card data / Credentials or secrets / None / Not sure | R |
| B5 | Is it in PCI DSS scope (part of the cardholder data environment), and could logs contain full card numbers or security codes? | Dropdown: In scope, logs may contain card data / In scope, logs do not contain card data / Not in scope / Not sure | C (if B4 includes Payment card data) |
| B6 | Do you process any of this data on behalf of customers under a contract (for example a BAA or DPA with a hospital)? | Yes / No / Not sure | C (if B1 includes Customers or patients) |
| B7 | Data classification under policy I1-05, if known. As a guide, patient health data and payment card data are Highly Restricted. | Dropdown: Highly Restricted / Restricted / Internal Use Only / Public / Not sure | O |
| B8 | How was the classification decided? | Dropdown: Confirmed by the Privacy office / My judgement using the guide / Not yet confirmed | C (if B7 answered) |
| B9 | Do any test, training or development environments contain real customer, patient or employee data? | Yes / No / No such environments / Not sure | R |

### Section C. Purpose and timing

| # | Question | Type | Req |
|---|---|---|---|
| C1 | What do you need these logs for? Select all that apply and mark the main purpose. | Multi-select: Alerts on threats / Investigating incidents / Fraud monitoring / Compliance or audit evidence / Keeping logs longer than today / Operations or troubleshooting / Other | R |
| C2 | Specific use cases, if you have them in mind (for example "alert on admin sign-ins from new countries", "report on access to patient records for audit"). | Short text | O |
| C3 | Is there a deadline driving this request? | Dropdown: None / Audit finding / Regulatory commitment / Product launch / Remediation of an issue / Other | R |
| C4 | Deadline date | Date | C (if C3 is not None) |
| C5 | Reference ID, or "Pending, will send by [date]" | Short text | C (if Audit finding or Regulatory commitment) |
| C6 | Owner of the finding or commitment and, in one sentence, what it requires. If you do not have this yet, write "Will send with the reference ID". | Short text | C (if Audit finding or Regulatory commitment) |
| C7 | How long must the logs be kept? If you are not sure, the CDL team will confirm with Records or Legal. As a guide, PCI DSS requires 12 months, with 3 months quickly searchable. | Dropdown: Less than 12 months / 12 months / More than 12 months up to 3 years / Over 3 years / Not sure | R |
| C8 | How much of that period must be quickly searchable? | Dropdown: 30 days / 3 months / 12 months / Not sure | C (if C7 is a period) |
| C9 | Who set the retention period? | Dropdown: Regulation (please name it) / Audit finding / Legal / My own estimate / Not sure | C (if C7 is a period) |

### Section D. Readiness

| # | Question | Type | Req |
|---|---|---|---|
| D1 | Which environments exist? Please answer for the platform overall; technical owners will confirm per source. Use your own names. Not having a Stage environment does not block onboarding. For device estates or network gear with one environment, choose Prod. | Multi-select: Dev / Test or QA / Stage or pre-prod / Training / Prod / Field devices / Lab or bench / Other (please name) | R |
| D2 | Who will need to search this data after onboarding? | Multi-select: SOC only / My team / Product security or PSIRT / Audit or compliance / Other / Not sure | R |
| D3 | Will your team need help building dashboards, reports or alerts on this data? | Yes / No / Not sure | O |

### Section E. Log sources (one row per source)

Name the team that approves configuration changes as the technical owner. If another team transports the logs or already holds a central copy, list it in Notes.

| Column | Type | Req |
|---|---|---|
| Source name (for example "Customer portal access log", "Firewall traffic logs", "Pump management console audit", "EKS control plane logs") | Short text | R |
| Source category. Hints: cloud-native network logs (VPC flow, WAF, NSG) are Cloud service or SaaS; devices or appliances the company builds or ships are IoT or medical device; VPN gateways are Network or security device. | Dropdown: Application / Database / Operating system or server / Network or security device / Cloud service or SaaS / Identity / Endpoint or EDR / IoT or medical device / Container or Kubernetes / Other | R |
| Secondary category, if it fits two (for example identity SaaS, or application logs from containers) | Dropdown: Application / Database / Operating system or server / Network or security device / Cloud service or SaaS / Identity / Endpoint or EDR / IoT or medical device / Container or Kubernetes / Other | O |
| Product or technology (vendor, product and version, if known) | Short text | R |
| What does it record? Select all that apply; "Not sure" is fine, as the technical owner will confirm in Part 2. | Multi-select: Sign-ins and sign-outs / Who viewed or changed records or data / Admin and configuration changes / Network traffic or connections / DNS or web requests / Process, file or device activity / Cloud API activity / Security alerts / Errors and debugging / Performance and health / Not sure | R |
| Could the log contain customer, patient, card or personal data? | Yes / No / Not sure | R |
| Technical owner (lead): the team that approves configuration changes to this source (name, team, email) | Short text | R |
| Notes: other teams involved, any team holding a central copy, and a size you know (users, devices, hosts or sites) | Short text | O |

### What happens next

> 1. **Intake review.** The CDL team reviews requests at the intake review meeting [cadence to be confirmed]. Each log source is assessed for security value and effort, and the outcome is one of: Onboard now, Phase 2, or Deferred. You can expect a decision within [turnaround to be confirmed].
> 2. **Technical details.** We will send Part 2 to each technical owner you listed and copy you on each one. If a Part 2 has not been returned after [5] working days, we will let you know.
> 3. **Where your data goes.** Logs are sent to the Cyber Data Lake first and then forwarded to Splunk for security monitoring. Data from EU systems stays in the EU lake. If a log source already sends data to Splunk or another tool, we will agree with you whether that feed continues or is replaced.
> 4. **Sensitive data.** During onboarding, we will agree with you and the Privacy office how customer, patient, card and personal data in the logs is protected. Nothing changes without Privacy approval. Access to sensitive data in Splunk for teams outside the SOC is also decided with Privacy.
> 5. **Onboarding steps, if approved.** Onboarding starts in a lower environment where one exists, moves to pre-prod if you have one, and then to production.
>    - **Change request (CR):** your team raises a CR for any configuration changes, and the CDL team validates the result.
>    - **Privacy Risk Assessment (PRA):** completed by the CDL team.
>    - **SLC documents and Data Processing Agreement (DPA):** approvals your team provides before production. The CDL team will walk you through each one when you reach that stage.
>    - **Other approval paths:** for SaaS settings, validated or regulated systems (for example medical devices under quality design controls) and PCI systems, the CDL team agrees the matching approval path with your change, quality or compliance owner.
>    - These approval steps have lead times that cannot be shortened [typical times to be confirmed].
> 6. **Deadlines.** If this request is tied to an audit deadline, we recommend letting your auditor know early. We can help you agree interim evidence while onboarding is in progress.
> 7. **Cost.** [Chargeback policy to be confirmed.]
>
> [ ] **R:** I understand that logs are sent to the CDL before Splunk and that onboarding includes approval steps. The CDL team will explain each step my team is asked to complete.

## Part 2: Technical owner (one per log source)

Answer the core questions for every source, then the extra questions for the source's category (and secondary category, if given). Always answer X4 if the source runs in AWS, Azure, Google Cloud or a SaaS service. If you only transport the logs or hold a central copy, answer T1, T1b, T4, T5, T10 and T11, plus one line on the landing account and region.

| # | Question | Type | Req |
|---|---|---|---|
| T1 | Source name, category, and the region where this source runs or its logs are held (pre-filled from Part 1; please correct the region if needed) | Short text | R |
| T1b | Where would the logs be collected from? | Dropdown: Each device or host / A manager or console / A log collector or forwarder / A vendor or management cloud that relays it / A central copy owned by another team / Not sure | R |
| T2 | Product, version and edition (for devices, model and firmware; for databases, the engine) | Short text | R |
| T3 | For each environment (or account, tenant, cluster or site group), is this logging switched on today, compared with the attached target settings page? If you have not received the page, answer for what is on today and list anything you know is off. (For example: Prod: Yes, Test: Partly, Dev: No) | Short text | R |
| T4 | How can the logs be sent or accessed? (Select all that apply.) | Multi-select: Native cloud export (for example CloudTrail, Azure diagnostic settings) / Cloud storage with notifications (S3 with SQS, Blob with Event Grid) / Cloud log service subscription (CloudWatch Logs, Log Analytics) / Event stream (Kafka, Event Hubs, EventBridge, Firehose) / API / Syslog / Flow export (NetFlow, IPFIX) / Relayed by a gateway or management platform / Files on a server / Database table / Vendor console or integration / Already sent by an agent (please name it) / Not sure | R |
| T5 | How quickly are the logs available? | Dropdown: Real time / Within an hour / Batched or buffered (delayed when offline) / Daily batch / Not sure | R |
| T6 | Log format | Dropdown: JSON / CEF or LEEF / Syslog text / CSV / Windows event log / Database rows / Flow records / Vendor format / Not sure | O |
| T7 | Are these logs already sent somewhere central today? (Select all that apply, and note if only some logs, sites or environments are sent.) | Multi-select: Splunk / Another tool (please name it) / Another team holds the central copy (name the team and location) / Partly (please say which) / No / Not sure | R |
| T7b | Should the existing feed keep running after CDL onboarding, and who owns it? | Dropdown: Keep running / Can be replaced by the CDL / Not sure | C (if T7 is not No) |
| T8 | Approximate daily volume. Add the peak factor in Notes if you know it (for example "3x at month end"). | Dropdown: Under 1 GB / 1 to 10 GB / 10 to 100 GB / 100 to 500 GB / Over 500 GB / Not sure | O |
| T9 | Fields that may contain sensitive data (for example user name, patient ID, IP address tied to a person, query text, card numbers, security codes, tokens or secrets). Please say if clinical or patient events share the same log. Answer only for fields you know; otherwise write Not sure. | Short text | O |
| T10 | Other teams needed to collect this source (for example network team, DBA, cloud platform team, vendor) | Short text | O |
| T11 | Is there anything that could affect collection? (Select all that apply.) | Multi-select: Change freeze (please give dates) / No new agents allowed / Vendor support or licence needed / New cloud or vendor cost (who pays?) / Performance testing needed / Validated or regulated system (changes need requalification) / Another team must approve (please name) / Other | O |
| X1 | Application or Database: is user activity logged with a user ID, and are reads of sensitive records captured or only changes? | Short text | C (Application, Database) |
| X2 | Operating system or server: roughly how many hosts per environment, and which operating systems? | Short text | C (Operating system or server) |
| X3a | Network or security device: how many devices, at which sites or network segments? | Short text | C (Network or security device) |
| X3b | Network or security device: is traffic logging on for all rules, or only some? Which log types are off or unlicensed on some devices? | Short text | C (Network or security device) |
| X3c | Network or security device: are any categories excluded from logging for privacy today (for example health or banking web traffic)? | Short text | C (Network or security device) |
| X4 | Cloud service or SaaS: which accounts, subscriptions or tenants are in scope per environment, and any to exclude (for example sandboxes)? Which regions? Is a native log export already enabled? | Short text | C (Cloud service or SaaS, Container or Kubernetes, or any source running in cloud or SaaS) |
| X5 | Identity: which tenants or directories, with region, plan and vendor log retention for each? Are both user sign-ins and admin changes available, and are admin sign-ins in this system or another identity provider? | Short text | C (Identity) |
| X6 | Endpoint or EDR: how many endpoints, which management console, and does the vendor offer a log stream or API? | Short text | C (Endpoint or EDR) |
| X7a | IoT or medical device: how many devices, at which sites, and what share of the fleet produces this log (for example by firmware version)? | Short text | C (IoT or medical device) |
| X7b | IoT or medical device: do logs come from the devices directly, or through a gateway or management platform? | Short text | C (IoT or medical device) |
| X7c | IoT or medical device: are the devices regulated, and what approval and lead time apply to configuration or firmware changes? | Short text | C (IoT or medical device) |
| X7d | IoT or medical device: are there customer-site constraints (for example hospital IT approval or customer opt-outs)? | Short text | C (IoT or medical device) |
| X8 | Container or Kubernetes: which clusters? Which control plane log types are off compared with the target settings? Are node logs (kubelet and OS journal) needed? For application containers, which namespaces or services? | Short text | C (Container or Kubernetes) |
