# CDL Intake Submission v2: eHR (filled by Prem, Application Team Lead)

## Filled form

### A. About the platform
| # | Question | Prem's answer |
|---|---|---|
| A1 | Platform name | eHR (Epic). I also included the eHR reporting DB because Suresh's team runs it for us, but the analytics team are the main users. If that counts as a "different owner", tell me and I will split it out. |
| A2 | What it does, who uses it | Electronic health record for our hospital sites: clinicians and nurses chart, place orders and view patient records. Reporting DB is a copy used by the analytics team. |
| A3 | New or addition | New platform |
| A4 | CMDB / ServiceNow ID | Not sure. I think it is listed as "Epic EHR" in ServiceNow but I don't have the ID. |
| A5 | Contacts | Business owner: Prem K., Clinical Applications, prem.k@company.com. Technical contact: Suresh R., DBA team, suresh.r@company.com (DB side); my team's Epic analysts for app config (shared mailbox, I am the escalation); Windows servers are the Server/Infra team, no named person yet. Security contact: Unknown. |
| A6 | Hosting | Company data center (Dallas) |
| A7 | Server location / whose data | US only |

### B. Risk and sensitivity
| # | Question | Prem's answer |
|---|---|---|
| B1 | Who uses it | Employees, Contractors or vendors (agency nurses, Epic support). Did NOT tick Customers or patients: patients use MyChart, which I believe is a separate team. |
| B2 | Reachable from public internet | No (remote staff come in over VPN/Citrix) |
| B3 | Supports regulated medical device | Not sure. Bedside monitors and pumps send readings into eHR. |
| B4 | Sensitive data | PHI, PII |
| B5 | Classification (I1-05) | Highly Restricted, based on the hint. Nobody confirmed it; I did not check with Privacy. |
| B6 | Real data in test/dev | Yes. Our test environment is refreshed from a production copy a few times a year. |
| B7 | Criticality | Critical (outage affects patient care) |

### C. Why and when
| # | Question | Prem's answer |
|---|---|---|
| C1 | Main reason | Compliance or audit |
| C2 | Main use (+ other uses) | Compliance or audit reports. Other uses: Investigating incidents; Other: troubleshooting app errors. |
| C3 | Deadline | Audit finding |
| C4 | Date, reference, requirement | 31 Mar 2027. Reference: IA-2026-(still looking it up, will update). Requirement: show that access to patient records is monitored and reviewed. |

### D. Readiness
| # | Question | Prem's answer |
|---|---|---|
| D1 | Environments | Dev, QA (we call it TST), Prod. We also have a Training env that is not in the list. No Stage. |
| D2 | ADD/SDD exist | Yes, but old (around 2021) and probably out of date. |
| D4 | Who searches in Splunk | My team, Audit or compliance |
| D3 | Retention | Required by regulation: HIPAA. I heard 6 years but nobody has confirmed that applies to logs. |

### E. Log sources
| Source | Product / tech | Kind of events | How sent | Patient/personal data | Location | Switched on today | Collected today | Per day | Notes |
|---|---|---|---|---|---|---|---|---|---|
| eHR access audit log | Epic (current version, not sure of number) | Patient or customer record access | Not sure | Yes (patient name/MRN shown in our access reports) | US | Yes (we run access reports from it) | Not collected | Not sure | This is the one audit cares about. |
| eHR application error logs | Epic app/web servers | Errors and debugging | Files on a server | Not sure | US | Yes | Other central platform (vendor monitoring tool) | Not sure | Mixed with some access info I think; could only pick one kind. |
| eHR database audit | Microsoft SQL Server 2019, on-prem Dallas | User or admin actions (audit trail) | Not sure (Database table?) | Not sure | US | Not sure, asked Suresh | Not collected | Not sure | |
| Reporting DB | Microsoft SQL Server | Not sure | Not sure | Yes (copy of prod data) | US | Not sure | Not sure | Not sure | Owned day to day by analytics team. |
| eHR app servers | Windows Server | Sign-ins and access | Not sure (maybe Already sent by an agent) | Not sure | US | Not sure | Not sure (infra may already send to Splunk) | Not sure | |

### What happens next
[x] I understand that approved logs go to the CDL before Splunk, that onboarding moves through Dev, QA, Stage and Production with the approvals above, and that my team owns the CR, SLC and DPA steps.
(Ticked because it is required. I don't fully know what SLC docs or a DPA involve for us.)

## Requestor feedback

1. **Still confusing or unanswerable**
   - E "How can the logs be sent?": I don't know for Epic, SQL or Windows. This is a question for Suresh/infra, not me.
   - E "Kind of events" is single choice; error logs and access logs overlap. "Sign-ins and access" vs "Patient or customer record access" also overlap.
   - B3 still unclear: does feeding device data in count as "supporting" a device?
   - A1 "different owners": is the reporting DB a separate owner? Unclear.
   - A5 Technical contact asks for one person; for us it is three teams.
   - D1 has Stage, we don't. Does that block us, since the path requires Stage?
   - C4 reference ID is required but I still don't have it; I had to put a placeholder.
2. **Felt unnecessary**
   - A4 CMDB ID: if you can look up the security contact in CMDB you can find this too.
   - C1 and C2 still feel close. B7 criticality: not sure why it matters for logs.
   - Volume column: fine that it is optional; I skipped all of it.
3. **"What happens next"**
   - Helped: I now know why it goes to CDL first, that test data with PHI matters, and what my team does (CR, config).
   - Missing: real timeline (when is my request reviewed, how long each gate takes; "fixed lead times" with no numbers). Will this make end of Q1 2027? What if it is "Phase 2" or "Deferred" against an audit deadline?
   - Missing: cost/chargeback, whether my team can actually search in Splunk (you ask in D4 but don't answer), who owns retention.
   - Worrying: "confirm masking at the source is turned off" for patient data. I need someone to explain that to Privacy, not me.
   - What are SLC docs and a DPA for an internal team, and who helps us? The acknowledgement commits my team to steps I don't understand.
4. **Time and confidence**
   - About 20 minutes (vs 35), one ping to Suresh, no policy doc hunting thanks to the B5 hint. Confidence about 70% (vs about 65% before). Section A to D: about 85%. Section E: about 40%, mostly "Not sure".
5. **Possibly wrong because of wording**
   - B1: did not tick patients; if "uses" includes viewing records via MyChart, it should be ticked.
   - D1: mapped our TST to QA; Training env had nowhere to go.
   - E: picked one event kind for mixed logs; error logs might also count as access.
   - B5: picked Highly Restricted from the hint alone, so "who confirmed" is really nobody.
   - D3: wrote HIPAA 6 years from hearsay; may not be the right rule for logs.
