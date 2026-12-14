# Intake Form Comparison: Splunk questionnaire vs CDL v1 vs CDL v2

Prepared by: Rakesh (Cyber Specialist, CDL) | Requestor: Prem K. (eHR, same facts in all three) | Prepared: 2026-12-14

Bottom line: v2 is the best intake form of the three. It is the fastest for Prem, it is the only one that catches non-prod PHI and per-source PHI, and it is the only one that sets expectations. Effort and connector scoring are still weak on all three forms, because Prem cannot answer technical questions. The fix is to route those questions to per-source technical owners or to the onboarding stage, not to add more questions. The Splunk form does a few things better, mostly things that belong in onboarding.

---

## 1. Scorecard

| Measure | Splunk (old) | CDL v1 | CDL v2 |
|---|---|---|---|
| Requestor time | 25 min | 35 min | 20 min |
| Requestor confidence | ~50% | ~65% | ~70% (A to D ~85%, E ~40%) |
| Number of questions | 18, one form per source | 20 + 5-column source table | 22 numbered (header says 20) + 10-column source table + 1 acknowledgement |
| Security Value scoring confidence | Medium: HIPAA and audit are clear, but one combined form means no per-source split | Medium: high for app access, but access and debug are mixed in one row | High: per-source event kind separates audit, debug and DB audit |
| Effort scoring confidence | Low: collection, TA, sample and volume all Unknown | Low: no format, export method or hosting | Low-Medium: hosting (Dallas DC), SQL 2019, error logs as files, access log switched on; export method still "Not sure" for 4 of 5 sources |
| Lake routing (US/EU) decidable | Low: "Dallas" appears only incidentally, no region question | Medium: Q6 = US, no "US-hosted, EU people's data" option, no per-source location | High: A6 + A7 + per-source location |
| PHI risk spotted at intake | Medium: Q17 HIPAA, platform level only | Medium: Q11 HIPAA, answered about the platform, not the logs | High: B4 + per-source column (access log has name/MRN) |
| Non-prod real PHI spotted | No: not asked, only in feedback | Low: incidental note "Prod and test both", not asked | Yes: B6 = Yes, test refreshed from prod |
| Connector path decidable | Low | Low | Low-Medium: on-prem DC and SQL 2019 point to existing patterns; Epic export still unknown, so Ziz need is unknown |
| Deadline validity checkable | Low: free text, no ID | Low: ID missing, not required | Medium: required field forces a placeholder and the requirement sentence, but the ID is still missing |
| Expectations set (CDL first, dev to prod gates) | None | None | Partial: path and CDL-first explained; no lead times, Stage mismatch, SLC/DPA not explained |
| Onboarding-only detail asked too early (count) | 7 (Q8 volume, Q9 user count, Q10 eng help, Q12 collection, Q13 TA, Q14 sample, Q16 index restriction) | 3 (Q20 TA, GB/day volume, Q12 evidence attachment) | 2 (E "How sent" as required, SLC/DPA commitment in acknowledgement) |
| Follow-up questions needed before review (count) | 11 | 7 | 5 |

Splunk follow-ups (11): finding ID, split app vs DB vs Windows, region, non-prod PHI, PHI fields in logs, access vs debug scope, auditing enabled, export method, security owner, hosting, reporting DB scope.

v2 follow-ups (5, listed in section 2 footnote): finding ID and requirement (incl. retention), Epic access log export, SQL Audit state, reporting DB owner and scope, Windows server owner. Security contact, CMDB ID, TA and duplicate checks are CDL lookups, not follow-ups.

---

## 2. Intake Analysis (v2 submission only)

Common to all rows: Platform = eHR (Epic), Region = US, Primary driver = Compliance, Deadline = Audit finding, Target date = 2027-03-31 (ID pending), Status = Pending info, Owner = Rakesh, Review = January 2027 meeting.

| Source | Security Value | Effort | Suggested recommendation | Confidence |
|---|---|---|---|---|
| eHR access audit log (Epic) | High: patient record access, PHI, directly satisfies the audit finding, enables snooping detections | High: export method unknown (likely Ziz build), name/MRN in content means heavy PHI masking | Onboard Now (High x High = Phase 2, moved up one for the audit finding, conditional on a verified finding ID) | Value High, Effort Low (hinges on Epic export method) |
| eHR application error logs | Low: errors and debugging, operational use, already in vendor monitoring tool | High: files on server, unstructured, PHI content unknown | Deferred, exclude from scope (deadline bump does not apply: not what the finding requires) | Value Medium (Prem says it is mixed with some access info), Effort Medium |
| eHR database audit (SQL Server 2019, Dallas) | High: privileged and direct DB access to PHI, data-layer evidence for the finding | Medium: known source type on-prem, single region; auditing state unknown, PHI may appear in query text | Onboard Now (High x Medium), blocked until SQL Audit is confirmed on | Value Medium (zero if auditing is off), Effort Medium |
| Reporting DB (SQL Server) | High per rubric (full PHI copy), but not clearly tied to the finding | Medium if it follows the SQL pattern; everything else "Not sure" | Hold: split into its own intake item with the analytics team as owner; then score like the DB audit row | Low on both |
| eHR app servers (Windows) | Medium (sign-ins, investigation support); Low if infra already sends it | Low: standard Windows pattern, possibly an existing agent | CDL checks Splunk inventory first. New: Onboard Now (Medium x Low). Duplicate: reuse feed, no onboarding | Value Low (duplicate unknown), Effort Medium |

Follow-ups to send Prem: (1) finding ID, exact requirement, and whether it states a retention period; (2) Epic team: can the access log be exported separately, and how (file, syslog, API)? (3) Suresh: is SQL Server Audit on today, and if not, can it be? (4) Reporting DB: who owns it, and is it in the finding's scope? (5) Name of the infra owner for the Windows app servers.

Internal decisions (not for Prem): PHI in CDL non-prod (B6 = Yes), pre-bronze masking for name/MRN, Splunk access for his team (D4), retention owner.

---

## 3. What the Splunk form does better than both CDL forms

| Splunk item | Why it is better | Belongs in |
|---|---|---|
| Q14 Sample log event | Only form that asks for real evidence of format; settles effort and PHI fields faster than any question. Prem could not get one and was nervous pasting PHI | Onboarding, as a redacted or synthetic sample or a field list from the technical owner, never raw PHI in a form |
| Q11 Retention, always asked with concrete buckets | v2 hides retention behind a C2 condition; Splunk always asks | Intake: "Is a retention period mandated, and by whom?" Onboarding: exact period and tiering |
| Q9 Number of Splunk users | Concrete sizing for RBAC and licensing; v2 D4 asks who, not how many | Onboarding (RBAC provisioning), once the PHI access model is decided |
| Q16 Critical data means restricted index | Honest about the consequence of the answer; v2 B7 asks criticality with no stated purpose | Onboarding: CDL decides index restriction from classification; intake keeps classification only |
| Q7 Use cases in free text | Richer than a dropdown; Prem's "show auditors who accessed which records" is a scoreable detection requirement | Intake, already partly covered by v2 C4 requirement sentence |
| Q5 Data owner "has the right to forward and share it" | Defines authority to share data, which the DPA needs | Intake: add to v2 business owner guidance |
| Q15 Who reviews the data, with contacts | Names consumers of reports and alerts | Onboarding |
| Q10 Need engineering help for dashboards/reports/alerts | Surfaces who builds the audit access report (unowned today) | Onboarding, plus one intake line: "Who will produce the access review report?" |
| Q12 Collection method with forwarder note | Tells the requestor that an agent install may be needed on their servers | Onboarding, asked of the technical owner |
| Q13 App or TA | Useful to the build | CDL internal lookup, never ask the requestor |

Splunk weaknesses kept out: one form per source, 50 GB minimum volume bucket, overlapping sourcetypes, I1-05 evidence, no "what happens next".

---

## 4. Remaining v2 problems and fixes

| # | Problem (source) | Fix |
|---|---|---|
| 1 | D1 environments: Prem has Dev, TST, Prod, Training, no Stage; worried missing Stage blocks him (Prem) | Multi-select: Dev / Test or QA / Stage or pre-prod / Training / Prod / Other (name). Guidance: "Use your own names. Not having Stage does not block you; the Dev to Prod steps are CDL pipeline stages." CDL lead to confirm what the Stage gate validates if the app has no Stage |
| 2 | Event kind is single choice; logs are mixed; "Sign-ins and access" overlaps "Patient or customer record access" (Prem) | Multi-select. Options: Sign-ins and sign-outs / Who viewed or changed records or data / Admin and configuration changes / Security alerts / Errors and debugging / Performance and health / Not sure |
| 3 | One technical contact; Prem has three teams (Prem) | Move to a per-source column "Technical owner (team or person who can change this system's config)". A5 keeps Business owner (R) and Security contact (O) |
| 4 | Audit reference ID required, Prem does not have it, typed a placeholder (Prem) | Options: "ID: ___" or "Pending, will send by [date]", plus required "Finding owner in Internal Audit" and the requirement sentence. Deadline bump applied only once CDL verifies the ID with Internal Audit before review |
| 5 | A4 CMDB ID: "you can look it up" (Prem) | Remove. CDL looks up CMDB entry, security owner and business criticality together from the platform name |
| 6 | C1 and C2 overlap (Prem, v1 and v2) | Merge into one multi-select "What do you need these logs for?" with "mark the main one". CDL derives Primary driver for the Intake Analysis |
| 7 | B7 criticality: "why does it matter for logs?" (Prem) | Remove; CDL takes CMDB criticality (feeds the rubric's "business-critical application" in Medium). If kept, add "Why we ask: helps rank security value. It does not change who can see your logs" |
| 8 | "Confirm masking at source is turned off" for PHI worries Prem; he wants Privacy involved (Prem, review) | Replace with: "During onboarding we will agree with you and the Privacy office how patient data in logs is protected. We will ask whether your system already masks fields before sending. Nothing changes without Privacy approval." Internal note: bronze is immutable, so the CDL design must mask direct identifiers before bronze; the current wording contradicts that |
| 9 | Acknowledgement commits his team to SLC/DPA he does not understand (Prem) | Ack only understanding, not ownership: "I understand logs go to the CDL first and onboarding has approval steps; the CDL team will explain each step my team is asked to do." Add one plain line each for CR, SLC docs and DPA with a link and a CDL contact |
| 10 | "Fixed lead times" with no numbers; what if Phase 2 or Deferred against an audit deadline (Prem) | Publish intake cadence, decision turnaround and typical lead time per gate (CDL lead to supply numbers). Add: "Deadline items: tell your auditor early; we can help agree interim evidence" |
| 11 | D4 asks who searches in Splunk, never answers whether his team can (Prem, review) | Add to What happens next: "Access for non-SOC teams to patient data in Splunk is decided with Privacy during onboarding" |
| 12 | Retention hidden behind C2 condition; HIPAA 6 years is hearsay (Prem, review) | Always show D3. Add "Set by: Regulation / Audit finding / Legal / My own estimate / Not sure". Not the requestor's call; CDL confirms with records/legal |
| 13 | B1 patients via MyChart ambiguity (Prem) | "Who signs in to this platform directly? Count people whose data it holds only if they sign in to it" |
| 14 | B3 device question still unclear (Prem, review) | "Receiving readings from devices does not count. Yes only if this platform is part of a regulated product" |
| 15 | A1 "different owner" undefined; reporting DB bundled (Prem, review) | Define owner: "the team that approves changes to it". Add: "Not sure? List it as a source and note it; CDL will decide whether to split" |
| 16 | B5 "who confirmed" answered by nobody (Prem) | Options: Privacy office / My judgement using the hint / Not confirmed. CDL confirms with Privacy for Highly Restricted |
| 17 | E "How sent" required, Prem cannot answer (Prem) | Make optional and send to the per-source technical owner |
| 18 | Numbering: header says 20, actual 22; D4 before D3 (review) | Renumber; fix the count |
| 19 | Chargeback unanswered (Prem, all forms) | One line in What happens next stating the policy, even if none |

---

## 5. Final recommendation

### v3 changes (priority order)

1. Per-source technical owner column; route "How sent", "switched on" and volume to that owner (fixes the low Effort and connector confidence on every form).
2. Event kind multi-select with non-overlapping options (fixes access vs debug scoping).
3. Rewrite masking and acknowledgement text: Privacy involved, ack understanding not ownership, plain-language CR/SLC/DPA (removes the biggest trust problem).
4. Add real timelines, Splunk access policy, chargeback and deadline-risk guidance to What happens next.
5. Audit reference: allow "Pending by date" plus finding owner; CDL verifies before applying the deadline bump.
6. D1 environment options in the requestor's terms, with Training and "no Stage is fine".
7. Always ask retention requirement with "Set by".
8. Cut A4 CMDB ID and B7 criticality (CDL lookups); merge C1 and C2.
9. Wording fixes: B1, B3, A1 owner definition, B5 confirmation options, renumbering.

Net effect: about 19 platform questions, fewer required fields for the requestor, no new technical questions.

### Splunk questions to move into the onboarding stage

| Splunk Q | Onboarding form |
|---|---|
| Q8 Volume | CDL measures in dev; requestor range stays optional at intake |
| Q9 Number of users | RBAC provisioning after the PHI access decision |
| Q10 Engineering help for dashboards/reports | Build plan, with owner of the audit access report |
| Q11 Exact retention period | Retention configuration (intake keeps "mandated, by whom") |
| Q12 Collection method / forwarder | Technical owner checklist, tied to the CR |
| Q13 App or TA | CDL internal lookup |
| Q14 Sample log | Redacted or synthetic sample, or field list, from the technical owner |
| Q15 Reviewers and contacts | Alert and report recipients |
| Q16 Index restriction | CDL decision from classification |
| Q18 Classification evidence | Privacy confirmation during the PRA |

Keep at intake (already covered by v2): Q1/Q7 purpose and use case, Q2/Q3 name and description, Q5 data owner (add "right to share"), Q17 regulations.
