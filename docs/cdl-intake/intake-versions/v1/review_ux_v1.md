# CDL Intake Form: Service Design and Governance Review

Scope: `intake_form.md` (sections A to E, internal rubric, Intake Analysis columns) against the team goals: lightweight, friendly to non-experts, enough to score Value and Effort, pick the US or EU lake, flag PHI/PII early, and set expectations for the dev, QA, stage, prod path.

**Bottom line:** the form asks too much at the platform level and too little at the source level. Security Value can mostly be scored. Effort mostly cannot: nothing asks how logs can be collected, what format they are in, or where they are hosted. PHI is asked only once for the whole platform, so the CDL team cannot see which sources need masking. Nothing tells the requestor what happens after they submit. Prem's request ("into Splunk") shows the cost of that gap.

---

## 1. Traceability check

Key: **Yes** = the form answers it directly. **Partial** = only a proxy, or platform level when source level is needed. **No** = not answerable from the form.

### 1a. Rubric criteria

| Rubric criterion | Answered by | Status | Gap |
|---|---|---|---|
| SV High: identity or authentication events | Q9 | Partial | Platform level only. A non-identity platform (eHR) can still produce sign-in logs. Needs a per-source event type. |
| SV High: cloud control plane | none | **No** | No hosting question. Nobody can tell whether a source is AWS CloudTrail, Azure Activity, and so on. |
| SV High: internet-facing or customer-facing | Q7, Q8 | Yes | |
| SV High: regulated data or regulated products | Q10, Q11, Q12 | Yes | Q11 and Q12 overlap (see section 2). |
| SV High: directly enables priority detections | Q15 (proxy) | Partial | "Threat detection" as the intended use is not the same as detection value. There is no per-source event type and no published list of priority detections. |
| SV High: tied to audit finding or regulatory commitment | Q16, Q17 | Yes | |
| SV Med: supports investigations and IR | Q15 | Partial | Same issue: intended use, not content. |
| SV Med: enables detections when correlated | none | Partial | CDL judgment. Needs per-source event type. |
| SV Med: internal business-critical application | none | **No** | No question about criticality and no CMDB ID to look it up. |
| SV Low: operational or debug data, no detection use | Q14 (Operational) | Partial | Driver is platform level. eHR "application logs" may be all debug. Needs per-source event type. |
| SV Low: storage only | Q15 | Yes | |
| SV Low: duplicates telemetry already collected | Q19, E col 3 | Partial | "Already in Splunk" is not duplication in the CDL model, because Splunk is downstream of the CDL. The rubric needs to define "duplicate" as "already in the CDL". |
| Effort Low: existing connector or onboarding pattern | Q20, E Technology/vendor | Partial | A Splunk TA does not mean a CDL/Ziz connector exists. Collection method is missing. |
| Effort Low: standard or native format | none | **No** | No format or collection method question. |
| Effort Low: no custom parsing | none | **No** | Same root cause. |
| Effort Low/Med/High: volume | E volume | Partial | Most app owners cannot give exact GB/day. Use bands. No threshold is defined for "low", "moderate" or "high". |
| Effort Low: single region / High: both US and EU | Q6 | Partial | Platform level only. When the answer is "US and EU", the form cannot say which source goes to which lake. |
| Effort Med: known source type, new config | E Technology/vendor | Yes | |
| Effort Med: mask a few fields / High: heavy PHI or PII masking | Q11, Q12 | Partial | Platform level only. Masking effort is per source. |
| Effort High: custom connector (Ziz build) | none | Partial | Can only be inferred from Technology/vendor. Needs collection method. |
| Effort High: custom or unstructured format | none | **No** | |
| Effort High: legacy device needing an agent | none | **No** | No hosting question and no question on whether an agent can be installed. |
| Matrix: deadline moves up one level | Q16, Q17 | Yes | |

### 1b. Intake Analysis columns

| Column | Answered by | Status |
|---|---|---|
| Intake ID | CDL assigned | n/a |
| Platform | Q1 | Yes |
| Telemetry source | E col 1 | Yes |
| Region | Q6 | Partial: platform level only, needs a per-source value when "US and EU" |
| Primary driver | Q14 | Yes |
| Security Value | derived | Partial (see 1a gaps) |
| Effort | derived | **Mostly no** (format, collection method, hosting and per-source PHI are missing) |
| Detection opportunity? | Q15 proxy | Partial: needs per-source event type |
| Existing pattern or connector? | Q20, E Technology/vendor | Partial: needs collection method |
| Already in Splunk? | Q19, E col 3 | Yes (asked twice) |
| Deadline/commitment | Q16 | Yes |
| Target date | Q17 | Yes |
| Suggested recommendation, Final decision, Rationale, Status, Review date | CDL internal | n/a |
| Owner | unclear | Ambiguous: CDL owner or app owner? Define it. If app owner, map it to the Q4 technical contact. |

**Cannot be answered from the current form:** cloud control plane, internal business criticality, standard vs custom format, custom parsing, legacy agent need, per-source region, per-source PHI/PII masking load. Because of these, **the Effort score is mostly a guess today**.

**Missing analysis columns** (needed to meet the team goals): PHI/PII flag per source, Real data in non-prod (risk flag), Environments available (path readiness).

---

## 2. Cut or merge list

| Q | Action | Why |
|---|---|---|
| Q3, Q4, Q5 | Merge into one "Contacts" block. Business and technical required, security optional. | App owners often do not know their security owner. Making it required blocks submission for no decision value. |
| Q9 Identity-related | Cut. Replaced by per-source "event type". | Identity value belongs to the log content, not the platform label. |
| Q11 + Q12 | Merge into one multi-select "What sensitive data does the platform handle?" Keep the I1-05 classification as optional, with **no evidence attachment at intake**. | They overlap. Attaching evidence is onboarding work and the biggest source of friction in section B. |
| Q13 Business purpose | Cut as a separate question. Fold it into an optional "Anything else we should know" or the table Notes. | Overlaps Q14 and Q15. Three "why" questions in a row annoy requestors and give the scorer little extra. |
| Q14 + Q15 | Keep both, reworded. Make Q15 a single main use plus optional "other uses" (multi-select). | "Pick one and list others in the cell comment" is a spreadsheet workaround. It breaks in any real form tool. |
| Q16 + Q17 | Merge into one deadline question. Date and reference are required only if a deadline is selected. | Cuts one step for the most common answer ("None"). |
| Q19 | Cut. Keep the per-source column in E. | Exact duplicate of E col 3, and the per-source value is the one used. |
| Q20 Splunk App/TA | Cut. Move to onboarding (CDL or Ziz determines it). | Too technical for app owners, and the wrong question: a Splunk TA does not show that a CDL connector exists. Replace with "How can logs be collected?" per source. |
| E header | Fix the duplicated "E." heading. | Cosmetic, but it signals an unfinished form. |
| E volume (GB/day) | Keep, as bands with "Unknown". | Non-experts invent numbers when given a free field. |

---

## 3. Missing critical questions

Test for each: does it change the intake decision (Value, Effort, lake, priority) or expose risk early?

### 3a. The 7 proposed additions

| # | Proposed addition | Verdict | Reason |
|---|---|---|---|
| 1 | Environments available + real PHI in non-prod | **Keep, split into two** | (a) "Which environments exist?" sets path expectations and shows whether dev/QA onboarding is possible at all. (b) "Do test environments contain real patient or customer data?" is a key early-risk flag. If yes, non-prod data needs prod-grade handling and changes masking effort. For eHR it is very likely yes. |
| 2 | Hosting + DB engine | **Change: keep hosting, drop DB engine as a question** | Hosting drives cloud control plane value and Effort (agent vs native export). The DB engine belongs in the per-source "Product/technology" column, which already exists (for example "Oracle 19c audit trail"). |
| 3 | Log category (audit/access vs debug) | **Keep, per source. Highest-impact addition.** | Drives Security Value (identity, audit, debug = Low), the "Detection opportunity?" column and the SOC handoff. Use plain options (section 4). |
| 4 | PHI/PII in log content per source | **Keep, per source, Yes/No/Unknown** | Drives masking Effort and early HIPAA/GDPR risk. Treat "Unknown" as Yes for scoring. |
| 5 | Retention requirement | **Change: optional, and shown only if the main use is compliance reporting or extended retention** | CDL retention is not defined yet for any layer. Asking everyone creates expectations the team cannot yet meet. It changes the decision only for the business telemetry and compliance cases. |
| 6 | ADD/SDD available | **Change: optional Yes/No/In progress, no attachment at intake** | Weak effect on the decision (missing docs means more discovery effort). The documents themselves are collected during onboarding. |
| 7 | "What happens next" + acknowledgement | **Keep, required** | Fixes the expectation gap Prem shows: data goes to the CDL first, then Splunk, and the path has fixed approval gates. Use a short block with one checkbox. |

### 3b. Additional questions (each justified)

| Addition | Changes the decision? |
|---|---|
| **How can logs be collected? (per source)** | Yes. It is the main input to Effort (native export or API = Low, files on a server or DB table = Medium/High, unknown or proprietary = Ziz build). Without it Effort cannot be scored. |
| **Location per source (only when the platform is "US and EU")** | Yes. Decides the lake per source. EU device data must stay in the EU lake. |
| **Region wording: data about people in the EU** | Yes. Add the option "Hosted in US but handles EU people's data". A US-hosted platform with EU data subjects is a GDPR issue the hosting answer alone hides. |
| **Business criticality (or CMDB/ServiceNow app ID)** | Yes. The rubric's Medium criterion depends on it. An optional CMDB ID also lets the CDL look up hosting, owners and criticality without asking. |

Considered and **not added** (onboarding, not intake): source-side pseudonymization setting (state it in "What happens next" as a requirement instead), CR/DPA approver names, field-level schemas, SOC use cases and alert recipients, exact GB/day, Splunk index/sourcetype.

---

## 4. Wording fixes

| Q | Current | Problem | Rewrite | Options |
|---|---|---|---|---|
| Q6 | Region: where devices and data are hosted | "Devices" confuses app owners. It ignores where data subjects are. | Where are the servers or cloud accounts for this platform, and whose data does it handle? | US only / EU only / Both US and EU / Hosted in US, but handles EU people's data / Other region / Not sure |
| Q7 | Is the platform internet-facing? | Jargon | Can people reach this platform from the public internet (without VPN or office network)? | Yes / No / Not sure |
| Q8 | Is the platform customer-facing? | OK, merge with Q7 | Who uses this platform? (select all) | Employees / Contractors or vendors / Customers or patients / Other systems only |
| Q10 | Regulated products or devices? | "Regulatory oversight" is vague | Does this platform support a medical device or product regulated by FDA, EU MDR or similar? | Yes / No / Not sure |
| Q11 | Telemetry contains regulated data? Name them | "Telemetry" and "regulated" are expert terms | What sensitive data does this platform store or process? (select all) | Patient health information (PHI) / Personal information such as names, emails, IDs (PII) / Payment card data / None / Not sure |
| Q12 | Privacy sensitivity classification (I1-05), attach evidence | Policy code means nothing to most requestors. Evidence is heavy. | If you know it, what is the data classification under policy I1-05? (optional, evidence later) | Highly Restricted / Restricted / Internal Use Only / Public / Not sure |
| Q14 | Primary driver | "Driver" is jargon | What is the main reason you need these logs? | Security monitoring / Fraud / Compliance or audit / Operations / Business reporting |
| Q15 | Expected outcomes | "Telemetry storage only" is unclear | What will the logs mainly be used for? | Alerts on threats / Investigating incidents / Fraud monitoring / Compliance or audit reports / Keeping logs longer than today / Just storing them / Other |
| Q16+17 | Deadline type, Target date and reference | Two steps | Is there a deadline? If yes, give the date and the audit finding, ticket or commitment ID. | None / Audit finding / Regulatory commitment / Product launch / Fixing an issue (remediation) / Other, then date + reference text |
| E vol | Est. daily volume (GB/day) | Most cannot estimate it | Roughly how much log data per day? | Under 1 GB / 1 to 10 GB / 10 to 100 GB / Over 100 GB / Not sure |
| E new | Log category | Expert term | What kind of events does this log record? | Sign-ins and access / User or admin actions (audit trail) / Patient or customer record access / Security alerts / Errors and debugging / Performance and health / Not sure |
| E new | Collection method | Expert term | How can these logs be sent or accessed? | Built-in cloud log export / API / Syslog / Files on a server / Database table / Already sent by an agent (for example Splunk forwarder) / Not sure |

---

## 5. Proposed revised form

20 platform questions (contacts count as one block) plus a 9-column source table. R = required, O = optional, C = conditional.

### Section A. About the platform

| # | Question | Type | Req |
|---|---|---|---|
| A1 | Platform name | Short text | R |
| A2 | What does it do and who uses it? (1 to 2 sentences) | Short text | R |
| A3 | Is this a new request or an addition to a platform already in the CDL? | Dropdown: New platform / Add sources to an existing platform (give intake ID) | R |
| A4 | CMDB / ServiceNow application ID, if known | Short text | O |
| A5 | Contacts: Business owner (R), Technical contact (R), Security contact (O) | Name, team, email per role | R |
| A6 | Where is the platform hosted? | Dropdown: Company data center / AWS / Azure / Google Cloud / Vendor-hosted SaaS / Mix / Not sure | R |
| A7 | Where are the servers or cloud accounts, and whose data does it handle? | Dropdown: US only / EU only / Both US and EU / Hosted in US, but handles EU people's data / Other region / Not sure | R |

### Section B. Risk and sensitivity

| # | Question | Type | Req |
|---|---|---|---|
| B1 | Who uses this platform? (select all) | Multi-select: Employees / Contractors or vendors / Customers or patients / Other systems only | R |
| B2 | Can people reach it from the public internet (without VPN or office network)? | Yes / No / Not sure | R |
| B3 | Does it support a medical device or product regulated by FDA, EU MDR or similar? | Yes / No / Not sure | R |
| B4 | What sensitive data does it store or process? (select all) | Multi-select: PHI / PII / Payment card / None / Not sure | R |
| B5 | Data classification under policy I1-05, if known (evidence collected later) | Dropdown: Highly Restricted / Restricted / Internal Use Only / Public / Not sure | O |
| B6 | Do test or development environments contain real patient or customer data? | Yes / No / No test environments / Not sure | R |
| B7 | How critical is this platform to the business? | Dropdown: Critical (outage stops the business or patient care) / Important / Standard / Not sure | R |

### Section C. Why and when

| # | Question | Type | Req |
|---|---|---|---|
| C1 | What is the main reason you need these logs? | Dropdown: Security monitoring / Fraud / Compliance or audit / Operations / Business reporting | R |
| C2 | What will the logs mainly be used for? (plus "other uses", optional multi-select) | Dropdown: Alerts on threats / Investigating incidents / Fraud monitoring / Compliance or audit reports / Keeping logs longer than today / Just storing them / Other | R |
| C3 | Is there a deadline? | Dropdown: None / Audit finding / Regulatory commitment / Product launch / Fixing an issue / Other | R |
| C4 | Deadline date and reference (finding, ticket or commitment ID) | Date + short text | C (R if C3 is not None) |

### Section D. Readiness

| # | Question | Type | Req |
|---|---|---|---|
| D1 | Which environments does the platform have? | Multi-select: Dev / QA / Stage / Prod | R |
| D2 | Do architecture or design documents (ADD/SDD) exist? | Yes / In progress / No / Not sure | O |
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
| Where is it collected today? | Splunk / Other central platform / Not collected / Not sure | R |
| Roughly how much per day? | Under 1 GB / 1 to 10 GB / 10 to 100 GB / Over 100 GB / Not sure | O |
| Notes | Short text | O |

### What happens next

> 1. **Intake review.** The CDL team reviews requests at the regular intake review meeting (starting January). We score each log source for security value and effort. The decision is one of: Onboard now, Phase 2, or Deferred. We will contact you if we have questions.
> 2. **Where your data goes.** Logs are sent to the Cyber Data Lake first, then forwarded to Splunk for security monitoring. They are not sent to Splunk directly. EU data stays in the EU lake.
> 3. **Onboarding path, if approved.** Dev, then QA, then Stage, then Production.
>    - Stage needs an approved Change Request (CR). Your team makes the configuration change, and the CDL team validates it.
>    - Production needs a Privacy Risk Assessment (PRA) completed by the CDL team, plus SLC documents, a Data Processing Agreement (DPA) and other approvals from your team.
>    - These approval steps have fixed lead times of [insert] and cannot be sped up.
> 4. **What we will ask from your team during onboarding:** design documents (ADD/SDD), sample logs, field details, and confirmation that masking or hashing at the source is turned off (the CDL masks sensitive data centrally).
>
> [ ] **R:** I understand that approved logs go to the CDL before Splunk, that onboarding moves through Dev, QA, Stage and Production with the approvals above, and that my team owns the CR, SLC and DPA steps.

### Worked check: Prem's eHR request on the revised form

B4 = PHI, B3 likely Yes, and the source table splits "eHR DB" and "Application log" into rows with event type and collection method. Expected scoring: application audit/access log = High value. DB audit via "Database table" + PHI = High effort (likely Ziz build plus heavy masking), so Phase 2 unless C3 gives a deadline. Debug-only application logs = Low value, Deferred. B6 (real PHI in non-prod) flags early whether dev/QA onboarding needs prod-grade handling. The acknowledgement resets the "straight into Splunk" expectation before review, not after.

---

## 6. Top 5 recommendations (priority order)

1. **Add four per-source columns: event type, collection method, PHI/PII, location.** These close most of the traceability gaps. Without them, Effort scoring and the lake choice are guesses.
2. **Add the "What happens next" block with a required acknowledgement.** It sets expectations on the CDL-then-Splunk route and the fixed approval gates. This is the cheapest way to prevent Prem-style misunderstandings and escalations.
3. **Cut or merge Q9, Q13, Q19, Q20, Q16+Q17 and the Q12 evidence attachment, and rewrite the rest in plain language with "Not sure" options.** The form gets lighter even after the additions (20 platform questions, no attachments at intake).
4. **Add hosting, real data in non-prod, and business criticality (or a CMDB ID).** Each feeds a rubric criterion or an early-risk flag that is unanswerable today.
5. **Tighten the internal rubric so the form's answers map to it consistently:**
   - define "duplicate" as already in the CDL, not already in Splunk
   - publish the list of "priority detections"
   - set volume thresholds that match the bands
   - treat "Not sure" on sensitive data as Yes
   - add analysis columns for PHI/PII flag, real data in non-prod, and environments available
   - define which "Owner" the Owner column means
