# Intake Form Comparison, update: Splunk vs CDL v1 vs v2 vs v3

Prepared by: Rakesh (Cyber Specialist, CDL) | Requestor: Prem K. (eHR) | Technical owners: Nadia O. (Epic), Suresh R. (DBA), Marcus T. (Windows) | Prepared: 2026-12-14

Bottom line: v3 is the first form that lets CDL score Effort and pick a connector path at intake. Prem's time fell to 15 minutes and his confidence rose to about 80%. Part 2 surfaced 12 new risks that no earlier form found, including a change freeze that puts the 31 Mar 2027 audit date at risk. The cost is real: Part 2 took the technical owners 85 minutes across 5 sources (10 to 25 per source, against the claimed 5). Part 2 should keep only the questions that change the score and move build detail to onboarding. v3 is ready for January after small wording fixes, provided the CDL lead first fills the "to be confirmed" placeholders.

---

## 1. Scorecard

Splunk, v1 and v2 values are carried over from comparison.md.

| Measure | Splunk (old) | CDL v1 | CDL v2 | CDL v3 (Part 1 + Part 2) |
|---|---|---|---|---|
| Requestor time | 25 min | 35 min | 20 min | 15 min |
| Requestor confidence | ~50% | ~65% | ~70% (A to D ~85%, E ~40%) | ~80% (A to D ~85%, E ~65%) |
| Number of questions | 18, one form per source | 20 + 5-column source table | 22 numbered + 10-column source table + 1 ack | Part 1: 24 numbered (5 conditional) + 6-column source table + 1 ack. Part 2: 11 per source (55 answers for 5 sources) |
| Security Value scoring confidence | Medium | Medium | High | High: per-source event kind plus field-level PHI (T9) and existing consumers (T7: FairWarning, System Pulse, Splunk) |
| Effort scoring confidence | Low | Low | Low-Medium | Medium-High: transport, format, volume, on/off state and blockers known for all 5 sources. Open items: Epic feed licensing, SQL 2017 Standard audit support, collector placement |
| Lake routing (US/EU) decidable | Low | Medium | High | High: A6/A7 US only, Dallas confirmed by all three owners |
| PHI risk spotted at intake | Medium | Medium | High | High, field level: PAT_ID, MRN, CSN, SQL statement text, Interconnect HL7/FHIR payloads with clinical notes |
| Non-prod real PHI spotted | No | Low | Yes | Yes, and resolved: TST has real PHI (treat as Prod), Training is fictional patients only (Prem was unsure) |
| Connector path decidable | Low | Low | Low-Medium | Medium-High: access log via Clarity table (batch); SQL audit via Windows log and existing UF; Windows already in Splunk; Epic real-time feed means an Epic project and likely Ziz build |
| Deadline validity checkable | Low | Low | Medium | Medium: ID "pending by 15 Jan", requirement sentence given, finding owner unknown. New: feasibility is now checkable, and it is low (freeze) |
| Expectations set | None | None | Partial | Mostly: CDL first, Privacy decides masking, no Stage is fine, PRA is CDL's job, CR/SLC/DPA explained. Missing: timelines, chargeback, Splunk access outcome, app-team effort |
| Onboarding-only detail asked too early (count) | 7 | 3 | 2 | Part 1: 0. Part 2: 1 (T10 mask at source), plus T9 is borderline in depth |
| Follow-up questions needed before review (count) | 11 | 7 | 5 | 4, all ownership or admin, no technical facts (see section 2 footnote) |
| **Technical owner time** | Not asked | Not asked (Prem pinged Suresh informally) | Not asked (Prem pinged Suresh informally) | 85 min total across 3 people: 20 / 25 / 10 / 15 / 15 per source. Total people time 100 min vs 20 min for v2 |
| **Effort confidence, per source, with Part 2** | n/a | n/a | n/a | Access audit: Medium-High (was Low). Error logs: High (was Medium). DB audit: Medium-High (was Medium). Reporting DB: Medium (was Low). Windows: High (was Medium) |
| **Connector confidence, per source, with Part 2** | n/a | n/a | n/a | Access audit: Medium-High (Clarity pull known; Epic feed unknown). Error logs: High that it is a poor fit (files, mixed formats, no new agents). DB audit: High (Windows log target, existing UF). Reporting DB: Low (owner, edition). Windows: High (existing UF, Splunk team) |
| **New risks surfaced at intake (count)** | 1 (HIPAA, platform level) | 1 (HIPAA, platform level) | 3 (non-prod PHI, name/MRN in access log, possible Windows duplicate) | 12 new, listed below |

### New risks surfaced by v3 (12)

| # | Risk | Source of the finding | Impact |
|---|---|---|---|
| 1 | Epic upgrade change freeze 15 Jan to 15 Mar 2027 covers Epic config, SQL and Windows servers | T11, all owners | About 2 weeks left before the 31 Mar audit date. Interim evidence needed now |
| 2 | Duplicate Splunk feed: Windows Security and System logs already in Splunk (wineventlog, Prod and TST) | T7, Marcus | CDL collection would double-ingest. Route change goes through the Splunk team |
| 3 | Access log is collected from the Clarity table path (nightly batch, about 24 h lag), not from Epic directly | T2/T4, Nadia | Fine for compliance evidence, weak for near real-time detection |
| 4 | Core Epic patient DB is InterSystems IRIS (Chronicles), not SQL Server, owned by ODBA, not on the form | T2, Suresh and Nadia | "eHR database audit" covers Clarity only. Core DB access is not covered and has no contact |
| 5 | Real-time Epic SIEM feed not licensed or built; needs Epic TS, licence review, months | T4/T11, Nadia | Likely Ziz build plus Epic project: Phase 2 at best |
| 6 | Existing consumer: Privacy office's FairWarning already reads the access data from Clarity | T7, Nadia | Privacy must be in the loop; also a ready source of interim audit evidence |
| 7 | Access audit depends on three teams (Epic analysts, ODBA, DBA) with no single lead | T1 feedback, Nadia | Ownership gap on the source the audit cares about |
| 8 | SQL audit is server-level only; SELECT auditing on Clarity would hit the nightly ETL and push volume to 10 to 100 GB | T3/T8, Suresh | DB audit gives privileged-access evidence, not "who read which record" |
| 9 | SQL audit files roll over after about 10 to 14 days | T7, Suresh | Backfill is very limited |
| 10 | Reporting DB: SQL 2017 Standard (database-level audit unconfirmed), auditing off, shared Power BI service accounts, owned by analytics | T2/T3/T11, Suresh | Attribution poor; separate owner; should be its own intake |
| 11 | No masking at source anywhere (T10 = No on all sources); Interconnect logs hold full HL7/FHIR payloads with clinical notes | T9/T10, all | Masking must happen in the pipeline before bronze (bronze is immutable) and needs Privacy approval |
| 12 | No new agents allowed on Epic servers (only UF and CrowdStrike); error-log file paths move at the Feb 2027 upgrade | T11, Marcus and Nadia | Error logs need custom collection that breaks at upgrade |

Volume is also higher than assumed: access log 25 to 40 GB/day Prod, Windows Security log about 30 GB/day Prod.

---

## 2. Intake Analysis (v3, Part 1 plus Part 2)

Common to all rows: Platform = eHR (Epic), Region = US (Dallas DC), Primary driver = Compliance, Deadline = Audit finding, Target date = 2027-03-31 (ID pending by 15 Jan), Status = Pending info, Owner = Rakesh, Review = January 2027 meeting.

| Source | Security Value | Effort | Suggested recommendation | Confidence | Blockers |
|---|---|---|---|---|---|
| eHR user access audit log (Epic, via Clarity ACCESS_LOG) | High: patient record access, directly satisfies the finding, enables snooping detections | Medium-High: known SQL Server table pull, but 25 to 40 GB/day and heavy PHI (PAT_ID, MRN, CSN). Epic real-time feed: High (Epic project, licence, likely Ziz) | Onboard Now via Clarity nightly batch. Epic real-time feed as a separate Phase 2 item. Conditional on verified finding ID | Value High, Effort Medium-High | Freeze 15 Jan to 15 Mar; Privacy masking decision before bronze (coordinate with FairWarning); DBA view and read service account on Clarity; no single source lead; right-to-share sign-off (CMIO or clinical ops) |
| eHR application error logs (Interconnect, EPS, IIS, Hyperspace) | Low: operational and debug; access content is better covered by the access log | High: files, mixed vendor formats, paths move at upgrade, no new agents, no masking at source, debug spikes to 10 to 100 GB | Deferred, exclude from scope. Nadia agrees; PHI risk outweighs value | Value High, Effort High | None for intake. If ever revisited: pipeline masking, collection without new agents |
| eHR database audit (SQL Server 2019 Enterprise, Clarity and integration DBs, server-level) | High: privileged and admin access to the DB holding the audit evidence; regulated data | Medium: under 1 GB, switch audit target to Windows log and reuse existing UF; statement text needs masking; CR/CAB plus GPO change | Onboard Now (High x Medium), server-level spec only, no SELECT auditing | Value Medium-High (does not cover core IRIS DB), Effort Medium-High | Freeze; CR/CAB; Marcus's GPO; Splunk team UF output change; 10 to 14 day local retention (no backfill) |
| eHR reporting DB (EHR_Analytics, SQL 2017 Standard) | High per rubric (full PHI copy), Medium in practice: not in the finding, shared service accounts weaken attribution | High: auditing off, edition limits unconfirmed, query auditing high volume, PHI in statement text | Split into its own intake item with the analytics team as owner; scores Phase 2 (High x High) | Value Medium, Effort Medium | Owner (analytics team has not answered T3/T11); edition support; service account attribution |
| eHR app servers (Windows, 46 VMs) | Low as a net-new feed: already in Splunk for Prod and TST (duplicate). Medium if Dev/Training or the Application log are later needed | Low: existing UF; change is Splunk team routing only | No new onboarding. Reuse the existing Splunk wineventlog feed. If CDL-first applies to existing feeds, handle as a Splunk team re-route, Phase 2, de-duplicated | Value High, Effort High | Policy decision on existing Splunk feeds; Splunk team owns UF outputs; freeze |
| Not submitted: Epic Chronicles (IRIS) audit, core patient DB | High if in scope of the finding | Unknown (likely High: Linux, IRIS, ODBA) | Hold: add as a source once the ODBA contact is named; confirm whether the finding needs it | Low | ODBA contact unknown; not on the form |

Follow-ups before review (4): (1) Prem: finding ID and finding owner (promised by 15 Jan); (2) Prem: who has the right to share (CMIO, clinical ops director or Privacy) and whether sign-off is needed; (3) analytics team: T3 and T11 for the reporting DB, or confirm it becomes its own intake; (4) one named lead for the access audit source, plus the ODBA contact for Chronicles.

Internal actions (not follow-ups): verify Windows duplicate in Splunk inventory; confirm retention requirement with records/legal; raise interim evidence (FairWarning reports) with Prem now because of the freeze; Privacy discussion on pre-bronze masking and TST PHI.

---

## 3. Is Part 2 intake or onboarding?

Rule used: keep in Part 2 only what changes the Security Value or Effort score, the recommendation, or the timeline. Everything needed only to build goes to onboarding. Anything CDL can find itself, CDL looks up.

### T questions

| Q | Classification | Reason |
|---|---|---|
| T1 Source name | Keep in intake (pre-filled) | Identity of the row. Add "collected from (system)" hint, see section 4 |
| T2 Product, version, engine | Keep in intake | Drives connector pattern. Add edition |
| T3 Switched on today | Keep in intake | Value is zero if off. Make per environment and give the target |
| T4 How sent | Keep in intake | Main Effort and connector driver. Add batch vs real time |
| T5 Log format | Keep in intake, optional | Effort rubric uses format. Could merge into T4 if needed |
| T6 Environments producing the log | Keep in intake | Non-prod PHI and Stage gate planning. Merge with T3 into one per-environment answer |
| T7 Already sent somewhere central | Keep in intake | Duplicate check feeds the rubric. Allow partial. CDL verifies the Splunk side |
| T8 Volume bucket | Keep in intake, optional | Effort rubric. Exact volume measured in dev during onboarding |
| T9 PHI fields | Keep in intake, short | Masking effort and Privacy flag. Full field list or sample goes to onboarding |
| T10 Can the system mask before sending | Move to onboarding | Masking design is agreed with Privacy in onboarding. Intake assumes pipeline masking when T9 lists PHI |
| T11 Anything that makes collection hard | Keep in intake, as checkboxes | Freeze, agent limits, licence and approvals change timeline and Effort |

### Extra questions the technical owners asked for

| Ask | Classification | Where it lands |
|---|---|---|
| Host lists and names per environment | Move to onboarding | Build inventory. Intake only needs "single or many hosts", already visible in T2 |
| Network path, collector placement, firewall | Move to onboarding | Design with network team |
| Service accounts and permissions | Move to onboarding | Build prerequisite, tied to the CR |
| Batch vs real time (acceptable latency) | Keep in intake Part 2 | Add as a T4 option, decides connector and detection value |
| Local retention and backfill | Move to onboarding | Matters for evidence lookback; CDL asks in onboarding |
| Licence and performance approval (who approves) | Keep in intake Part 2 | Add as T11 checkboxes; drives timeline |
| Freeze and maintenance windows | Keep in intake Part 2 | Add as T11 checkbox with dates. CR system and queue name: onboarding |
| Existing consumers (FairWarning, Splunk index and owner) | Split: consumer name stays in T7 (intake); Splunk index, owner and sourcetype: CDL looks up | CDL checks Splunk inventory |
| Epic DB team (ODBA) contact | Keep in intake Part 2 | One field "Other teams needed to collect this source", fixes multi-owner sources |
| Required event IDs, target audit settings | CDL supplies | CDL pre-fills the target in T3 so owners answer against it |
| SQL edition | Keep in intake Part 2 | Add to T2 wording |
| Sample logs, schema doc, timestamp and time zone | Move to onboarding | Redacted or synthetic sample from the technical owner |

Result: Part 2 stays at 11 questions (T10 out, one "other teams" field in), with 3 new options and no new sections. Realistic time with these fixes: 10 to 15 minutes for a source the owner knows, up to 25 for complex sources. Say so on the form.

---

## 4. v3 remaining problems and small fixes

Wording and options only.

| # | Problem (source) | Fix |
|---|---|---|
| 1 | T3 and T6: "switched on" for which environment? (Suresh) | Merge into one grid: "For each environment you have, is this logging on? Prod / TST or QA / Training / Dev: Yes / Partly / No / Not sure" |
| 2 | T7 single choice; logs go partly to Splunk and partly elsewhere (Nadia, Marcus) | Multi-select plus "Partly: some logs or some environments (say which)" |
| 3 | T3 "fully" against what? (Marcus) | CDL pre-fills a target per source type, for example "Windows: logon, account management, policy change, process creation". Owner answers against it |
| 4 | T4 has no batch vs real time option (Nadia) | Add "How quickly is it available? Real time / Within an hour / Daily batch / Not sure" as a sub-option of T4 |
| 5 | T2 lacks edition (Suresh) | "Product, version, edition and, for databases, the engine (for example SQL Server 2019 Enterprise)" |
| 6 | One source can need several teams; access log lives in Epic but is read from Clarity (Nadia) | Add field "Other teams needed to collect this source (for example DBA, Epic ODBA, Splunk team)". Part 1 E column: "Technical owner (lead)" with hint "If several teams are involved, name the lead; list others in Notes" |
| 7 | Reporting DB: two owners, who answers? (Prem, Suresh) | Part 1 hint: "Technical owner is the team that approves configuration changes. If another team runs it day to day, name both." CDL sends Part 2 to the approver, copies the operator |
| 8 | T10 "the system" ambiguous (Nadia) | Moved to onboarding (section 3) |
| 9 | T11 free text misses freeze and approval data | Checkboxes: Change freeze (dates) / No new agents allowed / Vendor support or licence needed / Performance test needed / Another team must approve (name) / Other |
| 10 | A4 "right to share" confuses app owner vs data owner (Prem) | Hint: "In clinical systems this is often the CMIO, clinical operations director or data steward, not the application owner. If not you, name them; CDL will confirm with Privacy." Split if needed: "Business owner (you)" and "Data owner, if different" |
| 11 | Part 2 time stated as about 5 min; actual 10 to 25 (owners) | "About 10 to 15 minutes per source if you know the system; up to 25 if you need to check with other teams" |
| 12 | Part 1 time | Keep "about 15 minutes" (matches Prem) |
| 13 | Prem wants to be copied on Part 2 and told if unanswered (Prem) | What happens next point 2: "We copy you on each Part 2 and tell you if one is unanswered after [5] working days" |
| 14 | Technical owners need context so Part 2 is not "an ask from nowhere" (Prem, Suresh) | Add a 3-line CDL intro at the top of Part 2: who requested it (name, platform, intake ID), why (business reason and deadline from Part 1), what is asked (about 10 to 15 minutes, no changes to systems now) |
| 15 | T9 hard for infra owners (Marcus) | Hint: "Answer only for fields you know; write Not sure otherwise" (already optional) |
| 16 | C6/C7: who decides retention if I am Not sure? (Prem) | C6 hint: "If Not sure, the CDL team confirms with Records or Legal" |
| 17 | B6 odd when answer is "me using the hint" (Prem) | Keep options; rename to "How was the classification decided?" |
| 18 | C5 finding owner unknown (Prem) | Allow "Will send with the reference ID" |
| 19 | E "What it records" still a guess for some sources (Prem) | Hint: "Not sure is fine; the technical owner confirms in Part 2" |
| 20 | Placeholders "[to be confirmed]" in What happens next | CDL lead fills before go-live (section 5) |

---

## 5. Verdict

**Ready for January, with conditions.** Part 1 is ready now. Prem finished in 15 minutes, ticked the acknowledgement without reservations and called nothing in it unnecessary. Part 2 is ready after the wording fixes in section 4 (items 1 to 9, 11, 13, 14), which take about an hour of editing. Do not go live while What happens next still has "[to be confirmed]" for timelines and cost, because Prem's two biggest remaining questions are exactly those. For the eHR item itself, raise the freeze and interim evidence with Prem before the January meeting. Do not wait for the review.

### Decisions the CDL lead must make before go-live

| # | Decision | Why now |
|---|---|---|
| 1 | Timelines: intake cadence, decision turnaround, typical lead time per gate (CR, PRA, SLC, DPA) | Requestors with audit dates cannot plan; the placeholders are visible on the form |
| 2 | Chargeback policy, even if "none" | Prem cannot commit to his director without it |
| 3 | Splunk access policy for non-SOC teams to PHI data (D3 asks, nothing answers) | Requestors expect an answer to what they asked |
| 4 | Masking model given immutable bronze: mask or hash direct identifiers before bronze, or keep raw PHI in a restricted bronze; who approves (Privacy) | No source can mask at its own end; this decides pipeline design and Effort for every PHI source |
| 5 | Stage gate when the app has no Stage: does TST stand in, or does CDL validate on its own staging | The form promises "no Stage does not block you"; the gate must match |
| 6 | Non-prod PHI: may CDL dev/QA receive real PHI from TST, and is TST treated as Prod | B7 and T6 will flag this on most clinical apps |
| 7 | CDL-first policy for feeds already in Splunk (Windows wineventlog): re-route, dual feed or leave as is; who owns UF output changes | Avoids duplicate ingest and the Splunk team being surprised |
| 8 | Deadline rule: bump applies only after the reference ID is verified; what CDL offers when a freeze or gate times make the date infeasible (interim evidence) | eHR is the first case: freeze leaves about 2 weeks |
| 9 | Batch acceptable for compliance-driven sources vs real time for detection sources | Decides Clarity now vs Epic feed (and Ziz) later |
| 10 | Part 2 process: who sends it, response SLA, escalation when unanswered, requestor copied | Infra had no named owner; Prem's date depends on Part 2 |
| 11 | Standard answer for "data owner with right to share" in clinical systems (with Privacy) | Every clinical requestor will hit the A4 question |
| 12 | Retention default owner when requestor says Not sure (Records or Legal) | C6 was a guess on every version |
