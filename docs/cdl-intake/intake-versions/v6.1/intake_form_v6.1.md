# CDL Intake Form, version 6.1 (lite)

**Part 1** is for the requestor: 18 short questions plus a list of log sources, about 15 minutes. **Part 2** goes to the technical owner of each log source: about 10 to 12 minutes per source. Questions marked "only if" appear only when they apply.

R = required, O = optional, C = only if it applies.

## Part 1: Requestor

### Section A. About the platform

| # | Question | Type | Req |
|---|---|---|---|
| A1 | Platform, service or device estate name | Short text | R |
| A2 | What does it do, and who or what relies on it? (1 to 2 sentences) | Short text | R |
| A3 | Business owner (name, team, email) | Short text | R |
| A3a | Onboarding contact: the person the CDL team works with day to day during onboarding (name, team, email, phone). Write "Same" if it is the business owner. | Short text | R |
| A3b | Issues and incidents contact: who we reach if logs stop, data looks wrong, or there is a security incident involving this platform (team or on-call, email, phone or pager, and hours covered). | Short text | R |
| A4 | Where does it run? (select all) | Multi-select: Company data center / Company site (office, plant, lab) / Customer sites (for example hospitals) / AWS / Azure / Google Cloud / Vendor SaaS / Devices in the field / Not sure | R |
| A5 | Where is it located, and whose data does it handle? | Dropdown: US only / EU only / Both US and EU / US-based but handles EU residents' data / Other / Not sure | R |
| A6 | How critical is the platform to the business? Use the CMDB tier if you know it. | Dropdown: Critical (patient safety, revenue or company-wide impact if down) / High / Medium / Low / Not sure | R |
| A7 | Is it planned to be retired, replaced or migrated in the next 12 months? | Dropdown: No / Retiring / Replacing or migrating / Not sure | R |
| A7a | Only if retiring, replacing or migrating: what changes, and when? | Short text | C |

### Section B. Risk

| # | Question | Type | Req |
|---|---|---|---|
| B1 | Is it reachable from the internet, or at the network edge? | Yes / No / Not sure | R |
| B2 | Is it a regulated or validated system? | Dropdown: Part of a medical device or product (FDA, EU MDR) / Validated GxP system (for example 21 CFR Part 11) / Both / No / Not sure | R |
| B3 | What sensitive data does it hold, process or see? (select all) | Multi-select: Patient health data / Personal data / Payment card data / Credentials or secrets / None / Not sure | R |
| B3a | Only if payment card data: is it in PCI DSS scope? | Dropdown: Yes, and logs may contain card data / Yes, logs have no card data / No / Not sure | C |
| B3b | Only if patient or customer data: do you handle it for customers under a contract (for example a BAA or DPA)? | Yes / No / Not sure | C |
| B4 | Do test, training or dev environments hold real customer, patient or employee data? | Yes / No / No such environments / Not sure | R |

### Section C. Purpose and timing

| # | Question | Type | Req |
|---|---|---|---|
| C1 | What do you need these logs for? (select all, mark the main one) | Multi-select: Threat alerts / Incident investigation / Fraud monitoring / Compliance or audit evidence / Longer retention / Troubleshooting / Other | R |
| C1a | Specific use cases you have in mind | Short text | O |
| C2 | Is there a deadline? | Dropdown: None / Audit finding / Regulatory commitment / Product launch / Remediation / Other | R |
| C2a | Only if there is a deadline: date, and reference ID (or "pending") | Short text | C |
| C2b | Do you need past logs loaded (backfill)? | Dropdown: No / Last 30 days / Last 3 months / Last 12 months or more / Not sure | R |
| C3 | How long must the logs be kept? | Dropdown: Less than 12 months / 12 months / Over 12 months / Not sure (CDL confirms with Legal) | R |
| C4 | Besides the security team (SOC), who needs to search this data? (select all) | Multi-select: No one else / My team / Product security / Audit or compliance / Other / Not sure | R |

### Section D. Log sources (one row per source)

| Column | Type | Req |
|---|---|---|
| Source name | Short text | R |
| Category | Dropdown: Application / Database / Server / Network or security device / Cloud or SaaS / Identity / Endpoint or EDR / IoT or medical device / Container or Kubernetes / Other | R |
| Product or vendor | Short text | R |
| May contain sensitive data? | Yes / No / Not sure | R |
| Technical owner (name, team, email) | Short text | R |
| Notes (other teams involved, existing central copy, rough size) | Short text | O |

### What happens next

> 1. **Review.** The CDL team scores each source for value and effort at the intake review [cadence to be confirmed] and decides: Onboard now, Phase 2 or Deferred.
> 2. **Technical details.** We send Part 2 to each technical owner and copy you.
> 3. **Data path.** Logs go to the Cyber Data Lake first, then to Splunk. EU data stays in the EU lake. Existing feeds are agreed with you.
> 4. **Sensitive data.** Protection of patient, card and personal data, and who can see it, is agreed with Privacy (and PCI Compliance for card data) during onboarding.
> 5. **Approvals.** Onboarding moves from lower environments to production through change requests, a Privacy Risk Assessment and your SLC and DPA approvals (or the matching path for SaaS, regulated or PCI systems). Lead times [to be confirmed]. Cost [to be confirmed].
>
> **After go-live, your team agrees to:** tell the CDL team before upgrades, schema or configuration changes that affect logging, and before the platform is retired; and keep the contacts in this form current.
>
> [ ] **R:** I understand the data path, that onboarding includes approval steps, and my team's responsibilities after go-live.

## Part 2: Technical owner (one per log source)

Answer T1 to T11 for each source, then the one extra question for its category. For T3, fill one line per environment. Not the right person? Fill T11 only and we will redirect.

| # | Question | Type | Req |
|---|---|---|---|
| T1 | Region where the source runs or its logs are held | Dropdown: US / EU / Both / Other | R |
| T1a | Does this log record activity from the internet (external users or public endpoints)? The platform answer from B1 is pre-filled; please correct it for this source. | Yes / No / Partly / Not sure | R |
| T2 | Product and version (for devices: model and firmware; for databases: engine) | Short text | R |
| T3a | Dev: exists? Logging on vs Target Settings? Real data? Account, tenant or region? (for example "Yes / Partly / No real data / acct 1234 us-east-1", or "None") | Short text | R |
| T3b | Test or QA: same four points | Short text | R |
| T3c | Stage or pre-prod: same four points | Short text | R |
| T3d | Prod: same four points | Short text | R |
| T3e | Other environments (for example Training, Lab), if any: same four points | Short text | O |
| T3f | Which environment can we onboard first for testing? | Dropdown: Dev / Test or QA / Stage / Prod only (no lower environment) / Not sure | R |
| T4 | How can logs be sent? (select all) | Multi-select: Native cloud export / Cloud storage with notifications / Event stream / API / Syslog / Agent or forwarder / Gateway or management platform / Database table / Files / Vendor integration / Not sure | R |
| T5 | Collected from (select all) | Multi-select: Each device or host / A manager or console / A log collector / A vendor or management cloud / A central copy held by another team / Not sure | R |
| T6 | How quickly are logs available? | Dropdown: Real time / Within an hour / Batched or delayed / Daily / Not sure | R |
| T7 | Already sent somewhere today? Where does it land (tool and region), and should it continue? How far back are logs kept at the source (for backfill)? | Short text | R |
| T8 | Daily volume | Dropdown: Under 1 GB / 1 to 10 GB / 10 to 100 GB / 100 to 500 GB / Over 500 GB / Not sure | O |
| T9 | Fields that may hold sensitive data (names, patient IDs, card numbers, query text, secrets) | Short text | O |
| T10 | Anything that could slow collection? (select all) | Multi-select: Change freeze (dates) / No new agents allowed / Licence or vendor support needed / New cost / Regulated or validated system (requalification) / Network or firewall change needed to reach the CDL / Upgrade or re-platform planned soon / Another team must approve / None | O |
| T11 | Other teams needed, or the right owner if it is not you | Short text | O |
| T12 | Notes | Short text | O |
| X1 | Application or Database: are user IDs logged, and are reads of sensitive records captured? | Short text | C |
| X2 | Server: roughly how many hosts per environment, and which operating systems? | Short text | C |
| X3 | Network or security device: how many devices and sites, any rules without logging, any privacy exclusions? | Short text | C |
| X4 | Cloud or SaaS (and anything running in cloud): which accounts, subscriptions or tenants, and which regions? | Short text | C |
| X5 | Identity: are admin sign-ins in this system or another identity provider? What is the vendor log retention? | Short text | C |
| X6 | Endpoint or EDR: how many endpoints, and does the vendor offer a log stream or API? | Short text | C |
| X7 | IoT or medical device: how many devices and sites, what share produce this log, and what approval do changes need? | Short text | C |
| X8 | Container or Kubernetes: which clusters, and which namespaces or services? | Short text | C |
