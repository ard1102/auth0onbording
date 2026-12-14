# CDL Intake Submission: eHR (filled by Prem, Application Team Lead)

## Filled form

### A. Platform
| # | Question | Prem's answer |
|---|---|---|
| 1 | Application / platform name | eHR (Epic) + eHR reporting DB |
| 2 | Platform description | Electronic health record system used by clinicians and nursing staff at our hospital sites for charting, orders and patient records. Also has a reporting database used by the analytics team. |
| 3 | Business contact | Prem K., Clinical Applications team, prem.k@company.com (I own this request) |
| 4 | Technical contact | Me for now. DB side: Suresh R. (DBA team), suresh.r@company.com |
| 5 | Security contact | Not sure. Probably the IT Security team? Put "IT Security" for now. |
| 6 | Region | US |

### B. Classification
| # | Question | Prem's answer |
|---|---|---|
| 7 | Internet-facing? | No (MyChart patient portal is a separate team, I think) |
| 8 | Customer-facing? | Yes (patients' data is in it, and patients see their records through the portal) |
| 9 | Identity-related? | No |
| 10 | Supports regulated products or devices? | Unknown |
| 11 | Telemetry contains regulated data? | Yes, HIPAA |
| 12 | Privacy sensitivity classification (I1-05) | Restricted. No evidence attached, I don't have access to the policy doc. |

### C. Purpose and drivers
| # | Question | Prem's answer |
|---|---|---|
| 13 | Business purpose | Internal audit said we need to monitor who accesses patient records. We want the DB and app logs in Splunk so we can show access monitoring. Also helps us troubleshoot app errors. |
| 14 | Primary driver | Compliance |
| 15 | Expected outcomes | Compliance reporting (also troubleshooting, investigations) |
| 16 | Deadline or commitment type | Audit finding |
| 17 | Target date and reference | End of Q1 2027. Finding number is in the audit report, I will need to look it up (IA-2026-something). |

### D. Current state
| # | Question | Prem's answer |
|---|---|---|
| 18 | Request type | Net-new onboarding |
| 19 | Already collected centrally? | Not collected centrally (some app logs go to our vendor's monitoring tool, not sure if that counts) |
| 20 | Splunk App or TA available? | Unknown. Maybe Epic has one? |

### E. Telemetry sources
| Telemetry source | Technology / vendor | Already collected in | Est. daily volume (GB/day) | Notes |
|---|---|---|---|---|
| eHR application logs | Epic | Not collected centrally | Unknown, maybe 5-10? | Includes access logs and error logs, all in the same place I think. Prod and test both. |
| eHR database logs | Microsoft SQL Server 2019, on-prem, US data center (Dallas) | Not collected centrally | Unknown | Ask Suresh. Not sure if auditing is turned on in SQL. |
| Reporting DB | Microsoft SQL Server | Unknown | Unknown | Copy of prod data, used by analytics |
| App servers | Windows Server | Unknown | Unknown | Maybe Windows event logs? Infra team may already send these. |

## Requestor feedback

1. **Did not understand / did not know who to ask**
   - Q5 Security contact: I don't know who the "security owner" of eHR is. Is that me, IT Security, or the CISO office? No guidance on how to find out.
   - Q12 Privacy classification: I don't know policy I1-05 or where to find it, and "attach supporting evidence" of what? I guessed "Restricted". It might be Highly Restricted since it has patient data.
   - Q10 Regulated products or devices: Some bedside devices feed data into eHR. Does that make eHR "supporting" a regulated device? Picked Unknown.
   - Q20 Splunk App or TA: I don't know what a TA is.
   - Volume in GB/day: no idea how to measure this. My DBA might know for the DB, nobody knows for the app.

2. **Irrelevant or redundant**
   - Q14 and Q13 and Q15 felt like the same question asked three times.
   - Q16 and Q17 could be one question.
   - Q7 and Q8 felt close; I was not sure why both matter for logs.
   - Region dropdown is obvious for us (US only), fine but feels like filler.

3. **Expected but not asked or told**
   - Why it now goes through CDL instead of straight to Splunk, and whether my team can still search the logs in Splunk ourselves.
   - Timeline: when will I hear back, when will logs actually be flowing? My audit deadline is end of Q1.
   - What happens after I submit, and what my team has to do (config changes, CRs, approvals). I only heard about this later.
   - Cost: is there a chargeback for volume?
   - Whether you want test environments too. Our test env has a copy of real patient data, nobody asked.
   - Which logs you actually want (access/audit vs debug). I listed everything.
   - How long logs are kept. Audit may need a specific retention, I don't know if that is my call.
   - Whether patient data in the logs needs to be masked and who does it.
   - Whether you need architecture docs; we have an old design doc somewhere.

4. **Time and feeling**
   - About 35 minutes, including pinging Suresh twice and searching for the audit finding number (did not find it). Mildly frustrated: I asked for "logs in Splunk" and got a form with policy references I can't open. Form itself is short enough, but I don't feel confident in about a third of my answers.

5. **Likely answered wrongly because of ambiguous wording**
   - Q8 Customer-facing: I said Yes because it holds patient data and patients see records via the portal. Probably should be No for the eHR itself.
   - Q9 Identity-related: I said No, but eHR has its own user logins and role-based access to charts. If that counts, it is Yes.
   - Q11 vs Q12: "Telemetry" vs "platform". I answered both about the platform data, not the log content. I don't actually know if the logs contain patient names or MRNs.
   - Q19: Vendor monitoring tool might count as "Other centralized platform".
   - Q4 Technical contact: I put myself, but I can't configure the DB or servers; that is Suresh and the infra team.
   - Table "Already collected in": for Windows servers I said Unknown, but infra might already send them to Splunk, which could make it a duplicate.
