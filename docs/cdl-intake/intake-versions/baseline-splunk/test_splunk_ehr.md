# Splunk form test: eHR (Epic) role-play

Filled by Prem K., Clinical Applications. One combined form for all five sources: the form has one set of answers per submission, and I see eHR as one request. I listed the sources inside Q2 and Q3. I asked Nadia O. (Epic analyst) two questions on chat: volume (Q8) and how the access log is collected (Q12).

## Filled form

| # | Prem's answer |
|---|---|
| 1 | Audit finding. Compliance or audit related. We need to show that access to patient records is monitored and reviewed, and alert on unusual record access. |
| 2 | Epic eHR: (a) user access audit log, (b) application error logs, (c) database audit, (d) eHR reporting DB, (e) eHR app servers (Windows) |
| 3 | Audit and log data from our electronic health record system (Epic) used at our hospital sites, plus its databases and Windows servers |
| 4 | Application; Security; Privacy (not sure which one; ticked three) |
| 5 | Clinical Applications (Prem K.). Possibly CMIO or clinical operations director for the patient data, please confirm with Privacy. |
| 6 | Nadia O., Epic analyst team, epic-analysts@company.com. Database parts: Suresh R. (DBA). Servers: Marcus T. (Server/Infra). |
| 7 | Report on who viewed patient records for the auditor; alert on staff viewing many records; incident investigation; troubleshooting |
| 8 | Access log about 25 to 40 GB per day (from Nadia). Others Unknown. |
| 9 | About 5 (my team plus audit/compliance). Guess. |
| 10 | Yes (need the access report for the auditor) |
| 11 | 1 Year or more. Heard HIPAA means 6 years, not confirmed. |
| 12 | Access log: database table, daily extract (from Nadia). Windows servers: I think infra already sends them to Splunk. Others Unknown. |
| 13 | Unknown |
| 14 | Unknown. Will ask Nadia if needed. |
| 15 | My team (Clinical Applications) and Audit/Compliance. Contact: prem.k@company.com |
| 16 | Yes (patient data, audit finding) |
| 17 | HIPAA |
| 18 | Highly Restricted. Evidence: none attached; it holds patient records. |

## Feedback

- **Time:** about 12 minutes, including a short chat with Nadia.
- **Confidence:** about 55%. Q1, Q5, Q7, Q15 to Q17 fine; Q4, Q8, Q12 to Q14 mostly guesses or Unknown.
- **Overwhelm:** 2 of 5. Short and familiar, but about a third of it is technical (sourcetype, syslog, forwarders, TA, sample event) that I can only answer Unknown.
- **Confusing:**
  - Q4 "Sourcetype": the examples mix categories; my sources fit several, so I ticked three.
  - Q12 and Q13: syslog, Universal Forwarder and TA mean nothing to me; these belong to a technical person.
  - Q16: "critical" and "its own index" is unclear; I said Yes because it is patient data.
  - Q18: "evidence from supporting documentation" and policy I1-05: I do not know what to attach.
  - One form per source or one combined? The form does not say. Five sources with different owners and volumes do not fit one set of answers.
- **Expected but not asked or told:**
  - Nothing about the CDL; the form reinforces my belief that data goes straight to Splunk.
  - No deadline or driver date (my audit date is 31 Mar 2027) and no audit reference.
  - No environments question (Dev, TST, Training, Prod) or whether test holds real patient data.
  - No per-source owner or contact; one "technical contact" for five teams.
  - Hosting (Dallas data center, on-prem) not asked.
  - No "what happens next": approvals, change request, timeline, cost, whether my team gets Splunk access.
  - Retention gives no guidance for healthcare.
