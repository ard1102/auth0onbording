# Intake Form v6 (lite) vs v5 vs Splunk questionnaire: results across five scenarios

Prepared by: Rakesh (Cyber Specialist, CDL) | Prepared: 2026-12-15
Inputs: intake_form_v6.md, intake_form_v5.md, splunk_form.md, target_settings_catalogue.md, v6_coverage_map.md, comparison_v5.md, v6_test_*.md and splunk_test_*.md (eHR, Auth0, firewall, medical device, AWS EKS).

**Bottom line.** v6 does what it was built for. Requestors finish in 11.6 minutes (v5: 20.0, Splunk: 12.8) with 76% confidence (Splunk: 50%) and rate it 2.0 out of 5 for overwhelm (Splunk: 2.4). Technical owners spend 8.2 minutes per source (v5: 13.3). On the goal check, the CDL team can set priority from v6 alone (12 of 15 priority inputs Covered, 3 Partly, 0 Missing) and can mostly prepare the environment (8 of 14 Covered, 6 Partly, 0 Missing). The Partly items are mostly not form problems: central copy owners never get Part 2, the CDL did not attach secondary catalogue rows, and policy decisions are still open. The cost of going lite is small and fixable: follow-ups rose from 3.8 to 4.4 per request. A v6.1 with 9 small wording changes and 1 new conditional question (IoT only) closes most of the gap. Use v6.1 in January.

Test caveat: v6 and Splunk testers were told to act busy and skim; the v5 testers were not. Part of the v5 to v6 time saving, and the skipped optional questions, comes from that instruction. This makes the v6 results a fair stress test, not a like-for-like timing comparison.

---

## 1. Scorecard

### 1a. Averages across the 5 scenarios

| Measure | Splunk | v5 | v6 |
|---|---|---|---|
| Questions the requestor sees (Part 1, applicable ones) | 18 (one combined form in 5 of 5) | 26.8 + 8 fields per source row (about 60 fields in all) | 16.0 + 6 fields per source row (about 41 fields in all) |
| Questions per source for the technical owner | 0 (no Part 2; 1 to 3 chat questions via the requestor) | about 15 to 18 (12 core + T7b + 1 to 4 X + secondary X + X4 if cloud) | 13 (12 core + 1 X) |
| Requestor time | 12.8 min (plus 0 to 10 min waiting on chat) | 20.0 min | 11.6 min |
| Requestor confidence | 50% | 75% | 76% |
| Overwhelm, 1 easy to 5 | Requestor 2.4 | Not rated (v5 tests did not ask) | Requestor 2.0; technical owners 2.2 (range 1 to 3) |
| Technical owner time per source | Not measured (no Part 2; detail pushed to follow-ups) | 13.3 min (56 min per scenario) | 8.2 min (34.4 min per scenario) |
| Technical owner confidence | Not applicable | 78% | 76% |
| Follow-ups needed before review | about 6.4 (estimate, see note) | 3.8 | 4.4 |

Follow-up counting rule (same as v3 to v5): questions to named people for facts or decisions about this request; CDL policy items counted separately. Splunk tests did not count follow-ups, so the Splunk figure is the v5 list plus one follow-up per technical owner or team that Part 2 would otherwise have reached, plus requestor facts not asked (deadline date, environments). Treat it as an estimate.

### 1b. Per scenario

| Measure | Form | eHR | Auth0 | Firewall | Medical device | AWS EKS |
|---|---|---|---|---|---|---|
| Requestor questions seen | Splunk | 18 | 18 | 18 | 18 | 18 |
| | v5 | 25 + 5 rows | 26 + 3 rows | 26 + 4 rows | 28 + 4 rows | 29 + 5 rows |
| | v6 | 16 + 5 rows | 16 + 3 rows | 15 + 4 rows | 16 + 4 rows | 17 + 5 rows |
| Requestor time (min) | Splunk | 12 | 12 (+10 wait) | 10 | 15 (+10 wait) | 15 |
| | v5 | 18 | 18 | 20 | 22 | 22 |
| | v6 | 9 | 11 | 12 | 12 | 14 |
| Requestor confidence | Splunk | 55% | 55% | 55% | 45% | 40% |
| | v5 | 82% | 70% | 78% | 75% | 70% |
| | v6 | 80% | 70% | 82% | 80% | 70% |
| Requestor overwhelm | Splunk | 2 | 2 | 2 | 3 | 3 |
| | v6 | 2 | 2 | 2 | 2 | 2 |
| Technical owner overwhelm (v6) | | Nadia 2, Suresh 1, Marcus 1 | Marcus 2, Priya 3 | Anika 3 | Luis 2, Priya 3 | Marcus 3, Priya 2 |
| Technical owner time (min) | v5 | 77 (5 sources) | 36 (3 + transport) | 50 (4 + transport) | 50 (4) | 67 (5) |
| | v6 | 32 (5, one redirect) | 29 (3 + transport) | 30 (4) | 34 (4) | 47 (5) |
| Technical owner confidence | v5 | 78% | 70% | 85% | 78% | 78% |
| | v6 | 74% | 71% | 85% | 70% | 79% |
| Follow-ups | Splunk (est.) | 7 | 6 | 6 | 7 | 6 |
| | v5 | 4 | 3 | 4 | 4 | 4 |
| | v6 | 5 | 3 | 4 | 5 | 5 |

v6 follow-ups (22):
- eHR (5): Prem: finding ID; business owner (A3 has Prem's own name as a placeholder); analytics team as owner of the reporting DB (Suresh redirected); Suresh: Clarity transport (view, ETL window, read load; v5 transport subset reached it, v6 did not); Epic ODBA for Chronicles.
- Auth0 (3): SRE: keep or replace Datadog; Cloud Platform and Cloud Security: landing account owner and KMS; EU DPO: approval and EU landing account.
- Firewall (4): Greg: finding ID; SOC and Splunk team (Dev L. got no Part 2): cutover and dependent detections; Anika and CDL: 40 unlogged DC rules and User-ID, HIP, decryption logs (dropped from Section D); Privacy or HR: EU works council.
- Medical device (5): Regulatory Affairs: 524B reference and retention; Legal: contract use for monitoring and notice; Luis: tenant tagging, EU pinning and EKS control plane gaps (no Container row attached); Cloud Security: does the org trail reach Splunk; Priya S.: gateway Linux gaps and hospital opt-outs (lost with X7 sub-questions).
- AWS (5): PCI Compliance: finding ID and QSA view on interim evidence; CCoE and Cloud Security: transport, cross-account role, KMS, Security Lake reuse; Priya N. and PCI Compliance: where PAN masking happens; FinOps: who pays CloudWatch; Priya N.: user IDs and record reads in app logs (X1 not asked for containers).

The three extra follow-ups vs v5 (22 vs 19) all come from dropped items: the transport subset (eHR), secondary category rows and X7 detail (medical device), and X1 for containers (AWS).

---

## 2. Goal check (most important)

Rating is based on what the test answers actually gave the CDL team across the five scenarios, not what the form intends. Covered = usable answer in every scenario where it applies. Partly = missing, guessed or wrong-fit in at least one. Missing = not obtained unless volunteered.

### 2a. Priority inputs (coverage map section 1)

| Priority input | Splunk | v5 | v6 | Evidence for v6 |
|---|---|---|---|---|
| Identity or authentication events | Partly | Covered | Covered | Category Identity plus X5 caught the Okta Workforce admin sign-in gap; GlobalProtect lost its Identity angle (minor) |
| Cloud control plane | Partly | Covered | Partly | AWS EKS gaps exact; medical device EKS gaps unchecked because no Container row was attached |
| Internet or customer facing | Partly | Covered | Covered | B1 answered in 5 of 5; A4 customer sites for pumps |
| Regulated data or products | Partly | Covered | Covered | B2, B3, B3a, B3b gave PHI, PCI scope with PAN history, FDA/MDR, hospital BAAs; wording issues on B3b (provider, consumers) |
| Enables detections, use cases | Covered (Q7 required, answered 5 of 5) | Covered | Partly | C1 purpose in 5 of 5, but optional C1a skipped in 3 of 5 (eHR, med device, AWS); Dana K.: "my real use cases were lost" |
| Audit finding or regulatory commitment | Partly (no date field; date only when volunteered) | Covered | Covered | C2 and C2a in 5 of 5; reference IDs pending everywhere, as in v5 |
| Duplicate of existing feed | Partly (incidental in 3 of 5) | Covered | Covered | T7 with tool and region: FairWarning, System Pulse, Splunk wineventlog, Datadog (2), org trail, Security Lake, EU threat to Splunk US |
| Debug or storage only | Missing (Actions logs never listed) | Covered | Covered | Owners flagged eHR error logs and Actions as Deferred in T3/T12 |
| Existing connector or pattern | Partly (TA guesses) | Covered | Covered | Product plus T4 in all sources |
| Standard format, native export | Partly (Q12 options do not fit cloud) | Covered | Partly | Native export visible in T4; log format no longer asked (Luis: JSON vs vendor matters for in-house apps) |
| Volume | Partly (50 to 200 GB buckets misfit) | Covered | Covered | T8 plus X counts; skipped only on low-value or redirected sources |
| Custom connector, gateway, agent | Partly | Covered | Covered | T4, T5, T10 ("No new agents", gateway relay, design change) |
| Masking needed | Partly | Covered | Covered | B3 and D Sensitive in all; T9 on every high-value source (PAN, PAT_ID, URLs, patient link ID). Lost: 4688 command line risk (T9 skipped) |
| Both regions | Partly (free text only) | Covered | Covered | A5 plus T1 per source in all |
| Blockers and lead time | Partly (2 of 5 volunteered) | Covered | Covered | T10 freeze dates, regulated requalification, licence, approvers in all |
| **Tally** | **1 Covered, 13 Partly, 1 Missing** | **15 Covered** | **12 Covered, 3 Partly, 0 Missing** | |

### 2b. Environment preparation (coverage map section 2)

| Preparation item | Splunk | v5 | v6 | Evidence for v6 |
|---|---|---|---|---|
| Which lake and residency check | Missing | Partly | Partly | Better than v5: Anika's T7 region caught EU threat logs going to Splunk US; Priya caught "no EU landing". Still a by-hand comparison across respondents; med device tenant tagging not asked |
| Environments to onboard first; real data in non-prod | Missing | Covered | Covered | T3 per environment gave the list in all; B4 caught TST PHI, QA real accounts, lab pumps |
| Connector: reuse or new Ziz build | Partly | Covered | Covered | T4, T5, Product |
| Collection point and placement | Partly | Partly (T1b single choice) | Covered | T5 multi-select fixed mixed paths (VPC flow, Datadog); S3 landing bucket is an awkward fit |
| Landing pattern and latency | Partly | Covered | Covered | T4, T6 (minor overlap "Batched" vs "Daily") |
| Sizing | Partly | Covered | Covered | T8, X counts (38,000 pumps, 46 hosts, 58 firewalls) |
| Masking and Privacy scope | Partly | Covered | Partly | 4688 patient-name risk lost; B3b unanswerable for a provider (eHR) and for consumers (Auth0, AWS); patient link ID still "Not sure" |
| PCI scope for CDL and Splunk | Partly | Covered | Covered | B3a "Yes, logs may contain card data" plus T9 PAN leak |
| Approval path | Partly | Covered | Covered | B2, B3a, T10 "Regulated system (requalification)" |
| Teams to engage | Partly | Partly | Partly | T11 named CCoE, Cloud Security, Splunk team, analytics, ODBA; none of them received Part 2 |
| Existing feed cutover | Missing | Partly | Partly | "Not my call" or "ask SOC" in 4 of 5; feed owners not respondents |
| Retention configuration | Partly | Covered | Partly | C3 total period in all (2 "Not sure", by design); PCI 3 months searchable lost (AWS) |
| Splunk access groups | Partly | Covered | Covered | C4 in all; "SOC only" contradiction gone |
| Gaps to fix before go-live | Missing | Covered | Partly | T3 vs catalogue worked for primary category; secondary rows not attached (EKS, gateway Linux, app containers); no WAF row |
| **Tally** | **0 Covered, 10 Partly, 4 Missing** | **10 Covered, 4 Partly** | **8 Covered, 6 Partly, 0 Missing** | |

### 2c. Verdict on the goal

- **Priority: yes, from v6 alone.** Every scenario could be scored for Security Value and Effort and placed in Onboard now, Phase 2 or Deferred without a follow-up. The three Partly items lower precision (use case detail, format effort, one cloud control plane), not the decision.
- **Environment preparation: mostly.** The CDL team can choose the lake, environments, connector, collection point, sizing and approval path. The six Partly items have three causes: (1) teams holding central copies or transport never get Part 2 (teams, cutover, residency); (2) the CDL did not attach secondary catalogue rows (gaps); (3) two dropped details (PCI searchable period, T9 on servers). Only (3) and part of (1) need form changes.
- **Splunk form cannot do either job.** It collects a Splunk build request: 1 of 15 priority inputs and 0 of 14 preparation items Covered.

---

## 3. What v6 lost compared with v5 (and what to do)

Bar: restore in v6 only if it changes priority or environment preparation.

| Lost item | Effect seen in tests | Changes priority or environment? | Decision |
|---|---|---|---|
| Secondary category (D column) | Med device: EKS control plane and gateway Linux gaps not checked; AWS app containers got no Application row; GlobalProtect lost Identity angle | Yes (gaps to fix, effort) | **CDL process, not the form.** Coverage map says "CDL assigns secondary category", but the tests show it did not happen. Add it to the Part 2 send checklist: assign secondary category, attach both catalogue rows and both X questions. Add a T12 prompt: "If this source also runs on Kubernetes, Linux or another platform, say so" |
| X1 for application logs in containers | Nobody asked whether payment services log user IDs and record reads | Yes (detection value for PCI app logs) | **Restore** by wording: X1 applies to "Application, Database, or containers running an application" |
| Log format (T6 in v5) | Luis: JSON vs vendor format drives parser effort; Envoy text vs JSON mixed | Slightly (Effort for in-house apps only) | **Fold into T2 hint**: "Product and version, and log format if known (JSON, syslog, vendor)". No new question. Detail to onboarding |
| T3 per environment not fitting devices or SaaS | Pumps have firmware groups, SaaS gap is export not generation | Yes (gaps, environments) | **Restore v5.1 wording**: "per environment, account, tenant, site group or firmware version"; SaaS hint "answer whether events are exported". Same in catalogue header |
| X7 compressed (v5 X7a to X7d into one box) | Lost hospital opt-outs; cloud collection (no change) blurred with firmware change (design control, 9 to 18 months) | Yes (lead time decides Phase 2; customer-site constraints decide placement) | **Restore one split**: X7 counts, sites, share producing the log; X7b "Can it be collected without changing the device? If not, what approval and lead time? Any hospital constraints (IT approval, opt-outs)?" One extra conditional question, IoT only |
| Transport or central copy subset | Priya overwhelm 3 (did not know what to skip); Clarity route never asked; Dev L. never reached | Yes (landing, residency, cutover) | **Restore as one instruction line** in Part 2 header: "If you only move logs or hold a copy, answer T1, T4, T5, T7, T10, T11 and give the landing account or instance and its region." Routing itself is a process fix (section 4) |
| PCI searchable period (v5 C8) | Dana Whitfield had no place for "3 months immediately searchable" | Yes (Splunk hot tier sizing) but derivable | **CDL rule, not a question**: if B3a is Yes, set 3 months searchable by default; Legal confirms other cases at onboarding |
| Log reviewer (Splunk Q15, PCI Req 10 owner) | AWS: who performs Req 10 review is unknown | No (operating model, not priority or environment) | **Leave to CDL policy and onboarding** (PCI decision L5 from v5) |
| Redirect detail ("fill T11 only") | Suresh discarded version and edition for the reporting DB | No, but wastes known facts | Wording: "fill T11, and T12 if you know anything useful" |
| Data owner (v5 A5) and business owner certainty | Prem typed his own name; Dana K. is not the estate owner | No | **Wording**: A3 "Business owner, if known; otherwise your manager. We confirm with Privacy". Keep required |
| C1a required in practice (v5 testers filled C2) | Use cases lost in 3 of 5 | Yes (Value High vs Medium) | **Make C1a required, one line, "None yet" allowed.** The Splunk form got use cases in 5 of 5 because Q7 was required |
| Classification (B7, B8), request type, D3 dashboard help, finding owner (C6), "what does it record" | Not missed by any v6 tester; Dana K. liked dropping them | No | Leave out (Privacy, CDL inventory, handoff template, follow-up) |

---

## 4. What still fails in every version

| Failure | Splunk | v5 | v6 | Form fix or CDL process fix |
|---|---|---|---|---|
| Central copy and transport owners never receive Part 2 (Dev L., CCoE, Cloud Security, Splunk team, Clarity, ODBA) | No Part 2 at all | Reached only when CDL read Notes | Named in T11 or T5, never sent | **Process.** Send rule: every team named in D Notes, T5 "central copy", T7 or T11 gets the transport subset, with the requestor copied. Form only adds the transport instruction line (section 3) |
| Catalogue gaps: WAF, error and debug logs, sensitive-table owner, 4688 privacy note, firewall subtypes and licence logs, GuardDuty and "where agreed", CloudTrail data events, EKS audit level, gateway logs, SaaS "exported not generated" | Not applicable | Raised | Raised again, all still open | **CDL artefact fix** (catalogue c1 to c9 from v5) plus detection engineering sign-off. Not a form change |
| Hospital contract use for security monitoring, customer notice, opt-outs | Not asked | B6 asks if contracts exist only | B3b same | **Process (Legal and Privacy decision, L6).** Form already flags it via B3b and X7b; the answer cannot come from a requestor |
| Alert ownership for customer-site devices; US access to EU data | Not asked | Raised | Raised | **Process** (CDL, SOC and PSIRT runbook) |
| Residency comparison done by hand | Not possible | By hand | By hand (better inputs) | **Process plus tooling.** Intake analysis rule: if A5 includes EU and any T1, T7 landing or transport landing is outside the EU, flag. Automatable in ServiceNow, manual in Excel |
| Existing feed keep or replace | Not asked | "Not sure" 6 of 13 | "Not my call" 4 of 5 | **Process.** Existing-feed policy (L2) and asking the feed owner directly |
| Lead times, cost, review cadence placeholders | No section at all | "[to be confirmed]" | Still "[to be confirmed]"; Prem, Dana W. and Dana Whitfield all raised it against real deadlines | **Process** (CDL lead decision L1). Blocking for credibility in January |
| EU works council; PCI Req 10 review owner; PAN in CDL scope | Not asked | Raised | Raised | **Process** (policy decisions L5, L7) |

Conclusion: every failure that survived three form versions is a CDL process or policy gap. More questions will not fix them.

---

## 5. Recommendation

### 5a. v6.1 change list (small, keeps the lite feel)

| # | Change | Where | Type |
|---|---|---|---|
| 1 | C1a required, one line, "None yet" allowed | Part 1 | Optional to required |
| 2 | A4 option "Customer sites (hospitals or clinics we do not run)"; A3 hint "if unsure, your manager; we confirm with Privacy" | Part 1 | Wording |
| 3 | B3 hint "patient IDs or patient link IDs count as patient health data"; B3b "...for customers or partners under a contract (BAA, DPA, processor agreement)? If the data is your own or users are individual consumers, answer No"; show B3b when B3 is Not sure | Part 1 | Wording and trigger |
| 4 | D Category adds "Not sure" (Greg dropped a row rather than guess) | Part 1 | Option |
| 5 | Part 2 header: "T1 to T12 plus one X question"; transport instruction line; redirect "T11, plus T12 if useful"; "Same as Source N" allowed for T1, T10, T11, X4 | Part 2 | Wording |
| 6 | T2 hint adds log format; T3 label "per environment, account, tenant, site group or firmware version", SaaS hint on export | Part 2 | Wording |
| 7 | T7 adds option-style prompt "If this is not your call, name the feed owner" | Part 2 | Wording |
| 8 | X1 applies to containers running an application | Part 2 | Trigger |
| 9 | X7 split into X7 and X7b (collect without device change? approval and lead time? hospital constraints) | Part 2 | 1 new conditional question, IoT only |
| 10 | T12 prompt: "If this source also runs on Kubernetes, Linux or another platform, say so" | Part 2 | Wording |

CDL-side changes that go with v6.1 (not form questions): Part 2 send checklist (secondary category and both catalogue rows, transport subset to every named central copy team, 5-day chase); PCI default of 3 months searchable when B3a is Yes; residency flag rule; catalogue fixes c1 to c9; fill the What happens next placeholders.

**Expected question count after v6.1:** Part 1 has 14 required questions (13 + C1a), 15 to 17 seen per request with conditionals (unchanged from v6), plus 6 fields per source row. Part 2 has 13 per source (14 for IoT devices). The time cost is about 1 minute for the requestor and 2 minutes per IoT source.

### 5b. Verdict: which form in January

**Use v6.1.** It is as quick as the Splunk form (11.6 vs 12.8 min), much more confident (76% vs 50%), less overwhelming (2.0 vs 2.4), and it is the only lite option that lets the CDL team set priority and prepare the environment. Keep v5 for reference only: its extra detail cost 8 minutes per requestor and 5 minutes per source for gains that v6.1 recovers through wording and the CDL send checklist. Do not reuse the Splunk form: it tells requestors their data goes straight to Splunk and leaves 4 of 14 preparation items Missing.

### 5c. How to deliver it

| Option | Strengths | Weaknesses | Fit |
|---|---|---|---|
| Excel workbook | Ready now; repeating source rows and "same as Source 1" are natural; easy to change after each January meeting | Shows every conditional and every X question (more overwhelm); no routing; residency check by hand; version drift by email | Part 2 in January |
| Microsoft Forms | Branching hides B3a, B3b, C2a and per-category X; one question per screen feels light; responses land in a sheet for the intake tracker | No repeating groups (sources need "Add another source?" sections, practical up to about 6); cannot prefill Part 2 per owner or route per source | Part 1 in January |
| ServiceNow catalog item | Conditional logic, multi-row source table, one Part 2 task per source routed to each owner (fixes the central copy routing failure), automated residency flag, audit trail | Needs platform build and change lead time; not realistic before the first January meeting (assumption: no catalog build capacity confirmed) | Target state once v6.1 has run 4 to 6 intakes |

**Plan:**
1. **January (pilot):** Part 1 in Microsoft Forms with branching. Part 2 as a CDL-prefilled Excel sheet per technical owner: one tab per source, T1 and T2 prefilled from Section D, only that source's X question, the catalogue rows pasted on the same tab. Send transport tabs by the checklist.
2. **After 4 to 6 intakes (about Q2 2027):** freeze the wording and build the ServiceNow catalog item, with Part 2 as generated tasks per source and the residency flag as a business rule.

Before the first January meeting, the form is not the blocker. The CDL lead decisions are: placeholders (L1), existing-feed policy (L2) and catalogue sign-off (L3).
