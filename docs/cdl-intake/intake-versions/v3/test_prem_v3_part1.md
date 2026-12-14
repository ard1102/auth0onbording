# CDL Intake Submission v3: eHR (filled by Prem, Application Team Lead)

## Filled form

### Part 1, Section A. About the platform
| # | Question | Prem's answer |
|---|---|---|
| A1 | Platform name | eHR (Epic). Note: I listed the eHR reporting DB as a source. My team approves changes to the eHR, but the analytics team runs day to day work on the reporting DB. Split it out if you think it is separate. |
| A2 | What it does, who uses it | Electronic health record for our hospital sites. Clinicians and nurses chart, place orders and view patient records. |
| A3 | New or addition | New platform |
| A4 | Business owner | Prem K., Clinical Applications, prem.k@company.com. Not 100% sure I have the "right to share" the data; that may be our clinical operations director or the CMIO. Please tell me if you need their sign-off. |
| A5 | Security contact | Unknown |
| A6 | Hosting | Company data center (Dallas) |
| A7 | Location / whose data | US only |

### Section B. Risk and sensitivity
| # | Question | Prem's answer |
|---|---|---|
| B1 | Who signs in directly | Employees, Contractors or vendors (agency nurses, Epic support). Patients use MyChart, which I believe is a separate platform, so not ticked. |
| B2 | Reachable from public internet | No (remote staff use VPN/Citrix) |
| B3 | Part of a regulated medical device | No. Bedside devices only send readings in, and the hint says that does not count. |
| B4 | Sensitive data | Patient health data (PHI), Personal data (PII) |
| B5 | Classification (I1-05) | Highly Restricted |
| B6 | Who confirmed | My judgement using the hint |
| B7 | Real data in test/training/dev | Yes. TST is refreshed from a production copy a few times a year. Not sure about Training. |

### Section C. Why and when
| # | Question | Prem's answer |
|---|---|---|
| C1 | What the logs are for | Compliance or audit evidence (MAIN), Investigating incidents, Operations or troubleshooting |
| C2 | Deadline | Audit finding |
| C3 | Deadline date | 31 Mar 2027 |
| C4 | Reference ID | Pending, will send by 15 Jan 2027 (IA-2026-something, I still have to get it from Internal Audit) |
| C5 | Finding owner and requirement | Owner: not sure, someone in Internal Audit, I will get the name with the ID. Requirement: show that access to patient records is monitored and reviewed. |
| C6 | Set retention period | Not sure. I heard HIPAA means 6 years, but nobody confirmed that applies to logs. |
| C7 | Who set it | Skipped (C6 is Not sure) |

### Section D. Readiness
| # | Question | Prem's answer |
|---|---|---|
| D1 | Environments | Dev, Test or QA (we call it TST), Training, Prod. No Stage. |
| D2 | ADD/SDD | Yes, but from around 2021 and probably out of date |
| D3 | Who searches after onboarding | My team, Audit or compliance |

### Section E. Log sources
| Source | Product / tech | What it records | Patient/personal data | Technical owner | Notes |
|---|---|---|---|---|---|
| eHR user access audit log | Epic (current version, number unknown) | Sign-ins and sign-outs; Who viewed or changed records | Yes (our access reports show patient name and MRN) | Epic application analyst team, Clinical Applications (shared mailbox epic-analysts@company.com; escalation: Prem K.) | The one audit cares about. |
| eHR application error logs | Epic app/web servers | Errors and debugging; Performance and health; Not sure (may also have some access info) | Not sure | Epic application analyst team (same as above) | Some of this goes to our vendor monitoring tool today. |
| eHR database audit | Microsoft SQL Server 2019 | Who viewed or changed records; Admin and configuration changes | Not sure | DBA team, Suresh R., suresh.r@company.com | Suresh is checking whether auditing is on. |
| eHR reporting DB | Microsoft SQL Server | Not sure | Yes (copy of prod data) | DBA team, Suresh R. (platform); analytics team uses it, contact unknown | Might belong on its own form. |
| eHR app servers (Windows) | Windows Server | Sign-ins and sign-outs; Admin and configuration changes; Not sure | Not sure | Server/Infra team (Windows), no named person yet, will find by 15 Jan | Infra might already send these to Splunk. |

### What happens next
[x] I understand that logs go to the CDL before Splunk and that onboarding has approval steps. The CDL team will explain each step my team is asked to do.
(Ticked comfortably this time: it no longer commits my team to steps I don't understand.)

## Requestor feedback

1. **Still confusing or unanswerable**
   - A4 "right to share": I own the application, but I am not sure I own the patient data. Who is that in a hospital, me, the CMIO, or Privacy? A hint would help.
   - C5 finding owner: I know the requirement, not the auditor's name. Fine that it is conditional, but I had to write "not sure".
   - C6: retention is still a guess. "Not sure" is honest, but I would like to know who decides this if I don't.
   - E "What it records": better now that I can tick several, but for the reporting DB and Windows servers I still can't say. Error logs vs access info is still a guess.
   - E technical owner for the reporting DB: two teams (DBA runs it, analytics uses it). Which one do you want?
2. **Unnecessary**
   - Nothing major. B6 is a bit odd when the honest answer is "me, using your hint". C7 is skipped most of the time when C6 is Not sure.
   - Glad CMDB ID, criticality and volume are gone from my part.
3. **"What happens next"**
   - Answered well: why CDL first, that masking/patient data is decided with Privacy (not by me alone), that Stage is not required, that PRA is the CDL team's job, and that someone will explain SLC/DPA.
   - Splunk access for my team: partly. It says non-SOC access to patient data is decided with Privacy, but I still don't know if my team will get any access, or by when. D3 asks, but there is no answer.
   - Timeline: still missing. Review cadence, turnaround and gate lead times are all "to be confirmed". I can't tell my auditor if 31 Mar 2027 is realistic, and what happens if I get "Phase 2" or "Deferred". Point 6 (interim evidence) helps a little.
   - Cost: still "to be confirmed". I need this before I promise anything to my director.
   - What my team must do: clearer (raise CR, SLC docs, DPA), but no effort estimate (hours, how many people).
4. **Time and confidence**
   - About 15 minutes (v1: 35, v2: 20). No pings to Suresh this time, I just named him. Confidence about 80% overall (v1: about 65%, v2: about 70%). Sections A to D about 85%, Section E about 65% (most remaining unknowns now sit in Part 2, which is where they belong).
5. **Part 2 going to my technical owners**
   - Relieved: volumes, collection method and "is auditing on" were never my questions to answer.
   - Concerns: please copy me on Part 2 so I can chase it, since my audit date depends on it. Infra has no named person yet, so tell me if a Part 2 goes unanswered. Suresh will want to know this is part of an approved request, not an extra ask from nowhere, so a short intro line from CDL mentioning my request would help.
