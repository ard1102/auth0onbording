# Splunk Form Test: Connected Infusion Pump Fleet (filled by Dana K., Product Security Lead)

Choice: ONE combined form for "VitaFlow pumps + PumpLink Cloud". The form is per data source, but four forms with the same Q1, Q7, Q15 to Q18 felt like busywork, and two of the sources (pump, gateway) I cannot fill technically anyway. I listed the four sources in Q3. Pinged Luis on Slack for Q8, Q12, Q13 (he answered in about 10 minutes). Did not ask Priya; I guessed the device side from her earlier emails.

## Filled form

| # | Question | Dana's answer |
|---|---|---|
| 1 | Why is this data requested? | Regulatory commitment. Our VitaFlow 3.0 FDA premarket submission (section 524B) commits to postmarket cybersecurity monitoring of fielded devices and the cloud; EU MDR expects the same. Needed by 2027-06-30. Plan document to follow by 2027-01-15. |
| 2 | Data Source Name | VitaFlow Infusion Pump Fleet and PumpLink Cloud, Security and Audit Logs |
| 3 | Data Source Description | (a) PumpLink Cloud admin audit log; (b) PumpLink AWS logs (CloudTrail, EKS audit, ALB, WAF); (c) pump security event log, about 38,000 pumps at about 420 hospital sites, relayed through PumpLink; (d) site gateway Linux system log, about 420 gateways at hospitals. US (us-east-1) and EU (eu-central-1). |
| 4 | Data Sourcetype | Security, Application, Authentication. No option for medical or IoT device. |
| 5 | Data Owner | Mark T., VP Infusion Systems R&D. Note: hospitals likely own the patient data in pump logs (we are processor under BAAs and DPAs), so not sure we have "the right to forward and share" it. |
| 6 | Technical Contact | Luis M., Device Platform Eng (cloud and AWS). Priya S., Firmware Eng (pumps and gateways). |
| 7 | Intended Use Cases | Alert on unauthorized firmware or drug library changes; alert on repeated device certificate failures at a site; incident investigation; evidence of postmarket monitoring for FDA and MDR. |
| 8 | Predicted Daily Volume | 100GB (Luis: AWS logs 10 to 100 GB, about 2x in firmware rollout weeks; cloud audit 1 to 10 GB; pumps under 1 GB). Gateway: Unknown. |
| 9 | Users needing Splunk access | About 8 (PSIRT 4, Regulatory Affairs 2, Luis, Priya). Guess. Plus SOC, I assume they already have access. |
| 10 | Need Splunk Engineering help? | Yes |
| 11 | Retention | 1 Year or more. My own guess is 3+ years (device service life 10 years); Regulatory Affairs has not confirmed. |
| 12 | Collection Information | None of the options really fit. Luis: cloud audit via Kinesis stream; AWS via CloudTrail org trail (owned by Corporate Cloud Security) and S3 for ALB and WAF. Pumps: decoded JSON in S3 by PumpLink, never direct. Gateways: syslog kept locally 3 days, not uploaded; hospital firewalls allow only HTTPS to PumpLink. A Universal Forwarder on a regulated gateway at a hospital is not possible without a design change. |
| 13 | Splunk App or TA? | Luis: Splunk Add-on for AWS for CloudTrail, ALB, WAF. Others are in-house formats: none. |
| 14 | Sample Log Event | Not provided. Pump events contain patient ID and drug data; I will not paste that into a form. Can provide a redacted sample on request. |
| 15 | Who reviews the data? | Product Security / PSIRT (Dana K., PSIRT mailbox); Regulatory Affairs (Sam R.); SOC? |
| 16 | Is the data critical? | Yes (patient safety device, PHI) |
| 17 | Regulations | HIPAA, GDPR (EU sites in DE, FR, NL, IT, ES), FDA 524B, EU MDR |
| 18 | Privacy Sensitivity Classification (I1-05) | Highly Restricted. Evidence: none attached; the only documentation is the regulatory submission, which I cannot share in this form. |

## Feedback

- Time: about 15 minutes of my time, plus about 10 minutes waiting on Luis. (v5 CDL form: 22 minutes for me alone, but owners did Part 2.)
- Confidence: about 45%. Solid on 1, 2, 3, 6, 7, 10, 17. Guesses on 4, 5, 8, 9, 11, 16. Incomplete on 12, 13, 14, 15.
- Overwhelm: 3 of 5. Short form, but half the questions assume one log on servers we control, and I had to translate four very different sources into one answer each.

Confusing
- Q12 options (File, TCP or UDP syslog, File Monitor) do not cover Kinesis, S3, cloud org trails or logs relayed through a vendor cloud; the forwarder note is impossible for regulated gateways at hospitals.
- Q5 "right to forward and share": for customer patient data, that right sits with the hospitals, and the form gives no way to say so.
- Q8 buckets start at 50GB; three of my four sources are far smaller, one is unknown.
- Q16 "critical" index: does a restricted index lock out Regulatory Affairs or PSIRT?
- Q18 "evidence from supporting submitted documentation": which documentation? Policy I1-05 is not linked.
- Q15 vs Q9 overlap; Q1 vs Q7 overlap.

Expected to be asked but was not
- Device and field facts: fleet size, firmware split (about 30% on 2.4 log nothing), sites, relay path, buffering.
- Regulated design change path: any logging change on pumps or gateways means design controls (6 to 18 months, possible FDA filing). Nothing in the form surfaces this, so onboarding would hit it late.
- Customer contracts: whether BAAs and DPAs permit security monitoring use, notice to hospitals, hospital opt-outs, hospital IT approval per site.
- EU data residency (EU device data should stay in the EU) and whether US PSIRT or SOC may see it.
- Existing copies: Datadog, and the org trail Corporate Cloud Security already owns (possibly already in Splunk).
- Environments and real PHI in non-prod (lab bench pumps returned from complaints keep real patient history).
- Log category per source (security vs clinical events mixed in the pump log) and PHI per source.
- Who responds to an alert on a hospital's device and informs the hospital.

Expected to be told but was not
- What happens after submission, timeline, and whether 2027-06-30 is realistic.
- What my teams must do (Luis vs Priya vs Field Service), and that it now goes through the CDL before Splunk.
- Whether PHI is masked before Splunk and by whom.

Compared with the v5 CDL form: faster for me, but much lower confidence and it misses every device, customer-data and regulatory issue that v5 caught. It would produce a ticket that stalls at onboarding.
