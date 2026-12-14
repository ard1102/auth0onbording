# Splunk Onboarding Submission: eHR (filled by Prem, Application Team Lead)

Choice: I submitted ONE combined form for "eHR application + database logs". Filling it four times (app, prod DB, reporting DB, Windows servers) for things I can't answer anyway did not make sense. Reporting DB and Windows servers are mentioned in the description but I don't really know about them.

## Filled form

| # | Question | Prem's answer |
|---|---|---|
| 1 | Why is this data being requested? | Compliance / audit. Internal audit finding says we must monitor who accesses patient records. Due end of Q1 2027 (finding IA-2026-something, still looking for the number). Also want it for troubleshooting app errors. |
| 2 | Data Source Name | Epic eHR, Application and Database Logs |
| 3 | Data Source Description | Application log event data for the Epic eHR (clinician charting, orders, patient records) plus SQL Server 2019 database logs from the on-prem Dallas data center. Also the reporting DB and Windows app servers if needed. |
| 4 | Data Sourcetype | Application, Privacy, Authentication (picked several, not sure which one fits) |
| 5 | Data Owner | Prem K., Clinical Applications, prem.k@company.com. DB side is Suresh R. (DBA team), suresh.r@company.com. |
| 6 | Technical Contact | Suresh R. for the database. Me for the app, but I can't install things on the servers; infra team does that (no named person). |
| 7 | Intended Use Cases | Show auditors who accessed which patient records. Alert on unusual access. Troubleshoot app errors. |
| 8 | Predicted Daily Volume | Unknown. Picked 50GB because it was the smallest option. Honestly could be 5-10GB. |
| 9 | Users needing Splunk access | About 5 (my team 3, Suresh, plus whoever audit sends). Guess. |
| 10 | Need Splunk Engineering help for dashboards/reports/alerts? | Yes. We have never used Splunk. |
| 11 | Retention | 1 Year or more. Guessed; audit may say something specific, HIPAA might be 6 years? |
| 12 | Collection Information | Unknown. Logs are on the servers I think, so "File Monitor"? Not sure if Epic can send syslog. DB: whatever Suresh says. |
| 13 | Splunk App or TA available? | Unknown |
| 14 | Sample Log Event | Not provided. I don't have access to the raw logs; asked Suresh, no reply yet. |
| 15 | Who will review the data? | Clinical Applications team (me) and Internal Audit. Maybe IT Security? |
| 16 | Is the data critical? | Yes (it has patient data, so I assume critical) |
| 17 | Regulations | HIPAA |
| 18 | Privacy Sensitivity Classification (I1-05) | Restricted, maybe Highly Restricted. No evidence attached, I can't open policy I1-05 and don't know what "submitted documentation" means. |

## Requestor feedback

1. **Confusing or unanswerable**
   - Q8 Volume: dropdown starts at 50GB. I have no way to measure it, so I picked the lowest. That is probably wrong both ways.
   - Q12 Collection: TCP vs UDP syslog vs File Monitor means nothing to me. "Universal Forwarder must be installed" on whose server, by whom, with what change approval?
   - Q13 TA: still don't know what a TA is.
   - Q14 Sample log: no idea how to pull one, and I'm nervous pasting a raw event that may contain patient names into a form.
   - Q4 Sourcetype: examples overlap (Privacy vs Authentication vs Application); I picked three.
   - Q16 Critical: "critical" to whom? I said Yes, but I don't know it means a restricted index my own team may not be able to see.
   - Q18: same problem as before, policy reference I can't open plus "evidence".

2. **Unnecessary or redundant**
   - Q1 and Q7 overlap (why vs use cases). Q15 overlaps with Q9 (who reviews vs how many users).
   - Q5 and Q6 overlap for me since I'm on both.
   - One form per data source is heavy when the sources belong to one application and one audit finding.

3. **Expected to be told but was not**
   - Timeline after submission, and whether end of Q1 2027 is realistic.
   - What my team must do (forwarder install, SQL auditing turned on, change requests) and who does it.
   - Cost or chargeback for volume.
   - Which logs you actually want (access/audit vs debug) and whether test environment logs (real patient data copy) are in scope.
   - Whether patient data in logs must be masked, and who does it.
   - Whether my team gets to search the logs ourselves or only Security.
   - What retention audit actually requires; feels like it should not be my guess.

4. **Time and confidence**
   - About 25 minutes (shorter than the CDL form because I left more blank and reused earlier answers). Pinged Suresh again for volume and a sample, no answer.
   - Confidence: about 50%. Solid on Q1, Q2, Q3, Q5, Q7, Q17. Guesses on Q4, Q8, Q9, Q11, Q16, Q18. Blank or Unknown on Q12, Q13, Q14.
   - Compared with the CDL form: this one asks more technical questions I can't answer (collection method, sample, TA, volume buckets) but has fewer policy questions. Neither told me what happens next.
