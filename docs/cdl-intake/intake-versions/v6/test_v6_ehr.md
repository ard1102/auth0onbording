# Intake Form v6 test: eHR (Epic) role-play

Inputs: intake_form_v6.md, target_settings_catalogue.md (draft), facts and people from v5_test_ehr.md. Roles: Prem K. (requestor, not technical or privacy expert), Nadia O. (Epic analyst), Suresh R. (DBA), Marcus T. (Windows admin). Played as busy people: skimmed, answered from memory, optional questions skipped unless the answer was obvious.

## Part 1

Filled by Prem K., Clinical Applications.

### Section A
| # | Prem's answer |
|---|---|
| A1 | eHR (Epic) |
| A2 | Electronic health record for our hospitals. Clinicians and nurses chart, place orders and view patient records. |
| A3 | Not sure. Maybe our CMIO? Put me for now: Prem K., Clinical Applications, prem.k@company.com |
| A4 | Company data center (hesitated: "Customer sites (for example hospitals)" looked right because users are in hospitals, but they are our hospitals and the servers are in Dallas) |
| A5 | US only |

### Section B
| # | Prem's answer |
|---|---|
| B1 | No (staff use VPN or Citrix; MyChart is separate, I think) |
| B2 | No |
| B3 | Patient health data; Personal data |
| B3a | Skipped (no card data) |
| B3b | Not sure (we are the hospital, not a vendor; unsure if a BAA applies) |
| B4 | Yes (TST is refreshed from a production copy) |

### Section C
| # | Prem's answer |
|---|---|
| C1 | Compliance or audit evidence (MAIN); Incident investigation; Troubleshooting |
| C1a | Skipped |
| C2 | Audit finding |
| C2a | 31 Mar 2027, reference ID pending |
| C3 | Not sure (CDL confirms with Legal) |
| C4 | My team; Audit or compliance |

### Section D
| Source name | Category | Product or vendor | Sensitive? | Technical owner | Notes |
|---|---|---|---|---|---|
| eHR user access audit log | Application | Epic | Yes | Nadia O., Epic analysts, epic-analysts@company.com | The one the auditor cares about |
| eHR application error logs | Application | Epic | Not sure | Nadia O., Epic analysts | |
| eHR database audit | Database | Microsoft SQL Server | Not sure | Suresh R., DBA team, suresh.r@company.com | |
| eHR reporting DB | Database | Microsoft SQL Server | Yes | Suresh R., DBA team | Analytics team uses it, contact unknown |
| eHR app servers | Server | Windows Server | Not sure | Marcus T., Server/Infra | Infra may already send to Splunk |

### What happens next
[x] R: I understand the data path and that onboarding includes approval steps.

## Part 2

Shared facts: Dallas on-prem; Dev, TST, Training, Prod; TST holds real PHI; freeze on Epic config, SQL and Windows servers 15 Jan to 15 Mar 2027. Each owner got the catalogue row for the category Prem chose.

### Source 1: eHR user access audit log (Nadia)
| # | Answer |
|---|---|
| T1 | US |
| T2 | Epic Nov 2025 (Nov 2026 upgrade Feb 2027). Access Log lives in Chronicles (IRIS), extracted nightly to Clarity (SQL Server 2019), table ACCESS_LOG |
| T3 | Prod: Partly (reads, sign-ins yes; no source IP, no time zone, no API/Interconnect). TST: Partly. Training: Partly. Dev: Partly |
| T4 | Database table; Vendor integration (Epic SIEM export, not licensed) |
| T5 | A central copy held by another team (Clarity, DBA) |
| T6 | Daily |
| T7 | Imprivata FairWarning (Privacy office, US, nightly Clarity extract). Keep it running |
| T8 | 10 to 100 GB |
| T9 | PAT_ID, CSN, user ID and name, workstation ID |
| T10 | Change freeze (15 Jan to 15 Mar 2027); Licence or vendor support needed; Another team must approve |
| T11 | Suresh R. (Clarity), Epic ODBA (Chronicles), Privacy office |
| T12 | Skipped |
| X1 | Yes, Epic user ID on every event; reads captured |

### Source 2: eHR application error logs (Nadia)
| # | Answer |
|---|---|
| T1 | US |
| T2 | Epic Nov 2025: Hyperspace, Interconnect (IIS), EPS, Kuiper |
| T3 | Not applicable, error logs. Error logging on everywhere, debug off |
| T4 | Files; Vendor integration (System Pulse) |
| T5 | Each device or host |
| T6 | Real time |
| T7 | Epic System Pulse. Keep it |
| T8 | Skipped |
| T9 | Interconnect logs can hold full HL7/FHIR payloads with patient data |
| T10 | Change freeze; No new agents allowed |
| T11 | Marcus T. (servers) |
| T12 | Recommend Deferred: low security value, high PHI risk |
| X1 | Sometimes a user ID in error text. No record reads |

### Source 3: eHR database audit (Suresh)
| # | Answer |
|---|---|
| T1 | US |
| T2 | SQL Server 2019 Enterprise CU22 (Clarity and integration instances). Core Epic DB is IRIS, not SQL |
| T3 | Prod: Partly (logins, role changes, audit config yes; DDL no; sensitive table reads off on purpose). TST: No. Dev: No. Training: none |
| T4 | Files; Agent or forwarder (if retargeted to Windows Security log) |
| T5 | Each device or host |
| T6 | Within an hour |
| T7 | No. Local files roll over after about 10 to 14 days |
| T8 | Under 1 GB |
| T9 | Statement text (PAT_ID, MRN values) |
| T10 | Change freeze; Another team must approve (CAB) |
| T11 | Skipped |
| T12 | SELECT auditing on Clarity would be 10 to 100 GB and hurt the ETL. Use the Epic Access Log for reads |
| X1 | Partly. Service accounts, so no end users. Reads not captured |

### Source 4: eHR reporting DB (Suresh)
| # | Answer |
|---|---|
| T11 | Not me as owner. The analytics team approves changes on EHR_Analytics; contact unknown, ask Prem's manager or the analytics lead. I host it (SQL Server 2017 Standard) and can help once they agree |
| All others | Skipped (form says fill T11 only when redirecting) |

### Source 5: eHR app servers (Marcus)
| # | Answer |
|---|---|
| T1 | US |
| T2 | Windows Server 2019 and 2022 on VMware |
| T3 | Prod: Partly (all listed IDs on, 4688 without command line). TST: Partly. Dev and Training: logged on host, not forwarded |
| T4 | Agent or forwarder (Splunk UF 9.1) |
| T5 | Each device or host |
| T6 | Real time |
| T7 | Splunk, index wineventlog, Prod and TST only. Continue? Ask Splunk team (duplicates if both run) |
| T8 | 10 to 100 GB |
| T9 | Skipped |
| T10 | Change freeze; No new agents allowed; Another team must approve (Splunk team) |
| T11 | Splunk platform team |
| T12 | Skipped |
| X2 | 46 hosts: Dev 6, TST 8, Training 4, Prod 28. Windows 2019 and 2022 |

## Feedback

| Role | Time | Confidence | Overwhelm (1 to 5) | Why |
|---|---|---|---|---|
| Prem | 9 min (v5: 18) | 80% | 2 | Short and plain; only A3, A4 and B3b made me stop. |
| Nadia | S1 10 min, S2 5 min (v5: 18, 12) | 80%, 85% | 2 | Fewer, clearer questions; Source 1 still spans three teams. |
| Suresh | S3 8 min, S4 2 min (v5: 12, 15) | 85%, 30% | 1 | Quick, but I redirected Source 4 and dropped what I knew. |
| Marcus | 7 min (v5: 15) | 90% | 1 | Catalogue event IDs are a checklist; done fast. |

### Prem
- **Confusing:** A3 is required again (optional in v5) and I do not know the business owner, so I typed my own name, which is probably wrong. A4 "Customer sites (for example hospitals)": we are the hospital. B3b assumes a vendor; a provider does not know how to answer.
- **Missing:** still no lead times, cost or review cadence, so I cannot tell the auditor if 31 Mar 2027 is realistic. C4 asks who needs to search but nothing says whether my team will get access. Nowhere to list environments (fine for me, but nobody asks the CDL which are in scope).
- **Improved:** C3 "CDL confirms with Legal" removed my HIPAA guesswork.

### Nadia
- **Confusing:** T6 "Batched or delayed" vs "Daily" overlap. T5 "central copy held by another team" works, but nothing tells Suresh to answer the Clarity side, so I named him in T11 and hope.
- **Missing:** local retention or backfill window; sample rows or schema doc. Catalogue still silent on error and debug logs, so Source 2 T3 is "Not applicable" again.
- **Skipped:** T8 for Source 2 (did not know offhand), T12 for Source 1.

### Suresh
- **Confusing:** "Fill T11 only" for redirect made me throw away version, edition and current logging for Source 4 that the analytics team will not know. Let redirectors add optional notes.
- **Missing:** the Clarity transport question from v5 is gone; no one is asked to expose a view, ETL window or read load. No question on service account and permissions, or local retention (10 to 14 days limits backfill). Catalogue Database row still does not say who names sensitive tables or that reads can come from the application log.
- **Other:** T1 region dropdown is fast for a single site.

### Marcus
- **Confusing:** T7 "should it continue?" belongs to the Splunk team, not me.
- **Missing:** whether Dev and Training are in scope; network path from servers to the CDL collector. Catalogue 4688 command line still lacks a note that paths can expose patient names (I skipped T9, so this risk is now nowhere on the form).

### Summary vs v5
| | v5 | v6 |
|---|---|---|
| Prem time / confidence | 18 min / 82% | 9 min / 80% |
| Technical owners, 5 sources | 72 min / about 78% | 32 min / about 74% (Source 4 redirected) |

Net: v6 halves effort and nobody felt overwhelmed. Cost: making T8, T9 and T12 optional lost the patient-name risk on Windows 4688 and Source 2 volume; the redirect rule lost Source 4 details; the Clarity transport route disappeared. Regressions to fix: A3 required, A4 hospital example, B3b provider wording. Still open from v5: backfill/retention, service account and network path, catalogue gaps (error logs, sensitive-table owner, 4688 privacy), timeline and cost placeholders.
