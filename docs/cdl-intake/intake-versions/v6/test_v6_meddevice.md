# V6 Intake Form Test: Connected Medical Device Fleet

Simulated scenario (same facts as v4 and v5): "VitaFlow" networked infusion pump fleet plus "PumpLink Cloud" management platform. About 38,000 pumps at about 420 hospital and clinic customer sites (US: 27,500 pumps, 310 sites; EU: 10,500 pumps, 110 sites). Pumps send logs over hospital Wi-Fi to a company-supplied Linux site gateway, which uploads 15-minute batches to PumpLink Cloud on AWS (us-east-1, eu-central-1). Pumps are FDA Class II and EU MDR Class IIb; PumpLink Cloud is an accessory under the same design history file. About 30% of the fleet runs firmware 2.4, which has no security event log.

Roles: Requestor: Dana K., Product Security Lead. Platform owner: Luis M., Device Platform Engineering. Device owner: Priya S., Firmware Engineering Lead. Knowledge limits as in v4 and v5. Everyone skimmed, answered quickly and skipped optional questions unless obvious.

## Part 1

Filled in by Dana (Product Security).

### Section A
| # | Answer |
|---|---|
| A1 | VitaFlow infusion pump fleet and PumpLink Cloud |
| A2 | Networked infusion pumps delivering IV medication in hospitals, plus the cloud hospitals use to push drug libraries and firmware. Clinicians and patients rely on correct pump operation. |
| A3 | Mark T., VP Infusion Systems R&D, infusion-rd@company.com |
| A4 | AWS; Customer sites (for example hospitals); Devices in the field |
| A5 | Both US and EU |

### Section B
| # | Answer |
|---|---|
| B1 | Yes (portal and API are internet-facing; pumps and gateways on hospital networks) |
| B2 | Yes |
| B3 | Patient health data; Personal data; Credentials or secrets (device certificates) |
| B3a | Not shown |
| B3b | Yes (BAAs with US hospitals, DPAs with EU hospitals) |
| B4 | Yes (pumps returned for complaint investigation keep real infusion history and are tested in the lab) |

### Section C
| # | Answer |
|---|---|
| C1 | Threat alerts (main); Incident investigation; Compliance or audit evidence |
| C1a | Skipped (optional). Would have written: unauthorized firmware or drug library changes, repeated certificate failures per site. |
| C2 | Regulatory commitment |
| C2a | 2027-06-30, reference pending (FDA 524B postmarket monitoring plan, VitaFlow 3.0) |
| C3 | Not sure (CDL confirms with Legal). Gut feel is over 12 months. |
| C4 | Product security; Audit or compliance |

### Section D
| Source | Category | Product | Sensitive? | Technical owner | Notes |
|---|---|---|---|---|---|
| PumpLink Cloud admin audit log | Application | PumpLink Cloud 5.2, in-house, AWS EKS | Yes | Luis M., Device Platform Eng | Each hospital is a tenant |
| PumpLink AWS infrastructure logs | Cloud or SaaS | CloudTrail, EKS audit, ALB, WAF | Not sure | Luis M., Device Platform Eng | Corporate Cloud Security owns org trail |
| Pump device security event log | IoT or medical device | VitaFlow LVP 2.x and 3.x | Yes | Priya S., Firmware Eng | 38,000 pumps; relayed via gateway and PumpLink |
| Site gateway system log | IoT or medical device | VitaFlow Site Gateway, Yocto Linux | Not sure | Priya S., Firmware Eng | About 420 gateways; hospital IT controls firewalls |

Acknowledgement: [x] checked.

## Part 2

Each owner received the Target Settings row for the source's Category. CDL assigned no secondary rows (Luis and Priya did not see Container or Linux rows).

### Source 1: PumpLink Cloud admin audit log (Luis), Application row
| # | Answer |
|---|---|
| T1 | Both (us-east-1, eu-central-1) |
| T2 | PumpLink Cloud 5.2; audit store Aurora PostgreSQL 15 |
| T3 | Prod and Stage: Yes, except API token use Partly (per-call EHR integration use not logged). Test: Yes. Dev: Partly. |
| T4 | Event stream; Database table |
| T5 | A log collector (Kinesis) |
| T6 | Real time |
| T7 | Datadog, US region, ops only, 30 days. Keep it. |
| T8 | 1 to 10 GB |
| T9 | user_email, tenant ID, patient_id and drug_name in infusion history views |
| T10 | Regulated system (requalification); Change freeze (2027-02-01 to 2027-03-15) |
| T11 | Cloud Ops (Kinesis, IAM) |
| T12 | Skipped |
| X1 | Yes, user ID on every event. Reads of patient infusion history captured; reads of device config not. |

### Source 2: PumpLink AWS infrastructure logs (Luis), Cloud or SaaS row
| # | Answer |
|---|---|
| T1 | Both |
| T2 | CloudTrail, EKS 1.29, ALB, WAF v2 |
| T3 | Prod: CloudTrail Yes (org trail), GuardDuty Yes, VPC flow No. Non-prod: CloudTrail Yes, GuardDuty No. |
| T4 | Native cloud export; Cloud storage with notifications |
| T5 | A central copy held by another team (org trail); each account for ALB and WAF |
| T6 | Within an hour |
| T7 | Org trail in Corporate Cloud Security account. Not sure if it reaches Splunk. Continue: not my call. |
| T8 | 10 to 100 GB |
| T9 | Skipped |
| T10 | Another team must approve; Regulated system (requalification) |
| T11 | Corporate Cloud Security, Cloud Ops |
| T12 | EKS control plane: audit on in prod only (no Container row so I did not check the rest) |
| X4 | pl-prod-us, pl-prod-eu, pl-nonprod-us, pl-nonprod-eu; us-east-1, eu-central-1 |

### Source 3: Pump device security event log (Priya), IoT or medical device row
| # | Answer |
|---|---|
| T1 | Both |
| T2 | VitaFlow LVP firmware 2.4, 2.7, 3.1, 3.2 |
| T3 | No environments for pumps. By firmware: 3.x Yes (connectivity Partly); 2.7 Partly; 2.4 None. |
| T4 | Gateway or management platform |
| T5 | A vendor or management cloud (our PumpLink Cloud) |
| T6 | Batched or delayed (15-minute batches; up to 7 days if gateway offline) |
| T7 | No |
| T8 | Under 1 GB |
| T9 | Clinician badge ID, patient ID, drug name and rate; clinical events share this log |
| T10 | Regulated system (requalification); Licence or vendor support needed; Another team must approve |
| T11 | Device Platform Eng, Field Service, Quality and Regulatory (Design Change Board) |
| T12 | Skipped |
| X7 | 38,000 pumps, 420 sites; about 70% produce this log (2.4 produces none). Collecting from the cloud needs no device change; any firmware logging change is a design change, 9 to 18 months. |

### Source 4: Site gateway system log (Priya), IoT or medical device row
| # | Answer |
|---|---|
| T1 | Both |
| T2 | Gateway HW rev C, Yocto Linux 4.0, software 2.3 |
| T3 | Prod (field) only: connectivity and config changes logged locally, 3 days, never uploaded |
| T4 | Syslog (local only); Not sure |
| T5 | Each device or host |
| T6 | Not sure |
| T7 | No |
| T8 | Not sure |
| T9 | Skipped |
| T10 | Regulated system (requalification); Another team must approve |
| T11 | Field Service; each hospital's IT |
| T12 | Upload needs a gateway software change through design controls, about 6 to 9 months |
| X7 | About 420 gateways, all produce the log, none upload it. Software change through design controls; hospital IT approval per site. |

## Feedback

### Requestor (Dana, Product Security Lead)
- Time: 12 minutes (v5: 22). Confidence: about 80% (v5: about 75%).
- Overwhelm: 2. Short and plain, only C3 and B3b made me stop.
- Confusing: A3 assumes I know the business owner; I am Product Security, not the estate owner. A5 "whose data" is muddy when hospitals are the controllers. "DPA" in step 5 still reads like our hospital DPAs.
- Missing: B3b asks only whether contracts exist, not whether they allow security monitoring or require notice to hospitals; who responds to an alert on a hospital's device; US PSIRT access to EU data. C1a being optional means my real use cases were lost.
- Liked: retention "Not sure, CDL confirms with Legal" removed a guess; dropping classification and request type saved time.

### Platform owner (Luis, Device Platform Engineering)
- Time: 14 minutes for 2 sources (v5: 20). Confidence: about 75% (v5: about 85%).
- Overwhelm: 2. Fast and clear, but I worried I was missing the Kubernetes part.
- Confusing: no secondary Container row arrived, so EKS control plane gaps (api, authenticator, non-prod) were not checked against a target; I only noted one in T12. T7 "should it continue" for the org trail is not mine to answer.
- Missing: log format question was dropped (JSON vs vendor matters for effort); whether every event carries the hospital tenant and EU tenants stay in eu-central-1; X1 should cover reads of device configuration.
- Liked: T5 and T6 options matched; T10 "Regulated system (requalification)" is spot on.

### Device owner (Priya, Firmware Engineering Lead)
- Time: 20 minutes for 2 sources (v5: 30). Confidence: about 65% (v5: about 70%).
- Overwhelm: 3. Each question is easy, but X7 packs four asks into one box and T3 does not fit devices.
- Confusing: T3 says "per environment"; pumps have firmware groups, not environments. Gateway got only the IoT row, not Linux, so auth log, sudo and auditd gaps went unrecorded. X7 "what approval do changes need" mixes cloud-side collection (none) with firmware change (design control) unless I spell both out.
- Unanswerable: T6 and T8 for the gateway (no upload exists); T4 depends on hospital firewalls.
- Missing: an explicit "can this be collected without changing the device?" prompt; clock sync and log integrity; buffer overflow loss; hospital opt-outs from PumpLink (v5 X7d captured this, v6 lost it).
- Liked: fewer questions, and the "only the X question for your category" rule kept it short.

### Overall
v6 is clearly lighter: about 46 minutes total vs 72 in v5, overwhelm 2 to 3. Regressions for this scenario: (1) no secondary category rows, so Container and Linux gaps were missed; (2) X7 collapsed four sub-questions, losing hospital opt-outs and blurring cloud vs firmware approval; (3) log format dropped; (4) T3 still says environment only. Still open from v5: contract rights for customer data, alert response ownership on customer devices, US access to EU data, and teams holding central copies (org trail) not receiving Part 2.
