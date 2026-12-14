# Intake Form v4: test results across four log source types, and v5 proposal

Prepared by: Rakesh (Cyber Specialist, CDL) | Prepared: 2026-12-14
Tests: Auth0 customer identity (Dana W., Marcus L., Priya R.), Palo Alto firewalls (Greg H., Anika V.), VitaFlow infusion pumps and PumpLink Cloud (Dana K., Luis M., Priya S.), AWS EKS payments (Dana Whitfield, Marcus Lee, Priya Natarajan). Reference: v3 on eHR (comparison_v3.md).

Bottom line: v4 works as a general form. All four very different requests produced enough information to score Security Value with high confidence and to recommend an outcome for 16 of 16 submitted sources. It is weaker than v3 was on its home case: requestors took 24 minutes on average (v3: 15) at about 61% confidence (v3: 80%), and follow-ups rose to 4.75 per request (v3: 4). Three problems showed up in every test or nearly every test: T3 points to target settings that do not exist, an EU source heading to a US destination is only caught in free text, and nothing asks whether an existing feed should be kept or replaced. Build a small v5 (P1 items, about 1 to 2 days of editing plus the target settings catalogue) before January. Do not go live with v4 as it is.

---

## 1. Scorecard

| Measure | Auth0 (Identity SaaS) | Firewall (network estate) | Medical device (pumps + cloud) | AWS / EKS (payments) | v3 on eHR (reference) |
|---|---|---|---|---|---|
| Requestor time | 22 min | 20 min | 30 min | 25 min | 15 min |
| Requestor confidence | 60% | 70% | 60% | 55% | ~80% |
| Technical owner time | 45 min (Marcus 30 for 3 sources, Priya 15 for transport) | 45 min for 4 sources (incl. 15 min with Splunk team) | 65 min (Luis 25 for 2, Priya S. 40 for 2) | 75 min (Marcus 55 for 4, Priya 20 for 1) | 85 min for 5 sources |
| Technical owner confidence | Marcus 80% (S1, S2), 40% (S3); Priya 70% | Anika 80% | Luis 80%; Priya S. 50% | Marcus 70%; Priya 65% | Not recorded per owner; connector confidence Medium to High |
| Category fit | Partial: Identity fits; Actions logs guessed; X4 and X5 both needed; no transport role | Good: 3 of 4 clean; GlobalProtect Network vs Identity | Partial: pumps fit; gateway IoT vs OS; cloud infra spans X4 and X8 | Partial: CloudTrail, EKS fit; flow logs and WAF got X3 (devices, sites); container app logs needed X1 | Good (application and database shape) |
| Security Value scoring confidence | High (S1, S2), High that S3 is Low | High | High (regulated device, 524B commitment) | High (S1, S2, S3, S5), Medium (flow logs) | High |
| Effort scoring confidence | Medium-High (S1), Medium (S2: no EU landing), High (S3) | Medium: "Over 100 GB" hides 280 vs 600 GB; cutover undecided | Medium for cloud sources, Low-Medium for field sources | Medium: "Native cloud export" chosen for everything; shared org trail; PAN risk | Medium-High |
| Lake routing decidable | Medium: A8 "Both" plus EU tenant clear, but planned landing is a US account | Medium: EU collectors in Frankfurt, but EU threat logs go to Splunk US today | Medium-High: separate US and EU accounts; tenant tagging for EU routing unknown | High (US only; traveller note in free text) | High |
| Data residency issue caught by the form | No: free text only (Dana Notes, Marcus T11, Priya T11) | No: only in T7 text and Anika's feedback | Partly: A8 flags Both; per-tenant routing not asked | Not applicable | Not applicable |
| Regulated data caught | Partly: PII yes; PHI (patient link ID in sapi events) found only in T9; B4 said Not sure | Partly: PII yes; URLs with health or personal data in T9; EU employee monitoring not asked | Yes: B3 regulated device, B4 PHI; customer as data controller only in free text | Partly: B4 card data yes; PCI CDE scope not asked; past PAN leak only in T9 | Yes, field level |
| Shared or existing feeds caught | Partly: Datadog in Notes and T7; keep or replace not asked | Partly: Splunk feed in T7; cutover not asked; A3 confusion | Partly: Datadog in T7; org trail reach unknown | Partly: org trail, Security Lake, Cloud Security index, Datadog all found, but T7 cannot say "another team owns the central copy" | Yes (Windows duplicate, FairWarning) |
| Follow-ups needed before review | 4 | 5 | 5 | 5 | 4 |

Totals across v4 tests: 16 sources submitted plus 1 transport block; requestor time average 24 min; technical owner time 230 min, about 14 min per source (v3: 17); follow-ups 19.

Follow-ups by scenario:
- Auth0 (4): Dana: data owner and whether the companion app login is regulated (B3); SRE: keep or replace the Datadog stream (one stream per tenant used today); Priya and Cloud Security: who owns the landing account (`cdl-ingest-us` or `cust-digital-prod`) and KMS policy; EU DPO: approval and EU landing account for `cust-prod-eu`.
- Firewall (5): Greg: audit finding ID (by 15 Jan); Splunk team: replace or run in parallel; Anika and CDL: which extra subtypes (User-ID, HIP, decryption, tunnel) and whether to enable the 40 unlogged DC rules (+200 GB/day); Privacy or HR: EU works council position on logging employee traffic and URLs; Anika: route EU collectors to the EU lake and stop the current EU to Splunk US threat feed.
- Medical device (5): Regulatory Affairs: 524B reference (by 15 Jan); Legal and Privacy: do customer BAAs and DPAs allow security monitoring use of device data; Quality: does CDL collection from the cloud count as a design change (CR vs QMS path); Luis: tenant tagging for EU routing and customer data in non-prod; Cloud Security: does the org trail already reach Splunk.
- AWS (5): PCI Compliance: CDE scope and finding ID; CCoE and Cloud Security: reuse org trail copy or new collection, cross-account KMS; Priya: where PAN masking is enforced; FinOps: who pays for EKS audit CloudWatch ingestion; Dana and Compliance: who does PCI Requirement 10 daily review.

---

## 2. Intake Analysis (all four scenarios)

Rubric applied as written. Deadline bump noted where used and only on a verified reference ID.

| Platform | Source | Region | Security Value | Effort | Suggested recommendation | Confidence | Blockers |
|---|---|---|---|---|---|---|---|
| Auth0 CIAM | Auth0 tenant logs, US (prod, test, dev) | US | High: customer identity, internet-facing, account takeover detection | Low: native EventBridge stream, JSON, 3 to 4 GB/day (5x spikes) | Onboard Now (prod first) | Value High, Effort Medium-High | AWS freeze 18 Dec to 5 Jan; landing account owner; Cloud Security KMS approval; Datadog stream coexistence; Privacy view on patient link ID in sapi events |
| Auth0 CIAM | Auth0 tenant logs, EU (`cust-prod-eu`) | EU | High | Medium: same pattern, but needs an EU landing account that may not exist | Onboard Now, conditional on EU landing path; otherwise Phase 2 | Value High, Effort Medium | EU DPO approval; EU landing account; must not land in `cdl-ingest-us` |
| Auth0 CIAM | Auth0 Actions custom logs | US, EU | Low: debug, no consistent user ID | High: code change in every Action, free text, full profiles logged | Deferred | High | None for intake |
| Corporate firewalls | Traffic logs | US, EU | High: edge, audit finding, detection | High: 280 GB/day US + 120 to 150 GB EU, collector performance test, both regions, cutover | Onboard Now via deadline bump (High x High = Phase 2, audit finding moves up), scoped to EU collectors and 12-month retention first; US re-route after cutover decision | Value High, Effort Medium | Freeze to 8 Jan and quarter-end freezes (late Mar, late Jun vs 30 Jun deadline); performance test; Splunk cutover decision; EU works council; finding ID |
| Corporate firewalls | Threat logs (URL, WildFire, file, data filtering) | US, EU | High | Medium: 35 GB/day, syslog, existing TA, URLs with personal data | Onboard Now | High | Current EU to Splunk US feed must be routed to EU lake; cutover; freeze |
| Corporate firewalls | System and config logs (firewalls + Panorama) | US, EU | High: admin changes on edge devices | Low: under 1 GB, Panorama syslog, not collected today | Onboard Now | High | Freeze |
| Corporate firewalls | GlobalProtect VPN logs | US, EU | High: remote access sign-ins | Low: 2 GB/day, syslog | Onboard Now | High | Freeze; EU gateways to EU lake |
| Corporate firewalls | Not submitted: User-ID, HIP, decryption, tunnel | US, EU | Low to Medium | Medium to High | Hold: CDL decides from the subtype catalogue | Low | None |
| VitaFlow / PumpLink | PumpLink Cloud admin audit log | US, EU | High: regulated system, PHI, 524B commitment, internet-facing | Medium-High: Kinesis stream exists, JSON, 1 to 10 GB; PHI masking; both regions; validated system | Onboard Now (deadline bump if Effort is High) | Value High, Effort Medium | Customer contract rights; QMS vs CR path; release freeze 1 Feb to 15 Mar; EU tenant routing; patient_id masking |
| VitaFlow / PumpLink | PumpLink AWS infrastructure logs | US, EU | High: cloud control plane | Low-Medium: native export on, CloudTrail in org trail already | Onboard Now; check org trail overlap first | Medium-High | Cloud Ops approval; org trail duplicate; EKS audit prod only |
| VitaFlow / PumpLink | Pump device security event log | US, EU | High: regulated device, commitment | Medium-High: already decoded to S3 by cloud, under 1 GB, but PHI mixed with infusion events; 30% of fleet (fw 2.4) has no log | Onboard Now via cloud S3 pickup, 3.x pumps only (deadline bump). No firmware change in scope | Value High, Effort Medium | Customer contract rights; PHI filtering; Quality assessment of cloud-side export; EU split; 2.4 gap needs a design change (9 to 18 months) |
| VitaFlow / PumpLink | Site gateway system log | Customer sites, US and EU | Medium: supports investigation | High: not uploaded, hospital firewalls, per-site approval, some contracts forbid new outbound | Deferred | High | Gateway software change; hospital approvals |
| Payments EKS | AWS CloudTrail (payments accounts) | US | High: cloud control plane, PCI Req 10 | Low: org trail exists, S3 + SQS, JSON, about 3 GB/day | Onboard Now by reading the existing CCoE copy, filtered to payments accounts | Medium-High | CCoE cross-account role and KMS grant; duplicate with Cloud Security index; freeze to 5 Jan |
| Payments EKS | EKS control plane audit logs | US | High: named by the QSA | Medium: audit log type off, needs enabling, about 25 GB/day, CloudWatch cost | Onboard Now | Medium-High | Freeze; FinOps cost owner; CCoE subscription; PCI change approval |
| Payments EKS | Payments application container logs | US | High: card environment, fraud, audit | High: 150 GB/day (3x peaks), mixed formats, no new DaemonSets in CDE, history of full PAN in logs | Phase 2; deadline bump held until PAN handling and CDL PCI scope are decided | Value High, Effort Medium | PAN masking point; CDL and Splunk PCI scope; DaemonSet approval; Datadog fork vs new agent |
| Payments EKS | VPC flow logs | US | Medium: investigations, correlation | Medium: native S3 Parquet, about 60 GB/day; partly in Security Lake | Phase 2; reuse Security Lake copy if possible | Medium | Network team; Security Lake duplicate; freeze |
| Payments EKS | AWS WAF logs | US | High: internet-facing checkout | Medium: full logging off, about 20 GB/day, header redaction needed | Onboard Now | Medium-High | Cookie and Authorization redaction before enabling; Cloud Security approval; freeze |

Outcome mix: 12 Onboard Now (2 by deadline bump, 1 conditional), 2 Phase 2, 2 Deferred, 1 Hold. Capacity, not the rubric, will be the real constraint in January; the rubric gives no tie-break between Onboard Now items (see v5 item 13).

---

## 3. Cross-cutting gaps (2 or more scenarios)

| # | Gap | Seen in | Fix |
|---|---|---|---|
| G1 | T3 asks owners to answer against "target settings pre-filled by CDL", which were never attached. Owners answered against their own idea of "on" | All 4 (Marcus, Anika, Luis, Priya S., Marcus Lee, Priya N.) | CDL builds a one-page target settings catalogue per category and attaches the relevant page to each Part 2. Until it exists, T3 says: "Answer for what is on today, and list anything you know is off" |
| G2 | EU source to US destination not flagged. Seen as a planned EU tenant to US account (Auth0), a live EU threat feed to Splunk US (Firewall), and unknown tenant routing (pumps) | Auth0, Firewall, Med device | Part 2 T1: add "Region where this source runs or its logs are held". CDL rule: if A8 includes EU, every source gets a residency check row in Intake Analysis (new column "Residency OK? Yes / No / Check"). Today's existing feeds count, not only planned ones |
| G3 | Existing feed found but no keep or replace decision is asked (Datadog, Splunk, Security Lake, Cloud Security index) | All 4 | T7 follow-on (conditional): "Should the existing feed keep running after CDL onboarding? Keep / Can be replaced / Not sure. Who owns it?" CDL policy decision on existing feeds (v3 decision 7) is still open and now affects 4 of 4 requests |
| G4 | Shared or org-level logs and transport owners have no place. CCoE org trail, Panorama collectors run with the Splunk team, Auth0 delivery via Cloud Platform, pump logs relayed by the cloud team | All 4 | T7 option: "Another team holds the central copy (name team and location)". Part 1 E: hint "Name the team that approves config. List any team that transports or holds a central copy in Notes". A transport owner answers only T4, T5, T10, T11 and one line on landing account and region; detail goes to onboarding |
| G5 | One category is not enough and X questions are thin. Identity SaaS needed X4 and X5; flow logs and WAF got X3; container app logs needed X1; gateway and GlobalProtect could not be placed; X3 and X7 pack 4 questions in one box | All 4 | Part 1 E: optional "Secondary category". Part 2 shows X for both. Always show X4 when A7 includes AWS, Azure, Google Cloud or SaaS. Category hints: cloud-native network logs (VPC flow, WAF, NSG) are Cloud service; appliances you build or ship are IoT or medical device; VPN gateways are Network with X5 as secondary |
| G6 | Collection point unclear: each device, manager or console, collector, cloud relay, or central copy | All 4 (Panorama vs collectors, gateway vs cloud, tenant vs stream, org trail vs account) | Part 2 T1b dropdown: "Collected from: each device or host / a manager or console / a log collector or forwarder / a vendor or management cloud that relays it / a central copy owned by another team" |
| G7 | Retention options do not fit real requirements. "At least 12 months" falls on the boundary; PCI needs 12 months with 3 months searchable; device service life; vendor retention (Auth0 30 days) | All 4 | C6 options: Less than 12 months / 12 months / More than 12 months up to 3 years / Over 3 years / Not sure. Add C6b (conditional): "How much must be quickly searchable? 30 days / 3 months / 12 months / Not sure". Hint: "PCI DSS: 12 months, 3 months searchable". CDL keeps a retention-by-regulation table |
| G8 | Environments asked per platform, but they differ per source and the unit is often an account, tenant, cluster or site, not an environment | Auth0, Med device, AWS | D1 hint: "Answer for the platform overall; technical owners confirm per source". T3 grid label: "Environment (or account, tenant, cluster or site group)". For field devices allow "Field (prod) / Lab or bench" |
| G9 | Regulated scope beyond data type is not asked: PCI CDE, customer-owned data (hospital as controller), employee monitoring in the EU | AWS (PCI), Med device (customer data), Firewall (EU works council) | B4a (conditional on Payment card data): "Is it in PCI DSS scope (cardholder data environment)? Could logs contain full card numbers or security codes?". B8 (conditional on Customers or patients): "Do you process any of this data on behalf of customers under contract (for example BAA or DPA)?". T9 prompt adds "card numbers, security codes, tokens, secrets". EU employee monitoring: CDL-side Privacy check, not a form question |
| G10 | "What happens next" assumes IT change requests and healthcare paperwork; requestors asked how it applies to SaaS settings, QMS design controls and PCI/QSA | Auth0, Med device, AWS | Add one line to point 5: "For SaaS settings, validated or regulated systems (QMS) and PCI systems, the CDL team agrees the matching approval path with your change, quality or compliance owner". CDL maps gates per system type |
| G11 | T4 and T5 miss common paths: relayed through gateway or management cloud, S3 with notifications, Firehose, CloudWatch Logs subscription; buffered delivery | Med device, AWS | T4 options: "Relayed by a gateway or management platform", "Cloud storage with notifications (S3 + SQS, Blob + Event Grid)", "Cloud log service subscription (CloudWatch Logs, Log Analytics)". T5 option: "Batched or buffered (delayed when offline)" |
| G12 | T8 top bucket too wide and peaks lost (280 vs 600 GB; 3x and 5x spikes) | Auth0, Firewall, AWS | T8 buckets add "100 to 500 GB / Over 500 GB". Optional free text "Peak factor, if known" |
| G13 | Stated times too low. Part 1 took 20 to 30 min (stated 15); Part 2 up to 20 min per source | All 4 | State "Part 1: about 20 to 30 minutes" and "Part 2: about 10 to 20 minutes per source". Retest after v5 cuts confusion |

Working as intended (no change): A5 optional data owner (blank in all 4, CDL resolves with Privacy); C4 "Pending, will send by" (used in 3 of 4); B3 clarifier (Firewall answered No quickly); T11 checkboxes (freeze dates captured in all 4).

---

## 4. Category-specific gaps

| Scenario | Gap | Fix |
|---|---|---|
| Auth0 (Identity SaaS) | Vendor retention per plan and backfill window not asked | X5 adds: "Region, plan and vendor retention per tenant" |
| Auth0 | Stream limits per tenant, auto-pause on failure, who monitors health | Onboarding (delivery health runbook) |
| Auth0 | Admin console sign-ins live in the workforce IdP | X5 adds: "Are admin sign-ins in this system or another IdP?" |
| Auth0 | Requestor could not size it; knows monthly active users | Part 1 E Notes hint: "A size you know helps: users, devices, hosts or sites" |
| Auth0 | Companion app login vs regulated device (B3) | B3 hint: "A login service used by a device's app is not itself the device" |
| Firewall | Log subtypes wanted (traffic, threat, URL, WildFire, User-ID, HIP, decryption, tunnel) | Target settings catalogue lists default subtypes; X3 asks "Which subtypes are off or unlicensed on some devices?" |
| Firewall | X3 packs devices, sites, rule logging; misses collection point and privacy carve-outs | Split X3: (a) devices and sites; (b) rule logging coverage; (c) existing privacy exclusions (e.g. Health and Finance URL categories). Collection point via T1b |
| Firewall | HA duplicates, session start vs end, syslog transport, format, NTP, existing TA | Onboarding |
| Firewall | B1 and B4 do not fit infrastructure that traffic passes through | B1 and B4 hint: "For network or security devices, answer for what passes through or is inspected" |
| Medical device | A7 has no option for customer-owned sites | A7 option: "Customer sites (for example hospitals)" |
| Medical device | Fraction of fleet able to log, by firmware | X7 split: (a) devices, sites and share of fleet that produces this log; (b) collection path; (c) regulatory approval and lead time for changes; (d) customer-site constraints (opt-outs, hospital IT approval) |
| Medical device | Security events mixed with clinical events (drives PHI filtering) | T9 hint: "Say if clinical or patient events share the same log" |
| Medical device | PSIRT has no D3 option | D3 option: "Product security or PSIRT" |
| Medical device | Clock sync, log integrity, who responds to device alerts and informs customers | Onboarding (clock, integrity); CDL and PSIRT runbook (alert ownership) |
| AWS / EKS | Accounts in scope and excluded (sandboxes); one environment has several accounts | X4: "Accounts in scope per environment, and any to exclude" |
| AWS / EKS | CloudTrail event scope (management, data events, Insights) and EKS log types and audit policy level | Target settings catalogue (CloudTrail management events all regions; EKS api, audit, authenticator) and X8 asks which are off |
| AWS / EKS | X8 "node logs" unclear; namespaces in scope | X8 reword: "Node logs (kubelet and OS journal): needed? Application containers: which namespaces or services?" |
| AWS / EKS | Fork from Datadog vs new agent; CDL preference unknown | CDL artifact: preferred collection pattern per category (Part 2 links to it) |
| AWS / EKS | Cloud-side cost owner (CloudWatch ingestion) | T11 option: "New cloud or vendor cost needed (who pays?)" |
| AWS / EKS | Who performs PCI Requirement 10 review | CDL-side follow-up when B4a = Yes; not a form question |

---

## 5. Where each fix belongs

| Fix | Form Part 1 (v5) | Part 2 core | Part 2 category (X) | Onboarding | CDL-side artifact or policy |
|---|---|---|---|---|---|
| G1 Target settings | | T3 fallback wording | | | Target settings catalogue per category (required, T3 relies on it) |
| G2 Residency | A8 kept | T1 region | | | Residency rule + Intake Analysis column; EU landing account decision |
| G3 Keep or replace existing feed | | T7 follow-on | | Cutover plan | Existing-feed policy (v3 decision 7) |
| G4 Central copy and transport owner | E hint | T7 option | | Landing account, KMS, DLQ, alarms | Who owns CDL ingest accounts |
| G5 Secondary category, X4 for cloud | E column | | Show rule, category hints | | |
| G6 Collection point | | T1b | | Collector placement | |
| G7 Retention | C6 options, C6b | | | | Retention-by-regulation table |
| G8 Environments per source | D1 hint | T3 label | | | |
| G9 PCI and customer-owned data | B4a, B8 | T9 prompt | | | EU employee monitoring check with Privacy; PCI scope decision for CDL and Splunk |
| G10 Approval paths | What happens next line | | | Gate mapping | Gate equivalents for SaaS, QMS, PCI |
| G11 Transport options | | T4, T5 options | | | |
| G12 Volume buckets | | T8 | | Measured volume in dev | |
| G13 Stated times | Header text | Header text | | | |
| Category items (section 4) | A7, B1/B4 hints, B3 hint, D3 option, E Notes hint | T9 hint, T11 option | X3, X4, X5, X7, X8 | Stream health, HA, syslog, NTP, clock, integrity | Preferred collection pattern per category; device alert runbook |

---

## 6. Proposed v5 change list

| Priority | Change | Where | Size |
|---|---|---|---|
| P1 | Build target settings catalogue (one page per category, 9 categories) and attach to Part 2; T3 fallback wording | CDL artifact + T3 | Artifact: about 1 day; form: wording |
| P1 | T1 adds region; residency check column and rule in Intake Analysis | T1, CDL | Wording + 1 internal column |
| P1 | T7: option "Another team holds the central copy" and conditional "Keep / Can be replaced / Not sure" | T7 | +1 conditional |
| P1 | B4a PCI scope (conditional) and T9 prompt for card data and secrets | B, T9 | +1 conditional |
| P1 | Secondary category column; show X4 for any cloud or SaaS source; category hints | E, X rules | +1 optional column |
| P1 | Fill "[to be confirmed]" placeholders (carried over from v3, still open) and add the approval-path line | What happens next | Wording |
| P2 | T1b collection point dropdown | Part 2 core | +1 |
| P2 | C6 options fixed, C6b searchable period (conditional) | C | +1 conditional |
| P2 | B8 customer-owned data (conditional) | B | +1 conditional |
| P2 | T4, T5, T8, T11 option additions | Part 2 core | Options only |
| P2 | Split X3 and X7; expand X4, X5; reword X8 | X | Same boxes, sharper prompts |
| P3 | Hints: A7 customer sites, B1/B4 infrastructure, B3 companion apps, D1, D3 PSIRT, E size proxy, T3 label, stated times | Various | Wording |
| P3 | Remove D2 (design documents): no test used it for scoring; ask in onboarding | D | -1 |
| P3 | Tie-break for many Onboard Now items (deadline first, then volume or capacity) | CDL rubric | Internal |

Expected length change:
- Part 1: 25 numbered questions to 27 (+3 conditional, -1 D2); required unconditional questions stay at 16 (D2 was optional). Section E: 7 to 8 columns (1 optional). A requestor without card data or customer data sees one fewer question than v4.
- Part 2 core: 11 to 12 (T1b), plus 1 conditional (T7 follow-on). X questions: same count, clearer prompts.
- Time: Part 1 expected 20 to 25 min (fewer guesses on C6, A3, categories); Part 2 about +1 minute per source, offset by less time lost on T3 and wrong X blocks.

---

## 7. Verdict

**v4 is an improvement over v3 for general use.** v3 was shaped by one database-heavy request; v4 handled identity SaaS, a 58-device network estate, a regulated device fleet and a PCI cloud workload without breaking. Security Value was scored with high confidence in all four, every submitted source got a recommendation, and the main blockers (freezes, PAN history, EU landing, regulated change lead times) surfaced at intake. The cost: requestor time up from 15 to 24 minutes on average and confidence down from about 80% to about 61%, because a general form asks requestors about things outside their own system. v4 was not retested on eHR; v5 should be, as a quick regression check.

**Not ready for January as it is. Build v5 first, but keep it small.** Three issues would hurt live reviews: T3 points to a catalogue that does not exist (every technical owner hit it), EU-to-US residency conflicts are caught only by chance, and nothing prompts the keep or replace decision for existing feeds, which came up in all four requests. The P1 list above fixes these with about 1 to 2 days of editing plus the target settings catalogue. P2 and P3 can follow after the first January meetings. The go-live conditions from v3 still apply: fill the "[to be confirmed]" placeholders and settle the existing-feed policy before the first review.
