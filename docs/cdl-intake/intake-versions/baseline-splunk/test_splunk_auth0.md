# Splunk form test: Customer identity platform (Auth0)

Respondent: Dana W. (Identity Product Owner, requestor). Asked Marcus L. (Auth0 tenant admin) two things over chat: Q8 volume and Q12/Q13 collection and TA. Priya and SRE not contacted.

Submission choice: **one combined form** for all Auth0 logs. The form asks for "Data Source Name" in the singular, but to Dana, Auth0 is one source. US and EU tenants are listed together. Actions custom logs are left out because Dana did not think of them as a separate source. The developers' request came up only in a side note.

## Filled form

| # | Question | Answer (Dana) |
|---|---|---|
| 1 | Why in Splunk? | Security and fraud. Q3 2026 credential stuffing spike: we could not look back beyond 30 days. Not compliance driven. |
| 2 | Data Source Name | Auth0, Customer Identity (login) logs |
| 3 | Description | Sign-in, sign-up, password reset and MFA events for customers and patients (web store, patient portal, 3 mobile apps), plus admin changes |
| 4 | Sourcetype | Authentication, Security |
| 5 | Data Owner | Dana W., Customer Digital, dana.w@company.com |
| 6 | Technical Contact | Marcus L., CIAM Engineering, marcus.l@company.com |
| 7 | Use cases | Alerts for credential stuffing and impossible travel; 12 months of login history per user for fraud and support; incident investigation |
| 8 | Daily volume | Under 50GB (Marcus: about 4 GB/day, up to 5x during attacks). Smallest option is 50GB, so picked that. |
| 9 | Users needing access | About 5 (fraud and support analysts) plus SOC |
| 10 | Need Splunk Eng help? | Yes (fraud team wants a login history report) |
| 11 | Retention | 1 Year |
| 12 | Collection | Unknown. Marcus: "none of these, it's a cloud stream, Auth0 has a native Splunk stream type". Wrote: Other, vendor stream (HTTP Event Collector?) |
| 13 | Splunk App or TA | Marcus: "Auth0 has a Splunk app on Splunkbase, I think". Wrote: Auth0 App for Splunk (not verified) |
| 14 | Sample log event | Unknown, will ask Marcus to send one |
| 15 | Who reviews | SOC; Customer Digital fraud and support analysts |
| 16 | Critical? | Yes (if login is down no external user can sign in) |
| 17 | Regulations | GDPR (EU users); HIPAA maybe (patient portal) |
| 18 | Privacy classification | Restricted. Evidence: none attached, my judgement |

## Feedback

- **Time taken:** 12 minutes (plus about 10 minutes waiting for Marcus to answer on chat).
- **Confidence:** about 55%.
- **Overwhelm:** 2 of 5. It is short and familiar, but three questions (12, 13, 14) are written for a Splunk engineer, so I had to pass them to Marcus or write Unknown.
- **Confusing:**
  - Q12 options (File, TCP/UDP Syslog, File Monitor) do not fit a SaaS product, and there is no "cloud, API or stream" choice.
  - Q8 minimum is 50GB. Our real volume is about 4 GB, so the answer looks inflated.
  - Q16 "critical": I answered about business criticality, but it seems to mean index sensitivity. These are two different things.
  - Q18 asks for "evidence from supporting submitted documentation". I do not know what documents those are and had none to attach.
  - Q17: I could not tell if a patient link ID makes this HIPAA, so I wrote "maybe".
  - It is not clear whether the form wants one source or several. I submitted one.
- **Expected but not asked or told:**
  - Data goes to the CDL first, not straight to Splunk. Nothing on the form says so, and I expected Splunk directly.
  - Nothing asks about environments (dev, test, prod) or whether non-prod holds real customer data. QA does use real accounts.
  - No question about US vs EU or data residency. EU users only appear because I wrote GDPR in Q17.
  - No question about existing copies or feeds. SRE already streams prod to Datadog, but the form never asked.
  - No place for a delivery or transport owner (Priya, AWS). The form assumes the technical contact does everything.
  - The vendor retention limit (30 days) and backfill are not covered. I said "1 Year" without knowing what is possible.
  - No question about personal data fields (email, IP, location, phone).
  - Nothing on target date or priority (we have an internal target of 2027-03-31).
  - No "what happens next", lead times, or approvals (CR, PRA, DPA, change freeze 18 Dec to 5 Jan).
- **CDL observations (gaps vs the v5 intake):** this form missed the EU residency split, the Datadog feed, the Okta Workforce admin sign-in gap, the patient link ID in `sapi` events, and the Actions logs as a separate low-value source. All of these surfaced in v5. Volume and collection answers came secondhand and were partly wrong-fit.
