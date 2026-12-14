# Intake Form v5 plus Target Settings Catalogue: test results across five scenarios

Prepared by: Rakesh (Cyber Specialist, CDL) | Prepared: 2026-12-14
Tests: eHR (Prem K., Nadia O., Suresh R., Marcus T.), Auth0 CIAM (Dana W., Marcus L., Priya R.), Palo Alto firewalls (Greg H., Anika V., Dev L.), VitaFlow pumps and PumpLink Cloud (Dana K., Luis M., Priya S.), AWS EKS payments (Dana Whitfield, Marcus Lee, Priya Natarajan). Baselines: v3 for eHR (comparison_v3.md), v4 for the other four (comparison_v4.md).

Bottom line: v5 is better than v4 on every measure and holds up on the eHR regression check. Requestors are faster (20.0 vs 22.4 min) and more confident (75% vs 65%); technical owners spent less time per source (13.3 vs 15.0 min) and are more confident (78% vs 69%). The catalogue is the biggest single gain: T3 became a checklist in every scenario. Of the 13 v4 gaps, 6 are closed and 7 partly closed, none still open. What remains is mostly small form defects (references to a Notes field that Part 2 does not have, single-choice T1b and T6, "SOC only" in a multi-select), one routing gap (teams named only in Notes never get Part 2) and CDL lead decisions that have been open since v3. Ready for January after a half-day v5.1 edit, catalogue fixes and the go-live conditions in section 5.

---

## 1. Scorecard

Format: baseline -> v5. Baseline is v3 for eHR and v4 for the other four.

| Measure | eHR (v3 -> v5) | Auth0 (v4 -> v5) | Firewall (v4 -> v5) | Medical device (v4 -> v5) | AWS / EKS (v4 -> v5) | Average (baseline -> v5) |
|---|---|---|---|---|---|---|
| Requestor time | 15 -> 18 min | 22 -> 18 min | 20 -> 20 min | 30 -> 22 min | 25 -> 22 min | 22.4 -> 20.0 min |
| Requestor confidence | 80% -> 82% | 60% -> 70% | 70% -> 78% | 60% -> 75% | 55% -> 70% | 65% -> 75% |
| Technical owner time (incl. transport subset) | 85 -> 77 min (5 sources) | 45 -> 36 min (3 sources + transport) | 45 -> 50 min (4 sources; v5 adds Dev L. 10 min transport) | 65 -> 50 min (4 sources) | 75 -> 67 min (5 sources) | 63 -> 56 min per scenario; 15.0 -> 13.3 min per source |
| Technical owner confidence | not recorded -> 78% (55 to 90%) | 80/40, 70 -> 85/45, 80 (avg 63 -> 70%) | 80% -> 85% | 80, 50 -> 85, 70 (avg 65 -> 78%) | 70, 65 -> 80, 75 (avg 68 -> 78%) | 69% -> 78% (4 comparable scenarios) |
| Category fit | Good -> Good (access audit App vs DB a guess; error logs only "N/A" vs catalogue) | Partial -> Good (Identity + SaaS secondary; Actions still fits poorly) | Good -> Good (GlobalProtect settled by secondary; X3b/c N/A on 2 sources) | Partial -> Good (gateway IoT + OS; X2 and X7a overlap) | Partial -> Good (hints placed flow logs and WAF; WAF missing from catalogue, X3a pulled in) | 1 Good, 3 Partial -> 5 Good |
| Effort confidence | Medium-High -> Medium-High (DB audit and Windows High; reporting DB Medium-Low) | Medium-High -> High (S1, S3), Medium (S2, no EU landing) | Medium -> Medium-High (100 to 500 GB bucket, +200 GB rule risk known; cutover open) | Medium / Low-Medium -> Medium-High cloud, Medium field (fleet share and 6 to 18 month lead times known) | Medium -> Medium-High (precise T3 gaps; PAN masking point and CCoE access open) | Medium -> Medium-High |
| Residency issue caught by structured answers | N/A (US only) | No -> Mostly (A8, T1, X5, transport landing line; needs cross-respondent comparison) | No -> Partly (only via Splunk team landing line; T7 has no destination region) | Partly -> Partly (T1 and X4 regions per account; tenant tagging not asked) | N/A (US only) | 0 of 3 full -> 1 mostly, 2 partly |
| Existing feeds caught | Yes -> Yes (FairWarning, System Pulse, Splunk wineventlog) | Partly -> Yes (Datadog in E Notes, T7, T7b; T7b answer "Not sure") | Partly -> Yes (Splunk, partial US/EU split, T7b "Not sure") | Partly -> Mostly (Datadog yes; org trail owner got no Part 2) | Partly -> Yes (org trail, Cloud Security index, Security Lake, Datadog) | 1 of 5 -> 4 Yes, 1 Mostly |
| Regulated scope caught (PHI, PCI, regulated device, customer-owned data) | Yes -> Yes (PHI field level, TST real PHI) | Partly -> Partly (patient link ID still only in T9; B6 Not sure) | Partly -> Partly (PHI in URLs Not sure; works council not asked) | Yes -> Mostly (B3, B4, B6 Yes; contract rights not asked) | Partly -> Yes (B5 CDE scope, T9 PAN history, C9 PCI retention) | 2 Yes, 3 Partly -> 2 Yes, 1 Mostly, 2 Partly |
| Follow-ups before review | 4 -> 4 | 4 -> 3 | 5 -> 4 | 5 -> 4 | 5 -> 4 | 4.6 -> 3.8 (23 -> 19) |

Follow-ups in v5 (same counting rule as v3 and v4: questions to named people for facts or decisions about this request; CDL policy items counted separately in section 3e):
- eHR (4): Prem: finding ID (by 15 Jan); data owner and right to share (A5 blank); analytics team as owner of the reporting DB or its own intake; ODBA contact for Chronicles. Splunk team keep or replace (T7b "Not sure") now shows as a structured answer and is handled under the existing-feed policy.
- Auth0 (3): SRE: keep or replace the Datadog stream; Cloud Platform and Cloud Security: owner of `cdl-ingest-us` and KMS; EU DPO: approval and EU landing account. (v4 item "B3 companion app" resolved by the new wording.)
- Firewall (4): Greg: finding ID; SOC and Splunk team: cutover or parallel run; Anika and CDL: 40 unlogged DC rules and extra subtypes; Privacy or HR: EU works council. (EU threat feed to Splunk US is now a known fact, not a follow-up.)
- Medical device (4): Regulatory Affairs: 524B reference and retention; Legal: may hospital contracts be used for security monitoring, is notice needed; Luis: tenant tagging and EU tenants pinned to eu-central-1; Cloud Security: does the org trail reach Splunk. (v4 item "does cloud collection count as a design change" answered in X7c.)
- AWS (4): PCI Compliance: finding ID and QSA view on interim evidence; CCoE and Cloud Security: transport subset, cross-account role, KMS, reuse of Security Lake copy; Priya and PCI Compliance: where PAN masking is enforced; FinOps: who pays CloudWatch and Firehose. (CDE scope now answered in B5; Req 10 review owner moved to CDL policy.)

Regression check on eHR: Part 1 took 3 minutes longer than v3 (new B and C questions, category dropdowns) but confidence held; Part 2 took 8 minutes less across 5 sources, and the catalogue exposed two real gaps in the access log (no source IP, no time zone). v5 does not lose anything v3 caught.

---

## 2. v4 gaps G1 to G13

| # | Gap | Status | Evidence | What is left |
|---|---|---|---|---|
| G1 | T3 target settings missing | Closed | Catalogue attached in all 5; every owner called it the biggest improvement (Marcus T. ran auditpol, Anika found default rules not logging denies, Marcus Lee got an exact EKS gap list) | Catalogue content fixes (section 3c); "draft" status unsettled owners |
| G2 | EU source to US destination | Partly closed | T1 region worked; Auth0 conflict visible across A8, T1, X5 and Priya's landing line | Firewall EU threat to Splunk US caught only by the Splunk team; T7 has no destination region; no "landing region matches source region?" check |
| G3 | Keep or replace existing feed | Partly closed | T7b asked in all 5 | 6 of 13 T7b answers "Not sure" because the feed owner is not a respondent; T7b says "who owns it" but is a dropdown; no "parallel then replace"; CDL policy still open |
| G4 | Central copy and transport owners | Partly closed | T7 option, T1b option and transport subset worked (Suresh 5 min, Priya R. 8, Dev L. 10) | Routing depends on reading E Notes; CCoE (AWS) and Cloud Security (med device) got no Part 2 |
| G5 | One category not enough | Closed | Secondary category used correctly in 4 scenarios; X4 for any cloud source fixed v4's main complaint | Side effects: X3a for WAF, X8 for one namespace, X5 half fits VPN (minor) |
| G6 | Collection point unclear | Partly closed | T1b answered in every block and clarified Clarity, Panorama, org trail | Single choice fails for mixed paths (flow logs, Datadog agent vs archive); no fit for CloudWatch or a landing bucket |
| G7 | Retention options | Closed | C7 to C9 matched PCI exactly (AWS); "12 months" fitted firewall; "My own estimate" used honestly | PCI guide nudged a non-PCI requestor to 3 months; no HIPAA or device hint (wording) |
| G8 | Environments vs accounts, tenants, sites | Partly closed | D1 hint and T3 label worked for AWS and Auth0 accounts | Regional tenant (Auth0 "Prod EU") and firmware groups (pumps) have no place |
| G9 | Regulated scope beyond data type | Partly closed | PCI closed via B5 and T9; B6 captured hospital BAAs and DPAs | B6 asks only if contracts exist, not whether monitoring use is allowed; B6 unclear for consumers and processor agreements; B4 no hint for patient link ID; works council stays CDL-side |
| G10 | Approval paths beyond CR and healthcare | Closed | Auth0, med device and AWS requestors all confirmed step 5 fits | Step 4 routes card data to Privacy only; "DPA" ambiguous next to customer DPAs; SLC unexplained; placeholders unfilled |
| G11 | T4 and T5 missing paths | Closed | Relay, S3 with notifications, CloudWatch subscription and batched or buffered all used | No "Other" or Security Lake option in T4 |
| G12 | T8 buckets and peaks | Partly closed | 100 to 500 GB bucket used for firewall | Peak factor goes "in Notes", which Part 2 does not have (Priya N., Marcus Lee) |
| G13 | Stated times too low | Closed | Part 1 18 to 22 min, Part 2 8 to 18 min per source, within the stated ranges | None |

Tally: 6 closed, 7 partly closed, 0 open.

---

## 3. Remaining issues

### (a) Form defects

| # | Defect | Seen in | Fix (v5.1) |
|---|---|---|---|
| a1 | T8 and T7b refer to Notes; Part 2 has no Notes field. T7b asks "who owns it" but is a dropdown | AWS (Marcus, Priya), Auth0, Firewall | Add optional "T12 Notes" at the end of Part 2 core; T7b becomes dropdown plus "Owner of the existing feed (team)" |
| a2 | T1b and T6 are single choice; real sources mix paths and formats | AWS (flow logs, Datadog, Envoy text) | Make both multi-select with "say which environments use which" |
| a3 | D2 "SOC only" inside a multi-select | Auth0, Firewall, Med device, AWS (4 of 5) | Reword: "The SOC always has access. Who else will need to search this data?" Options: No one else / My team / Product security or PSIRT / Audit or compliance / Other / Not sure |
| a4 | X4 and X5 overlap with T1 (tenants and regions asked three times); X4 repeats across sources of one platform | Auth0, Med device, AWS | X4: drop regions (in T1), keep accounts in scope and excluded, export enabled; X5: plan, vendor retention, other IdP for admin sign-ins. Allow "Same as Source N" |
| a5 | T7 does not ask where the existing feed lands | Firewall (EU threat logs to Splunk US missed by owner) | T7: "...and where it lands (tool, instance and region)" |
| a6 | T7b lacks "Run in parallel, then replace" | Firewall | Add option |
| a7 | T4 has no Other option | AWS (Security Lake) | Add "Other (please name)" |
| a8 | Transport instruction reuses T1 "region where this source runs"; T1b options describe sources, not landing buckets | Auth0 (Priya R.) | Transport line: "Landing account or instance, region, and does it match each source's region?" |
| a9 | T3 "switched on" misleads for SaaS (generated by default, gap is export) and for devices (firmware, not environment) | Auth0, Med device | T3 label adds "or firmware version"; hint "For SaaS, answer whether events are exported and retained" |
| a10 | Technical owner rule ("team that approves configuration changes") points at change boards (Design Change Board, CAB, CCoE) that own no logs | Med device, AWS, eHR reporting DB | Hint: "the team that runs the source and raises its changes; name any change board in Notes" |
| a11 | B4 has no hint for patient status or patient link IDs; B6 examples only fit hospital contracts | Auth0, AWS | B4 hint; B6 "customers or partners under a contract (BAA, DPA or processor agreement). For individual consumers, answer No" |
| a12 | C7 and C8 guide is PCI only | eHR (HIPAA 6 years?), Firewall | Add "For HIPAA, device or other rules, the CDL confirms with Legal. If no rule applies, choose Not sure for C8" |
| a13 | Step 4 routes card data to Privacy only; "DPA" ambiguous; SLC never spelled out | AWS, Med device | Step 4 "Privacy office, and PCI Compliance for card data"; step 5 spell out SLC and say "the CDL's DPA, not your customer contracts" |
| a14 | Minor: C3 cannot mark an internal target date; A7 own hospitals vs customer sites; T10 examples (DBA) do not fit devices; repeating T10 and T11 per source; X2 and X7a overlap for gateways | Auth0, eHR, Med device, Firewall | Wording only (see section 4, P3) |

### (b) Routing gaps

| # | Gap | Seen in | Fix |
|---|---|---|---|
| b1 | Part 2 goes only to Section E technical owners. Central copy and transport teams appear only in E Notes, so they are reached by chance (Priya R. because CDL read Notes) or not at all (CCoE, Cloud Security for the org trail) | Auth0, Firewall, Med device, AWS | CDL process rule: every team named in E Notes as transporting or holding a central copy gets the transport subset. State it in What happens next step 2. Add it to the Part 2 send checklist |
| b2 | No "I am not the right owner, redirect to" | eHR (Suresh, reporting DB), AWS (Marcus, CloudTrail is CCoE) | Part 2 intro: "If you are not the right owner, reply with Redirect to: name, team. The CDL team will re-send." Redirects do not restart the 5-day clock for the requestor |
| b3 | T7b keep or replace is asked of people who do not own the feed (SRE, Splunk team, Cloud Security, CCoE) | Auth0, Firewall, Med device, AWS, eHR | Owner name captured in T7b (a1); CDL sends the keep or replace question to that owner, or decides under the existing-feed policy |
| b4 | Source owner picks the stream destination (Auth0 asks Marcus for AWS account and region) but only the transport owner is asked about landing | Auth0 | Covered by a8 plus the CDL residency check rule (if A8 includes EU and landing region is not EU, flag) |
| b5 | Requestor is not always the estate owner (Product Security for pumps) | Med device | Keep: A4 names the business owner. No change |

### (c) Catalogue fixes

| # | Fix | Source |
|---|---|---|
| c1 | Add a WAF entry under Cloud service: full logging per web ACL, redact Cookie and Authorization headers before enabling | AWS (Marcus fell back to the Network row) |
| c2 | CloudTrail: data events for buckets holding sensitive or card data (PCI relevant); GuardDuty marked optional, owned by Cloud Security; define "VPC flow logs where agreed" as agreed by CDL and owner at intake, per environment | AWS, Med device |
| c3 | EKS: state the audit policy level (Metadata for Secrets and ConfigMaps, never RequestResponse bodies) | AWS |
| c4 | Application row: error and debug logs are out of scope by default unless a security use is justified; "API key or token use" only where the app issues keys | eHR (Nadia), Auth0 (Actions) |
| c5 | Windows: privacy note on 4688 command line (paths can contain patient names); agree with Privacy before enabling | eHR (Marcus T.) |
| c6 | Database: say who names the sensitive tables (application owner with the CDL) and that read auditing may come from the application audit log instead of SELECT auditing | eHR (Suresh) |
| c7 | IoT: guidance for gateways' own logs (use OS row, collected from the gateway or via a software change); define "connectivity changes"; add clock sync and log integrity as notes | Med device (Priya S.) |
| c8 | Network: default subtypes (traffic session end, threat, URL, WildFire, system, config, GlobalProtect), optional ones (User-ID, HIP, decryption, tunnel) and note licence-dependent logs | Firewall (Anika) |
| c9 | Header: replace "draft" with "agreed targets for discussion; gaps become onboarding tasks agreed with you, not mandated code changes"; SaaS rows judged on export, not generation | eHR (Suresh), AWS (Priya N.), Auth0 (Marcus) |
| c10 | Detection engineering sign-off on minimum events per category (still pending) | Catalogue status line |

### (d) Questions to keep in onboarding (not on the form)

| Topic | Raised by |
|---|---|
| Local retention and backfill window (SQL audit 10 to 14 days, Auth0 30 days via API, gateway 3 days, Panorama 90 days) | Nadia, Suresh, Marcus L., Priya S. |
| Service accounts and permissions (Clarity read, VIEW SERVER STATE, IRSA roles, cross-account roles, KMS grants) | Suresh, Marcus Lee |
| Network path and collector placement (servers to CDL collector, CDE to Databricks, hospital firewalls) | Marcus T., Marcus Lee, Priya S. |
| Samples, schema, timestamp and time zone; pod metadata | Nadia, Priya N. |
| HA pair duplicates, syslog transport and format (TCP, TLS, CSV vs CEF), dependent detections, sourcetypes and parallel run length | Anika, Dev L. |
| NTP and device clock sync, log integrity, pump buffer overflow | Anika, Priya S. |
| Delivery health: dead-letter queue, alarms, Auth0 stream auto-pause | Marcus L., Priya R. |
| CR system and queue name; host lists; ADD/SDD documents (context lists ADD/SDD as a proposed addition; v4 moved it to onboarding and no v5 respondent missed it) | Suresh, context.md |

### (e) CDL policy items (decisions, not form fields)

| # | Decision | Triggered by |
|---|---|---|
| e1 | PCI: who performs Requirement 10 log review (SOC or app team); whether CDL and Splunk accept PCI scope if PAN reaches them; where PAN masking must happen before bronze | AWS |
| e2 | Hospital contracts: may customer device data be used for security monitoring, and must customers be notified (Legal and Privacy) | Med device |
| e3 | Alert ownership for customer-site devices: who responds and who informs the hospital (CDL, SOC and PSIRT runbook); US access to EU lake data for PSIRT and SOC | Med device |
| e4 | EU works council and employee monitoring for named traffic and URL logs | Firewall |
| e5 | Existing-feed policy (open since v3): keep, dual run or replace, and who decides when the feed owner is not a respondent | All 5 |
| e6 | EU landing accounts (Auth0 EU, firewall EU) and the residency review rule | Auth0, Firewall |
| e7 | Carried from v3: cadence, turnaround, gate lead times, chargeback (still "[to be confirmed]" in v5); non-SOC Splunk access to PHI; masking model before bronze; retention default owner | eHR (Prem's top question again), AWS (cost at about 260 GB/day) |

---

## 4. v5.1 fix list (wording and options only, no new sections)

| Priority | Fix | Where | Closes |
|---|---|---|---|
| P1 | Add optional "T12 Notes" (peak factor, feed owner, anything else); T7b adds an owner name | Part 2 core | a1, G12 |
| P1 | T7 asks where the existing feed lands (tool, instance, region); T7b adds "Run in parallel, then replace" | T7, T7b | a5, a6, G2, G3 |
| P1 | Transport line asks landing account or instance, region, and match with source region | Part 2 instruction | a8, b4, G2 |
| P1 | Part 2 intro: "Redirect to: name, team"; step 2: transport and central copy teams named in Notes also get Part 2 | Part 2 intro, What happens next | b1, b2, G4 |
| P1 | D2 reworded: "The SOC always has access. Who else...?" | D2 | a3 |
| P1 | Step 4 adds PCI Compliance for card data; step 5 spells out SLC and clarifies DPA | What happens next | a13, G10 |
| P2 | T1b and T6 multi-select; T1b adds "A cloud log service"; T4 adds "Other (please name)" | Part 2 core | a2, a7, G6, G11 |
| P2 | X4 and X5 de-duplicated against T1; "Same as Source N" allowed for X4, T10, T11 | X4, X5 | a4, a14 |
| P2 | T3 label adds "or firmware version"; SaaS hint on export | T3 | a9, G8 |
| P2 | Technical owner hint names the running team, change board in Notes | Section E | a10 |
| P2 | B4 patient link ID hint; B6 broadened to partners and processor agreements, consumers answer No | B4, B6 | a11, G9 |
| P3 | C7 and C8 hint for HIPAA and device rules; C3 option "Internal target date"; A7 hint for own hospitals; T10 examples per category; X2 vs X7a note for gateways | Various | a12, a14, G7 |

Size: about half a day of editing. No change to question count except one optional Part 2 field (T12).

---

## 5. Verdict

**Yes, v5 with the v5.1 fixes is ready for the January intake meetings, with conditions.** It handled five very different requests, scored better than its baseline on every measure, and lost nothing on the eHR regression check. The remaining defects are small and known, and none would mislead a review. The real risk for January is not the form. It is decisions that have been on the list since v3 and are still visible as "[to be confirmed]" on the page requestors read.

### Go-live conditions: form work (Rakesh, before the first meeting)

| # | Condition | Effort |
|---|---|---|
| F1 | Apply v5.1 P1 and P2 fixes (section 4) | About half a day |
| F2 | Catalogue fixes c1 to c9 and remove "draft" wording | About half a day |
| F3 | Part 2 send checklist: attach catalogue rows for primary and secondary category; send transport subset to every team in E Notes; handle redirects; requestor copied; chase after 5 working days | 1 hour |
| F4 | Internal Intake Analysis: residency column and rule (A8 includes EU and any landing or existing destination outside EU = flag) | 1 hour |

### Go-live conditions: CDL lead decisions

| # | Decision | Blocking? |
|---|---|---|
| L1 | Fill the placeholders: review cadence, decision turnaround, typical gate lead times, chargeback (even "none for now") | Yes, for every request |
| L2 | Existing-feed policy (keep, dual run, replace) and who decides when the feed owner is not a respondent | Yes, came up in 5 of 5 |
| L3 | Detection engineering sign-off on catalogue minimum events | Yes, the catalogue drives T3 and Effort |
| L4 | EU landing accounts and residency rule (Auth0 EU, firewall EU) | Before those items are reviewed |
| L5 | PCI position: CDL and Splunk scope if PAN arrives, Req 10 review owner, masking point | Before the payments item |
| L6 | Hospital contract use for monitoring, customer notice, alert ownership for customer devices, US access to EU data | Before the medical device item |
| L7 | EU works council position on employee traffic and URL logs | Before the firewall item |
| L8 | Carried from v3: non-SOC Splunk access to PHI, masking before bronze, retention default owner | Before the first PHI item (eHR) |

If L1 to L3 are not settled by the first January meeting, run the meeting on v5.1 anyway but tell requestors in writing that timelines and cost will follow, and hold "Onboard Now" decisions on items with existing feeds until L2 is decided.
