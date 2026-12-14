# V4 Intake Form Test: Connected Medical Device Fleet

Simulated scenario: "VitaFlow" networked infusion pump fleet plus the "PumpLink Cloud" device management platform. About 38,000 pumps at about 420 hospital and clinic customer sites (US: 27,500 pumps, 310 sites; EU: 10,500 pumps, 110 sites in DE, FR, NL, IT, ES). Pumps send logs over hospital Wi-Fi to a site gateway (a company-supplied Linux appliance installed at the customer's site). The gateway batches the logs and uploads them every 15 minutes to PumpLink Cloud on AWS (us-east-1 for US customers, eu-central-1 for EU customers). Pumps are FDA Class II and EU MDR Class IIb. PumpLink Cloud is part of the regulated system (an accessory under the same design history file).

Roles: Requestor: Dana K., Product Security Lead. Platform owner: Luis M., Device Platform Engineering. Device owner: Priya S., Firmware Engineering Lead.

## Part 1

Filled in by the requestor (Dana, Product Security).

### Section A
| # | Answer |
|---|---|
| A1 | VitaFlow infusion pump fleet and PumpLink Cloud management platform. Note: we list them as one estate because they ship as one regulated product, but different teams own them. |
| A2 | Networked large-volume infusion pumps used in hospitals to deliver IV medication, plus the cloud platform that hospitals use to push drug libraries and firmware and to view pump status. Clinicians and patients rely on correct pump operation. |
| A3 | New platform or estate |
| A4 | Mark T., VP Infusion Systems R&D, infusion-rd@company.com |
| A5 | Left blank. Note: the hospitals probably own the patient data in device logs (we act as processor under customer DPAs and BAAs), and I don't know who on our side can approve its use for security monitoring. |
| A6 | Me (Dana K., Product Security), plus the Product PSIRT mailbox |
| A7 | AWS; On devices in the field; Office, plant, lab or clinical site (the gateways sit at customer hospitals, not our sites. None of the options fits exactly) |
| A8 | Both US and EU |

### Section B
| # | Answer |
|---|---|
| B1 | Customers or patients (hospital biomed and pharmacy admins use the cloud; clinicians use the pumps); Other systems or devices only (EHR integration); Employees (field service) |
| B2 | Yes (PumpLink Cloud portal and API are internet-facing; the pumps and gateways are on hospital networks) |
| B3 | Yes |
| B4 | Patient health data (PHI); Personal data (PII); Credentials or secrets (device certificates) |
| B5 | Highly Restricted |
| B6 | My judgement using the guide |
| B7 | Not sure. The cloud test environments use synthetic data, but pumps returned for complaint investigation keep real patient infusion history in their logs. |

### Section C
| # | Answer |
|---|---|
| C1 | Alerts on threats (main); Investigating incidents; Compliance or audit evidence |
| C2 | Regulatory commitment |
| C3 | 2027-06-30 |
| C4 | Pending, will send by 2027-01-15 (postmarket cybersecurity monitoring plan in the FDA premarket submission for VitaFlow 3.0, which falls under section 524B) |
| C5 | Regulatory Affairs (Sam R.). We committed to continuous monitoring of fielded devices and the cloud for security events, with evidence to support vulnerability handling. |
| C6 | Not sure (my guess: over 3 years, since the device service life is 10 years) |
| C7 | Not sure |

### Section D
| # | Answer |
|---|---|
| D1 | Dev; Test or QA; Stage or pre-prod; Prod. Note: these environments are for the cloud only. The pumps exist only in Prod (the field), plus about 60 bench units in the verification lab. |
| D2 | Yes (system architecture and the threat model are in the design history file, under controlled access) |
| D3 | Other: Product Security / PSIRT. Also SOC. Not sure about others. |

### Section E
| Source | Category | Product | Records | Personal data? | Tech owner | Notes |
|---|---|---|---|---|---|---|
| PumpLink Cloud admin audit log | Application | PumpLink Cloud v5.2 (in-house, AWS EKS) | Sign-ins; Who viewed or changed records; Admin and config changes | Yes | Luis M., Device Platform Eng | Each hospital is a separate tenant |
| PumpLink AWS infrastructure logs | Cloud service or SaaS | AWS CloudTrail, EKS audit, ALB/WAF | Cloud API activity; DNS or web requests; Admin changes | Not sure | Luis M., Device Platform Eng; Cloud Ops runs AWS day to day | Separate US and EU accounts |
| Pump device security event log | IoT or medical device | VitaFlow LVP 2.x and 3.x firmware | Sign-ins; Admin and config changes; Process, file or device activity; Not sure | Yes | Priya S., Firmware Eng | Uploaded through the gateway and the cloud |
| Site gateway system log | IoT or medical device (not sure: it could also be OS or server) | VitaFlow Site Gateway, Yocto Linux | Network traffic or connections; Performance and health; Not sure | Not sure | Priya S., Firmware Eng; Field Service installs them | Located at customer sites |

Acknowledgement: [x] checked. Note: I'm not sure the CR step applies to us, because our device changes go through design controls in the QMS, not through IT change management.

## Part 2

### Source 1: PumpLink Cloud admin audit log (Luis, Platform)
| # | Answer |
|---|---|
| T1 | PumpLink Cloud admin audit log, Application, PumpLink Cloud audit service |
| T2 | PumpLink Cloud 5.2, in-house; audit service writes to Aurora PostgreSQL 15 |
| T3 | Prod: Yes; Stage: Yes; Test: Yes; Dev: Partly. I didn't see any pre-filled target settings. |
| T4 | Database table; Event stream (audit events are also published to Kinesis) |
| T5 | Real time |
| T6 | JSON |
| T7 | Another tool: Datadog (ops only, 30 days) |
| T8 | 1 to 10 GB (US and EU combined) |
| T9 | user_email, hospital tenant ID, source IP, patient_id and drug_name in "view infusion history" events, free-text notes on drug library changes |
| T10 | Cloud Ops (Kinesis and IAM), DBA |
| T11 | Validated or regulated system (changes need requalification); Change freeze (release freeze 2027-02-01 to 2027-03-15 for VitaFlow 3.0) |
| X1 | Yes, user ID and tenant ID are on every event. Reads of patient infusion history are logged. Reads of device status are not. |

### Source 2: PumpLink AWS infrastructure logs (Luis, Platform)
| # | Answer |
|---|---|
| T1 | PumpLink AWS infrastructure logs, Cloud service, AWS accounts pl-prod-us, pl-prod-eu, plus non-prod accounts |
| T2 | AWS CloudTrail, EKS 1.29 control plane audit, ALB access logs, AWS WAF |
| T3 | Prod: Yes (CloudTrail and WAF); EKS audit: Prod only; Non-prod: CloudTrail only |
| T4 | Native cloud export |
| T5 | Within an hour |
| T6 | JSON |
| T7 | Partly: CloudTrail goes to the corporate org trail (I'm not sure whether that reaches Splunk) |
| T8 | 10 to 100 GB (mostly ALB and WAF) |
| T9 | Client IP of hospital users, IAM user names, URL query strings (may contain a device serial number) |
| T10 | Cloud Ops, Corporate Cloud Security (org trail owner) |
| T11 | Another team must approve: Cloud Ops |
| X4 | Four accounts, regions us-east-1 and eu-central-1. CloudTrail export is already on; EKS audit is on in prod only. |
| X8 | (Answered because EKS is involved.) Control plane audit only; container logs are covered by Source 1. |

### Source 3: Pump device security event log (Priya, Firmware)
| # | Answer |
|---|---|
| T1 | Pump device security event log, IoT or medical device, collected from pumps through the site gateway into PumpLink Cloud |
| T2 | VitaFlow LVP models 2.x (firmware 2.4, 2.7) and 3.x (firmware 3.1, 3.2). About 30% of the fleet is on 2.4, which has no security event log. |
| T3 | Prod (field): Partly (only 3.x pumps have it); Lab bench units: Yes; Dev: not applicable |
| T4 | Not sure. The logs reach us as files in S3 after the cloud decodes them. Nearest options: Files on a server or Vendor console. "Via gateway or management cloud" is not an option. |
| T5 | Within an hour usually (15-minute batches). If a gateway is offline, a pump buffers up to 7 days. |
| T6 | Vendor format (binary, decoded to JSON by the cloud) |
| T7 | No (the logs only go to PumpLink Cloud for service use) |
| T8 | Under 1 GB |
| T9 | Clinician badge ID, patient ID (if barcode scanned), drug name and rate in the infusion events mixed into the same log, device serial number |
| T10 | Device Platform Eng (cloud decode), Field Service (gateways), Quality/Regulatory |
| T11 | Validated or regulated system: any change to firmware logging is a design change and needs verification, a regulatory assessment and possibly an FDA filing (9 to 18 months). Vendor support needed: the pump's Wi-Fi module comes from a supplier. |
| X7 | About 38,000 pumps at about 420 customer sites (US and EU). Logs come from the pumps but are relayed by the gateway and the cloud. Yes, the pumps are regulated, and changes need Quality and Regulatory approval. |

### Source 4: Site gateway system log (Priya, Firmware)
| # | Answer |
|---|---|
| T1 | Site gateway system log, IoT or medical device (or maybe OS or server), from about 420 gateways |
| T2 | VitaFlow Site Gateway HW rev C, Yocto Linux 4.0, gateway software 2.3 |
| T3 | Prod: Yes, kept locally for 3 days only; not uploaded today |
| T4 | Syslog (local only); Not sure what is possible remotely, because hospital firewalls allow only HTTPS outbound to PumpLink |
| T5 | Not sure |
| T6 | Syslog text |
| T7 | No |
| T8 | Not sure |
| T9 | Hospital internal IPs and hostnames; no patient data that I know of |
| T10 | Field Service; hospital IT at each site (firewall rules) |
| T11 | Validated or regulated system; Another team must approve: each customer hospital |
| X7 | 420 gateways, one or two per site. Logs come from the gateway itself. Regulated as part of the system. Some customers' contracts forbid added outbound traffic. |

## Feedback

### Requestor (Dana, Product Security Lead)
- Time: 30 minutes (more than the 15 stated). Confidence: 60%.
- Confusing: A7 has no option for customer-owned sites (hospitals); "clinical site" reads as our own sites. B1 lumps hospital staff and patients together. B3's "receiving data does not count" made me hesitate, because our cloud is regulated as part of the device. D1 is asked once for the whole estate, but the cloud has 4 environments and the pumps have only prod plus lab bench units, so this needs to be asked per source. The C6/C7 options don't fit device service life. The CR step in "What happens next" doesn't match QMS design controls.
- Unanswerable for me: A5 (the data owner is really the hospital customers), B5/B6, C6, and the gateway category.
- Irrelevant: nothing fully irrelevant. Fraud monitoring and payment card options are just noise.
- Missing:
  - Do customer contracts (BAA, DPA, MSA) allow the use of device data for security monitoring, and must customers be notified?
  - Which regulatory frameworks apply (FDA 524B postmarket plan, EU MDR vigilance, IEC 81001-5-1)?
  - Do PSIRT or Product Security need access (D3 has no option for this)?
  - Who responds to an alert on a customer's device, and is the customer informed?
  - Is there a device-to-customer-site asset inventory for enrichment?
  - Non-EU European customers (UK, CH)?
  - Are there legacy devices without logging?
- Category fit: "IoT or medical device" fits the pumps. Whether a gateway counts as IoT or as OS or server is unclear.

### Platform owner (Luis, Device Platform Engineering)
- Time: 25 minutes for 2 sources. Confidence: 80%.
- Confusing: T3 refers to "pre-filled target settings" that I didn't see. For Source 2, which spans categories, I couldn't tell whether to answer X4 only or X8 as well. T7: I don't know whether the corporate org trail reaches Splunk.
- Irrelevant: none.
- Missing:
  - Multi-tenant design: is every event tagged with the hospital tenant, and can EU tenants be routed to the EU lake?
  - Do non-prod accounts contain customer data?
  - Is the source part of the regulated design (this changes CR versus QMS)?
  - Are existing ops tools such as Datadog duplicating the feed?
- Category fit: Application with X1 fit well. X1 should also ask about reads of device configuration.

### Device owner (Priya, Firmware Engineering Lead)
- Time: 40 minutes, including a check with Platform and Quality. Confidence: 50%.
- Confusing: T3's per-environment framing is meaningless for field devices. T4 has no "relayed by gateway or management cloud" option. T5 doesn't cover buffered or offline delivery. T2 needs a field for the firmware version distribution, not a single version.
- Unanswerable: T8 for the gateways; T4 for the gateways (it depends on hospital firewalls).
- Irrelevant: T10's examples (DBA, network team) don't fit; T6's options mostly don't apply.
- Missing:
  - Fraction of the fleet capable of logging, by firmware version.
  - Clock sync and time accuracy on the devices.
  - Log integrity or signing.
  - Whether security events are mixed with clinical (infusion) events in the same log, which drives PHI filtering.
  - Lead time for a regulated design change (T11 captures this only as a checkbox).
  - Customer opt-outs from cloud connectivity.
  - Whether hospital IT must approve changes at each site.
- Category fit: X7 fits but packs 4 questions into one box. Split it into: device count and sites; collection path; regulatory approval and lead time; customer-site constraints.

### Overall
The form works for the cloud half. It strains on the field-device half: environments, transport, lead times and customer data ownership. Biggest gaps:
1. An estate-level question on customer data rights (hospital as controller).
2. A per-source environments question.
3. A regulated-change path in "What happens next" (QMS design change instead of CR).
4. A PSIRT or product security option in D3.
