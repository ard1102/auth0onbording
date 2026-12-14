# CDL Intake Review: eHR (Epic) + eHR Reporting DB

Prepared by: Rakesh (Cyber Specialist, CDL) | Requestor: Prem K. (Clinical Applications) | For: January 2027 intake review | Prepared: 2026-12-14

Bottom line: accept with follow-ups, don't return the form. The value case is clear (HIPAA data plus an audit finding), so on value alone this is an Onboard Now candidate. The effort and routing case is not clear: we don't know the Epic log format, whether SQL auditing is on, what PHI the logs contain, or whether non-prod holds real PHI. The scope should also be narrowed to access/audit logs. Debug and error logs belong to an operational use case.

---

## 1. Completeness check

| Q | Status | Issue |
|---|---|---|
| 1 Platform name | Vague | It combines two platforms: Epic eHR, and a reporting DB with a different owner (analytics) and a different purpose. Recommend two intake items, or keeping the reporting DB out of scope until its tie to the audit finding is confirmed. |
| 4 Technical contact | Likely wrong | Prem can't configure the sources. We need one named owner per source: Epic app (unknown), SQL (Suresh R.), Windows servers (infra, unnamed). |
| 5 Security contact | Missing | "IT Security" is a team, not an owner. This blocks the PRA at prod. |
| 7 Internet-facing | OK | "No" is plausible. MyChart is a separate platform and is out of scope. |
| 8 Customer-facing | Likely wrong | Should be No for eHR itself. Patients reach it only through MyChart. |
| 9 Identity-related | Likely wrong | eHR has its own logins and role-based chart access, so this should be Yes. The access logs are authentication and authorization events. |
| 10 Regulated devices | Vague | "Unknown". Bedside devices feed eHR, so the answer depends on the definition. It doesn't change the score, because Value is already High. |
| 11 Regulated data | Partly answered | "HIPAA" was answered about the platform, not the log content. We still don't know whether the logs carry patient names or MRNs. |
| 12 Privacy classification | Likely wrong, no evidence | He chose Restricted. PHI almost certainly makes it Highly Restricted. The privacy office should confirm. |
| 13-15 Purpose, driver, outcome | OK | Compliance: show who accesses patient records. "Troubleshooting" is a secondary, operational ask. |
| 16 Deadline type | OK | Audit finding |
| 17 Target date / reference | Incomplete | End of Q1 2027 (2027-03-31). The finding ID is missing ("IA-2026-something"). Without the ID we can't verify the deadline bump. |
| 19 Already collected | Vague | The vendor monitoring tool probably counts as "Other centralized platform". Unknown which logs go there. |
| 20 TA available | Unknown | The term wasn't understood. CDL checks this itself, so it's not a blocker. |
| E: volumes | Missing | Only one guess (5-10 GB/day, app logs). The rest are unknown. |
| E: app logs | Vague | Access and error logs are mixed. "Prod and test both", and test holds real PHI. |
| E: DB logs | Blocking unknown | SQL auditing may not be enabled. If it's off, there's nothing to collect. |
| E: Reporting DB | Vague | It's unclear whether this is a log source (query or access audit) or the data itself. The location isn't stated. |
| E: App servers | Vague | "Maybe Windows event logs". Possibly a duplicate of what infra already sends to Splunk. |

Verdict: Accept with follow-ups. Returning the form would cost about two weeks against a Q1 audit deadline, and everything needed to decide value is already here. The follow-ups in section 4 must be answered before the January meeting. If they aren't, the item is presented as "Onboard Now, scope conditional".

---

## 2. Intake Analysis

Common to all rows: Platform = eHR (Epic). Region = US. Primary driver = Compliance. Deadline = Audit finding. Target date = 2027-03-31 (finding ID pending). Final decision = set at the review. Review date = January 2027 intake meeting. Owner = Rakesh (CDL). Status = Pending info.

| Intake ID | Telemetry source | Security Value | Effort | Detection opportunity? | Existing pattern or connector? | Already in Splunk? | Suggested recommendation | Rationale |
|---|---|---|---|---|---|---|---|---|
| CDL-INT-2027-001a | eHR application logs (Epic): access/audit portion only | High | High | Yes: inappropriate patient record access (snooping, VIP or self or family lookups), privileged chart access, account misuse | Unknown. The form gives no format or export method. Assume a new Ziz build until Epic confirms a standard export. | No | Onboard Now (High x High = Phase 2, moved up one level for the audit finding) | This source directly satisfies the audit finding. Effort is High because of custom/unknown format, mixed access and debug content, and likely heavy PHI masking. |
| CDL-INT-2027-001b | eHR application logs: error/debug portion | Low | High | No | Same as above | No | Deferred (exclude from scope) | Operational troubleshooting with no detection use. It may carry PHI in stack traces and payloads. |
| CDL-INT-2027-001c | eHR DB logs (SQL Server 2019, on-prem Dallas) | High | Medium | Yes: direct DB access that bypasses the app, privileged or DBA queries against patient tables, bulk export | Likely. SQL Server is a known source type, but the form doesn't confirm we have a pattern. | No | Onboard Now (High x Medium). Blocked until SQL Audit is enabled. | Covers the "who accessed records" requirement at the data layer. Value is conditional on auditing existing. |
| CDL-INT-2027-001d | Reporting DB (SQL Server, location unknown) | High (per rubric: regulated data) | Medium | Possible: bulk access to a full PHI copy | Same as 001c, if it's audit logs | Unknown | Hold: clarify scope first, then follow 001c | Unclear whether this means its audit logs or its data. Ingesting the data itself is out of scope. It may sit outside the audit finding. |
| CDL-INT-2027-001e | App servers (Windows Server event logs) | Medium (Low if a duplicate) | Low | Supports investigation: logons and privilege use on hosts | Yes, standard Windows event pattern (assumed) | Unknown, possibly via infra | Verify duplicate first. If new: Onboard Now (Medium x Low). If duplicate: reuse the existing feed, no new onboarding. | Standard source. CDL checks the Splunk inventory itself. |

### Scoring confidence

| Source | Value conf. | What I guessed | Effort conf. | What I guessed |
|---|---|---|---|---|
| 001a App access logs | High | Nothing material. HIPAA plus the audit finding are explicit. The Q9 correction (identity = Yes) only strengthens it. | Low | Format, export method, whether Epic is on-prem or vendor-hosted, PHI fields, volume (5-10 GB/day is a guess and includes debug), whether access and error logs can be separated |
| 001b App debug logs | Medium | That it carries no security events once access logs are split out | Low | Same unknowns as 001a |
| 001c SQL DB logs | Medium | That SQL Audit can be enabled and will capture SELECTs on patient tables. If it's off today, value is zero until it's configured. | Low | Collection method (audit file, Windows event log or XE), volume, whether audit records contain PHI in query text, existing CDL pattern |
| 001d Reporting DB | Low | That Prem meant access/audit logs, and that it's in audit scope | Low | Location (region), DB version, auditing state, volume |
| 001e Windows servers | Low | Whether it's a duplicate (that flips Medium to Low), which event channels, host count | Medium | That a standard Windows pattern applies (rubric: native format, low volume, single region) |

---

## 3. Routing decisions

| Decision | Call | Confidence / condition |
|---|---|---|
| Lake | US | DB is in Dallas, Q6 = US. Confirm that no EU hospital sites use this eHR instance, and where the reporting DB and app servers are hosted. If Epic is vendor-hosted, confirm the vendor's data center region. |
| Onboarding path | New device (net-new) for 001a and 001c. 001e: new device, or reuse the existing feed if it's a duplicate. | No legacy or decommission path applies. SQL Server 2019 and current Windows Server aren't legacy. Agent need on Windows depends on whether a forwarder is already present. |
| Connector: Epic access logs | New Ziz build (provisional) | Reuse only if Epic offers a standard syslog/SIEM or API export that matches an existing CDL pattern. Ask Epic before engaging Ziz. Ziz lead time must start immediately to have any chance at Q1. |
| Connector: SQL audit | Reuse existing pattern if CDL has one. Otherwise Medium effort with new config, not a Ziz build. | Check the CDL connector catalog |
| Connector: Windows | Reuse existing pattern | Standard |
| Scope | Access/audit logs only. Error and debug logs excluded. | Prem listed "everything" |

### Blockers on the dev -> QA -> stage -> prod path

| Gate | Blocker | Owner |
|---|---|---|
| Dev / QA | Prem's test environment holds real PHI. Ingesting it would put real PHI in CDL non-prod. We need a policy decision (section 6) or synthetic/de-identified test data. | Privacy office + CDL |
| Dev / QA | PHI masking approach undefined. Bronze is immutable, so unmasked PHI landing in bronze stays there. Decide masking before the first byte lands. | CDL + Ziz + privacy |
| Dev | Epic log format and export method unknown, so connector work can't start | Prem -> Epic technical team |
| Stage | SQL Audit not enabled. This is a config change needing an approved CR. The app team has to raise it, and Prem was not aware. | Suresh / Prem |
| Stage | Each source needs a named technical owner to make the config changes (Q4 lists only Prem) | Prem |
| Prod | PRA needs a named security owner (Q5 missing) | Prem / IT Security |
| Prod | DPA, SLC docs and approvals are on the app team, and Prem doesn't know yet | Prem |
| Prod | Privacy classification unconfirmed (likely Highly Restricted). Drives Splunk RBAC and masking. | Privacy office |
| Overall | End of Q1 2027 is at risk. Intake decision in January, a possible Ziz build, CR, PRA and DPA all have fixed lead times. Proposal: deliver SQL audit (001c) and Windows (001e) first as the fastest evidence for audit, Epic access logs (001a) in parallel. Prem should ask Internal Audit now about an interim milestone or extension. | CDL + Prem |

---

## 4. Follow-up questions to Prem (send before the review)

1. Please send the audit finding ID and the exact wording of what it requires. In particular: which access must be monitored, and does it say how long logs must be kept?
2. Who is the named security owner for eHR? If you're not sure, IT Security or the CISO office can tell you who is assigned to the application.
3. For the Epic logs: can Epic give us the "who opened which patient record" log separately from the error logs? How is it exported (file, syslog, API)? Is Epic hosted in our Dallas data center or by Epic? Your Epic technical team or Epic support can answer this.
4. For Suresh: is SQL Server Audit turned on for the eHR database today? If not, can it be turned on, and roughly how big would the audit log be per day?
5. Do these logs contain patient names, MRNs or other patient details? Please send a list of the fields, not real log lines.
6. Reporting DB: do you need a record of who queries it, and is that covered by the audit finding? If not, we suggest leaving it out of this request.
7. Who on the infra team owns the Windows app servers? We'll check Splunk ourselves to see whether their logs are already there.

Things to tell Prem (no answer needed): why it now goes CDL then Splunk; that Splunk search access for his team is a separate decision (section 6); what his team must do (CRs, SQL audit config, DPA and SLC docs); the timeline risk to Q1; that test environments are not wanted until the PHI question is resolved; and that we'll measure volume ourselves in dev, so he doesn't need to.

---

## 5. Gap verdict: decisions the form could not support

| Decision I could not make | Form change that would have enabled it | Rating |
|---|---|---|
| Whether non-prod ingestion puts real PHI in CDL dev and QA | New: "Which environments exist (dev/test/stage/prod), and does any non-prod environment contain real patient or personal data?" (already on the proposed list) | Critical (privacy) |
| Value split between access and debug logs, and what's in scope | New per-source column: "Log category: audit/access, security, application error/debug, other" (already proposed) | Critical |
| PHI masking need and effort per source | Change Q11 from platform-level to a per-source column: "Does this log contain personal or patient data? List the fields (e.g. name, MRN, DOB)" (already proposed) | Critical (privacy) |
| Whether the source produces anything at all today | New per-source column: "Is this logging or auditing enabled today? (Yes / No / Unknown)" (NOT on the proposed list) | Critical |
| Connector path (reuse vs Ziz build) | New: "Hosting (on-prem DC, our cloud, vendor-hosted SaaS) and DB engine" (already proposed), plus a per-source column "How can logs be exported: file, syslog, API, DB table, vendor integration, unknown". This replaces Q20, which Prem didn't understand. | Critical |
| Retention design and whether CDL retention satisfies the audit | New: "Required retention period and who set it (audit, legal, regulator, unknown)" (already proposed) | Critical |
| Whether the deadline bump is valid | Change Q17: make the reference ID mandatory when Q16 = Audit finding or Regulatory commitment, and add "What does the finding require?" | Critical (changes priority) |
| Identity value of app access logs | Change Q9 guidance: "Yes if the platform has its own logins, roles or access control, even if it is not an identity product" | Critical (changes Value score for apps that rely on it) |
| Privacy classification and Splunk RBAC | Change Q12: link the policy, add "Patient data (PHI) or payment data = Highly Restricted", and replace "attach evidence" with "Who confirmed it?" | Critical (privacy) |
| Who needs to read the data in Splunk | New: "Who needs to search this data after onboarding (SOC only, your team, audit, other)?" | Critical (PHI exposure in Splunk) |
| Who makes the config changes | Change Q4 to a per-source "Technical owner" column | Nice to have (blocks stage, not the decision) |
| Who signs the PRA | Change Q5 guidance: "The security owner assigned to the application in the CMDB. If unknown, write Unknown and CDL will look it up." | Nice to have for intake, blocker for prod |
| Whether a source is a duplicate | Change Q19: "Count vendor monitoring tools as Other" and add "Other team already sending it? (e.g. infra)". CDL should also check its own inventory. | Nice to have |
| Customer-facing value | Change Q8 guidance: "Used directly by external users. Holding their data does not count." Merge with Q7 as "Who can reach it: internal only / internet / external customers or patients". | Nice to have (didn't change this score) |
| Regulated device question | Change Q10 guidance: "Receiving data from a device does not count. Yes only if the platform is part of a regulated product." | Nice to have |
| Volume | Replace GB/day with ranges (<1, 1-10, 10-100, >100, Unknown) and state that CDL measures in dev | Nice to have |
| Architecture docs | New: "ADD/SDD available? (Yes, link / No)" (already proposed) | Nice to have |
| One platform per item | Q1 guidance: "One application per form. Submit related databases separately if they have different owners." | Nice to have |

---

## 6. Process gaps exposed (not form issues)

| # | Gap | Why it matters here | Suggested owner / fix |
|---|---|---|---|
| 1 | No owner for retention decisions | The audit may mandate a period. Prem doesn't know if it's his call. Bronze is immutable, so retention also defines how long raw PHI lives. | CDL lead + Internal Audit + records/legal define a retention matrix. The app team states the requirement, CDL implements it. |
| 2 | No policy on PHI in CDL non-prod | The app's test env holds real PHI. Dev and QA ingestion would copy it into CDL non-prod. | Privacy office decision: synthetic data, de-identified data, or prod-equivalent controls in non-prod. The app test env holding real PHI is itself a finding for the privacy office (flag it, don't fix it). |
| 3 | Masking ownership and placement undefined | Immutable bronze means masking in silver leaves raw PHI in bronze. Unclear who masks: app team, Ziz or CDL. | Decide pre-bronze masking (Ziz/Cribl) for direct identifiers, and document it in the onboarding standard. |
| 4 | Splunk access for app teams undefined | Prem expects his team to search the logs. That's PHI in Splunk visible to a non-SOC team, and their troubleshooting use is operational. | CDL + SOC: index/RBAC model for Highly Restricted data. Decide whether operational use cases are served from CDL at all. |
| 5 | No "what happens next" or SLA after submission | Prem learned about CRs, PRA, DPA and SLC late. He has no idea when he'll hear back. | Add the proposed "What happens next" section with acknowledgement. Publish the intake cadence, decision SLA and typical gate lead times. |
| 6 | No fast lane for audit and regulatory deadlines | A monthly intake starting in January plus fixed gate lead times can't meet Q1 for a Ziz build | Define an expedited path, or require early engagement of Ziz and the PRA for deadline items. Agree on interim evidence with audit. |
| 7 | No owner for "does the onboarded data satisfy the finding" | Onboarding logs isn't the same as closing the finding. Someone has to build and run the access monitoring report or detection. | Clarify the split: SOC (detections), app team or compliance (access review reports), privacy office (snooping investigations). |
| 8 | Duplicate check pushed to the requestor | Prem can't know what infra already sends | CDL checks its CDL and Splunk inventory during triage. Drop the question from the requestor's burden. |
| 9 | Requestor is not the technical owner | Config changes and CRs sit with the DBA and infra teams, who never saw the form | Intake should name and notify per-source owners before approval |
| 10 | Chargeback model undefined | Prem asked about cost and we have no answer | CDL lead to state the policy (even if it's "no chargeback") |
| 11 | Existing PHI flow to the vendor monitoring tool | App logs, possibly with PHI, already go to a third-party tool. That's outside CDL scope. | Mention it to the security owner and privacy office once they're identified. Not ours to fix. |
