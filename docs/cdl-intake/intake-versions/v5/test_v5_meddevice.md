# V5 Intake Form Test: Connected Medical Device Fleet

Simulated scenario (same facts as v4): "VitaFlow" networked infusion pump fleet plus the "PumpLink Cloud" management platform. About 38,000 pumps at about 420 hospital and clinic customer sites (US: 27,500 pumps, 310 sites; EU: 10,500 pumps, 110 sites in DE, FR, NL, IT, ES). Pumps send logs over hospital Wi-Fi to a company-supplied Linux site gateway at each customer site, which uploads 15-minute batches to PumpLink Cloud on AWS (us-east-1 for US, eu-central-1 for EU). Pumps are FDA Class II and EU MDR Class IIb; PumpLink Cloud is an accessory under the same design history file. About 30% of the fleet runs firmware 2.4, which has no security event log.

Roles: Requestor: Dana K., Product Security Lead. Platform owner: Luis M., Device Platform Engineering. Device owner: Priya S., Firmware Engineering Lead. Knowledge limits as in v4: Dana does not know retention rules or who can approve use of hospital data; Luis does not know whether the corporate org trail reaches Splunk; Priya cannot size gateway logs or predict what hospital firewalls allow.

## Part 1

Filled in by the requestor (Dana, Product Security).

### Section A
| # | Answer |
|---|---|
| A1 | VitaFlow infusion pump fleet and PumpLink Cloud. One estate because they ship as one regulated product; cloud and devices have different owning teams (see Section E). |
| A2 | Networked large-volume infusion pumps that deliver IV medication in hospitals, plus the cloud platform hospitals use to push drug libraries and firmware and view pump status. Clinicians and patients rely on correct pump operation. |
| A3 | New platform or estate |
| A4 | Mark T., VP Infusion Systems R&D, infusion-rd@company.com |
| A5 | Left blank. Note: hospitals likely control the patient data in device logs (we are processor under their BAAs and DPAs). |
| A6 | Dana K., Product Security, plus the Product PSIRT mailbox |
| A7 | AWS; Customer sites (for example hospitals); On devices in the field; Office, plant, lab or clinical site (verification lab bench units only) |
| A8 | Both US and EU |

### Section B
| # | Answer |
|---|---|
| B1 | Customers or patients (hospital biomed and pharmacy admins use the cloud, clinicians use the pumps); Employees (field service); Other systems or devices only (EHR integration) |
| B2 | Yes (PumpLink portal and API are internet-facing; pumps and gateways sit on hospital networks) |
| B3 | Yes (pumps are the device; PumpLink Cloud is a regulated accessory, not just a receiver of data) |
| B4 | Patient health data (PHI); Personal data (PII); Credentials or secrets (device certificates) |
| B5 | Not shown (no payment card data) |
| B6 | Yes (BAAs with US hospitals, DPAs with EU hospitals) |
| B7 | Highly Restricted |
| B8 | My judgement using the guide |
| B9 | Yes. Cloud non-prod uses synthetic data, but pumps returned for complaint investigation keep real patient infusion history and are tested in the lab. |

### Section C
| # | Answer |
|---|---|
| C1 | Alerts on threats (main); Investigating incidents; Compliance or audit evidence |
| C2 | Alert on unauthorized firmware or drug library changes; alert on repeated device certificate failures at a site; evidence of postmarket monitoring for FDA and MDR. |
| C3 | Regulatory commitment |
| C4 | 2027-06-30 |
| C5 | Pending, will send by 2027-01-15 (postmarket cybersecurity monitoring plan in the VitaFlow 3.0 FDA premarket submission, section 524B) |
| C6 | Regulatory Affairs (Sam R.). Requires continuous monitoring of fielded devices and the cloud for security events, with evidence supporting vulnerability handling. |
| C7 | Over 3 years |
| C8 | Not sure |
| C9 | My own estimate (device service life is 10 years; Regulatory Affairs has not confirmed) |

### Section D
| # | Answer |
|---|---|
| D1 | Dev; Test or QA; Stage or pre-prod; Prod; Field devices; Lab or bench. Note: Dev to Prod are cloud only; pumps and gateways exist only in the field plus about 60 lab bench units. |
| D2 | Product security or PSIRT; Audit or compliance (Regulatory Affairs). Note: no option for "SOC plus others", so SOC is implied. |
| D3 | Yes (PSIRT dashboards per firmware version and per site) |

### Section E
| Source | Category | Secondary | Product | Records | Personal data? | Tech owner | Notes |
|---|---|---|---|---|---|---|---|
| PumpLink Cloud admin audit log | Application | Container or Kubernetes | PumpLink Cloud 5.2, in-house, on AWS EKS | Sign-ins; Who viewed or changed records; Admin and configuration changes | Yes | Luis M., Device Platform Eng | Each hospital is a tenant; US and EU stacks |
| PumpLink AWS infrastructure logs | Cloud service or SaaS | Container or Kubernetes | AWS CloudTrail, EKS 1.29 audit, ALB, AWS WAF | Cloud API activity; DNS or web requests; Admin and configuration changes | Not sure | Luis M., Device Platform Eng | Cloud Ops runs AWS; Corporate Cloud Security owns the org trail copy; 4 accounts |
| Pump device security event log | IoT or medical device | | VitaFlow LVP 2.x and 3.x firmware | Sign-ins; Admin and configuration changes; Security alerts; Not sure | Yes | Priya S., Firmware Eng | 38,000 pumps, 420 sites; relayed by gateway and PumpLink Cloud; design changes approved by the Design Change Board (Quality) |
| Site gateway system log | IoT or medical device | Operating system or server | VitaFlow Site Gateway, Yocto Linux | Network traffic or connections; Sign-ins; Performance and health; Not sure | Not sure | Priya S., Firmware Eng | About 420 gateways at customer sites; Field Service installs; hospital IT controls firewalls |

Acknowledgement: [x] checked. Note: glad to see the quality design controls path. Unclear whether "DPA" in step 5 means an internal CDL agreement or our hospital DPAs.

## Part 2

### Source 1: PumpLink Cloud admin audit log (Luis, Platform)
Target settings received: Application row, plus Container or Kubernetes row (secondary).

| # | Answer |
|---|---|
| T1 | PumpLink Cloud admin audit log, Application (secondary Container). Runs in AWS us-east-1 (US tenants) and eu-central-1 (EU tenants). |
| T1b | A log collector or forwarder (audit service publishes to Kinesis) |
| T2 | PumpLink Cloud 5.2, in-house; audit service writes to Aurora PostgreSQL 15 |
| T3 | Against the Application row. Prod and Stage: sign-ins, sign-outs, role changes, admin actions, reads of infusion history, export of reports: Yes. API token use: Partly (token issue and revoke logged, per-call use by EHR integrations not logged). Test: same as Prod. Dev: Partly (no exports logged). Every event has user ID, UTC timestamp, source IP and outcome. |
| T4 | Event stream (Kinesis); Database table |
| T5 | Real time |
| T6 | JSON |
| T7 | Another tool: Datadog (ops only, 30 days) |
| T7b | Keep running (Device Platform Eng owns it, ops use only) |
| T8 | 1 to 10 GB (US and EU combined) |
| T9 | user_email, tenant ID, source IP; patient_id and drug_name in "view infusion history" events; free text on drug library changes. No clinical events in this log otherwise. |
| T10 | Cloud Ops (Kinesis, IAM), DBA |
| T11 | Validated or regulated system (changes need requalification); Change freeze (2027-02-01 to 2027-03-15, VitaFlow 3.0 release) |
| X1 | Yes, user ID and tenant ID on every event. Reads of patient infusion history are captured; reads of device configuration and status are not. |
| X4 | Accounts pl-prod-us, pl-prod-eu, pl-nonprod-us, pl-nonprod-eu. Regions us-east-1, eu-central-1. Exclude developer sandboxes. Native export: not applicable to this application log (see Source 2). |
| X8 | Clusters pl-prod-us, pl-prod-eu. Namespaces: audit-svc only. Node logs not needed for this source. Control plane covered in Source 2. |

### Source 2: PumpLink AWS infrastructure logs (Luis, Platform)
Target settings received: Cloud service or SaaS row, plus Container or Kubernetes row.

| # | Answer |
|---|---|
| T1 | PumpLink AWS infrastructure logs, Cloud service (secondary Container). Four accounts in us-east-1 and eu-central-1. |
| T1b | A central copy owned by another team (CloudTrail org trail); otherwise each account (ALB, WAF, EKS) |
| T2 | AWS CloudTrail, EKS 1.29, ALB access logs, AWS WAF v2 |
| T3 | Against the Cloud row: CloudTrail management events, all regions: Yes in all 4 accounts (org trail). GuardDuty: Yes in prod, findings go to Corporate Cloud Security's delegated admin account. VPC flow logs: No (catalogue says "where agreed"; not agreed). Against the Container row: Prod: audit Yes, api and authenticator No. Non-prod: all control plane logs No. |
| T4 | Native cloud export; Cloud storage with notifications (ALB and WAF to S3) |
| T5 | Within an hour |
| T6 | JSON |
| T7 | Another team holds the central copy (Corporate Cloud Security, org trail in the security account); Partly (only CloudTrail). Not sure whether it reaches Splunk. |
| T7b | Not sure (owned by Corporate Cloud Security) |
| T8 | 10 to 100 GB (mostly ALB and WAF; about 2x during firmware rollout weeks) |
| T9 | Hospital user client IPs, IAM user names, URL query strings that may include device serial numbers |
| T10 | Cloud Ops; Corporate Cloud Security (org trail and GuardDuty owner) |
| T11 | Another team must approve: Cloud Ops; Validated or regulated system (EKS logging changes in prod need a requalification assessment) |
| X4 | As Source 1. CloudTrail export on through the org trail; EKS audit on in prod only; WAF logging on in prod only. |
| X8 | Clusters pl-prod-us, pl-prod-eu, pl-nonprod-us, pl-nonprod-eu. Off vs target: api and authenticator in prod; everything in non-prod. Node logs: not needed. Application namespaces: see Source 1. |

### Source 3: Pump device security event log (Priya, Firmware)
Target settings received: IoT or medical device row.

| # | Answer |
|---|---|
| T1 | Pump device security event log, IoT or medical device. Devices at customer sites in US and EU; logs held in PumpLink Cloud, us-east-1 and eu-central-1. |
| T1b | A vendor or management cloud that relays it (our own PumpLink Cloud) |
| T2 | VitaFlow LVP 2.x (firmware 2.4, 2.7) and 3.x (firmware 3.1, 3.2). See X7a for the distribution. |
| T3 | Answered per firmware group, not environment. 3.1 and 3.2: device authentication Yes; configuration and firmware changes Yes; security events Yes; connectivity changes Partly (Wi-Fi association logged, network settings changes not). 2.7: authentication and firmware changes only. 2.4: No security log. Lab bench units: same as their firmware. Management platform admin actions: see Source 1. |
| T4 | Relayed by a gateway or management platform (decoded to JSON files in S3 by PumpLink Cloud) |
| T5 | Batched or buffered (15-minute gateway batches; pumps buffer up to 7 days when the gateway is offline) |
| T6 | Vendor format (binary, decoded to JSON) |
| T7 | No (service use in PumpLink Cloud only) |
| T8 | Under 1 GB |
| T9 | Clinician badge ID, patient ID (if barcode scanned), drug name and rate, device serial. Yes, clinical infusion events share the same log as security events. |
| T10 | Device Platform Eng (cloud decode and S3 export), Field Service (gateways), Quality and Regulatory |
| T11 | Validated or regulated system (changes need requalification); Vendor support or licence needed (Wi-Fi module supplier); Another team must approve: Design Change Board |
| X7a | About 38,000 pumps at about 420 sites (US 27,500 at 310; EU 10,500 at 110). Share producing this log: about 70% (3.x about 55%, 2.7 about 15% with partial events); 2.4 about 30% produce none. |
| X7b | Through the site gateway and PumpLink Cloud; never directly from the pump. |
| X7c | Yes: FDA Class II, EU MDR Class IIb. Collecting from the cloud needs no device change. Any firmware logging change is a design change: verification, regulatory assessment, possibly an FDA filing, 9 to 18 months. |
| X7d | Some hospitals restrict cloud connectivity or added outbound traffic; a few have opted out of PumpLink entirely, so their pumps send nothing. Hospital IT approval is needed for any network change at a site. |

### Source 4: Site gateway system log (Priya, Firmware)
Target settings received: IoT or medical device row, plus Operating system or server row (Linux).

| # | Answer |
|---|---|
| T1 | Site gateway system log, IoT or medical device (secondary OS or server). About 420 gateways at US and EU customer sites; logs stay on each gateway today. |
| T1b | Each device or host |
| T2 | VitaFlow Site Gateway HW rev C, Yocto Linux 4.0, gateway software 2.3 |
| T3 | Against the Linux row: authentication log Yes; sudo use Yes; auditd No (not in the image). Against the IoT row: connectivity changes Yes; configuration and firmware changes Yes (local). All kept locally for 3 days only, not uploaded. |
| T4 | Syslog (local only). Remote options depend on hospital firewalls (HTTPS outbound to PumpLink only); uploading through PumpLink would be a gateway software change. |
| T5 | Not sure |
| T6 | Syslog text |
| T7 | No |
| T8 | Not sure |
| T9 | Hospital internal IPs and hostnames, service technician user names. No patient data that I know of. |
| T10 | Field Service; Device Platform Eng (if relayed through PumpLink); hospital IT at each site |
| T11 | Validated or regulated system; Another team must approve: each customer hospital and the Design Change Board |
| X2 | About 420 hosts, prod only (plus about 10 in the lab). Yocto Linux 4.0. |
| X7a | About 420 gateways, one or two per site. All produce the log; none upload it. |
| X7b | From the gateway itself; no gateway or management path exists for its own logs today. |
| X7c | Regulated as part of the system. Upload of gateway logs requires a gateway software change through design controls, about 6 to 9 months (no FDA filing expected). |
| X7d | Some customer contracts forbid added outbound traffic; hospital IT approval needed per site. |

## Feedback

### Requestor (Dana, Product Security Lead)
- Time: 22 minutes (v4: 30). Confidence: about 75% (v4: about 60%).
- Fixed since v4: A7 now has "Customer sites"; D1 has Field devices and Lab or bench; D2 has PSIRT; B6 asks about BAAs and DPAs; the category hint settled the gateway as IoT with OS as secondary; "What happens next" now names the quality design controls path, so the CR note is gone.
- Confusing: B3's "receiving data does not count" still makes me pause for a cloud that is a regulated accessory (an example for accessories would help). "Technical owner: the team that approves configuration changes" points to the Design Change Board for pumps, which owns no logs; I named Firmware. "DPA" in step 5 is ambiguous next to customer DPAs. The form assumes the requestor owns the estate; I am Product Security.
- Unanswerable: A5 (customer is controller); C8 and C9 (retention not set by anyone yet).
- Unnecessary: B5 and fraud options (skipped, low cost).
- Missing: whether customer contracts permit use of device data for security monitoring and whether customers must be notified (B6 only asks if contracts exist); who responds to an alert on a customer's device and informs the hospital; a device to site asset inventory for enrichment; US access (PSIRT, SOC) to EU-lake data.
- Fit: field devices fit now; customer-owned data partly (existence of contracts captured, rights not); regulated path fits.

### Platform owner (Luis, Device Platform Engineering)
- Time: 20 minutes for 2 sources (v4: 25). Confidence: about 85% (v4: about 80%).
- Catalogue: helped most. T3 is now concrete and surfaced three real gaps (per-call API token use, EKS api and authenticator logs, non-prod control plane). The Cloud row's "VPC flow logs where agreed" left me unsure who agrees.
- Fixed since v4: X4 and X8 rules are clear; T7b handles Datadog; T1 region field helps.
- Confusing: answering X4 for Source 1 duplicated Source 2. Secondary category Container on Source 1 triggered X8 for one namespace.
- Unanswerable: T7 and T7b for the org trail (Corporate Cloud Security owns it but did not get a Part 2, since only the named technical owner does).
- Missing: is every event tagged with the hospital tenant, and are EU tenants guaranteed to stay in eu-central-1; X1 should ask about reads of device configuration, not only sensitive records; a direct "is this source part of the regulated design" question (T11 checkbox only).
- Fit: regulated approval path now fits; customer data fits through T9.

### Device owner (Priya, Firmware Engineering Lead)
- Time: 30 minutes, including a check with Quality on lead times (v4: 40). Confidence: about 70% (v4: about 50%).
- Fixed since v4: T1b and T4 have a relay option; T5 has batched or buffered; X7 split into a to d; X7a asks for fleet share by firmware; T9 asks whether clinical events share the log; X7d covers opt-outs and hospital IT.
- Catalogue: helped for pumps; I answered T3 per firmware group, since environments do not apply (suggest "or firmware version" in T3). Its preferred pattern "through the gateway, not from each device" does not fit the gateway's own logs. "Connectivity changes" is vague (Wi-Fi association or network settings?). Combining IoT and Linux rows for the gateway worked.
- Confusing: X7b for the gateway's own log reads oddly. X2 and X7a overlap for the gateway.
- Unanswerable: T5 and T8 for the gateway (no upload exists); T4 depends on each hospital's firewall.
- Unnecessary: T6 for the pump (always vendor format); T10 examples (DBA) still do not fit.
- Missing: device clock sync and time accuracy; log integrity or signing; whether a cloud-only collection path avoids a design change (I added it in X7c, but the form should ask); buffering loss when the 7-day pump buffer overflows.
- Fit: field devices and the regulated approval path fit well now; customer data fits through T9 and X7d.

### Overall
v5 closes most v4 gaps for this scenario: all three roles were faster and more confident (requestor 22 min about 75%, platform 20 min about 85%, firmware 30 min about 70%). The catalogue made T3 answerable and produced concrete onboarding tasks. Remaining gaps:
1. Customer data rights: ask whether contracts permit security monitoring use and require notice, not just whether they exist.
2. Alert response ownership for customer-site devices, and US access to EU data.
3. Teams holding a central copy (org trail) receive no Part 2, so T7 and T7b stay unanswered.
4. T3 should allow firmware or device groups; catalogue IoT row needs clock sync, integrity and a clearer "connectivity changes", plus guidance for gateway own logs.
5. Technical owner definition breaks for regulated devices where a change board approves changes.
