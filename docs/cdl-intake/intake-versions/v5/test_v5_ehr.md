# Intake Form v5 test: eHR (Epic) role-play

Inputs: intake_form_v5.md, target_settings_catalogue.md (draft), facts from prem_v3_submission.md and techowner_v3_submission.md. Roles: Prem K. (requestor, not a technical or privacy expert), Nadia O. (Epic analyst), Suresh R. (DBA), Marcus T. (Windows admin).

## Part 1

Filled by Prem K., Clinical Applications.

### Section A
| # | Prem's answer |
|---|---|
| A1 | eHR (Epic). Note: I listed the eHR reporting DB as a source; the analytics team uses it day to day. Split it out if it belongs on its own form. |
| A2 | Electronic health record for our hospital sites. Clinicians and nurses chart, place orders and view patient records. |
| A3 | New platform or estate |
| A4 | Prem K., Clinical Applications, prem.k@company.com |
| A5 | Left blank. Note: possibly our CMIO or clinical operations director; please confirm with Privacy. |
| A6 | Unknown |
| A7 | Company data center (Dallas). (Hesitated over "Office, plant, lab or clinical site" because users are at our hospitals; did not tick it.) |
| A8 | US only |

### Section B
| # | Prem's answer |
|---|---|
| B1 | Employees; Contractors or vendors (agency nurses, Epic support). Patients use MyChart, which I think is separate. |
| B2 | No (remote staff use VPN or Citrix) |
| B3 | No (bedside devices only send readings in) |
| B4 | Patient health data (PHI); Personal data (PII) |
| B5 | Skipped (no card data) |
| B6 | Skipped (Customers or patients not ticked in B1) |
| B7 | Highly Restricted |
| B8 | My judgement using the guide |
| B9 | Yes. TST is refreshed from a production copy a few times a year. Not sure about Training. |

### Section C
| # | Prem's answer |
|---|---|
| C1 | Compliance or audit evidence (MAIN); Investigating incidents; Operations or troubleshooting |
| C2 | Report on access to patient records for audit; alert on unusual record access (for example staff viewing many records). |
| C3 | Audit finding |
| C4 | 31 Mar 2027 |
| C5 | Pending, will send by 15 Jan 2027 |
| C6 | Will send with the reference ID. Requirement as I understand it: show that access to patient records is monitored and reviewed. |
| C7 | Not sure (I heard HIPAA means 6 years, not confirmed for logs) |
| C8, C9 | Skipped (C7 is Not sure) |

### Section D
| # | Prem's answer |
|---|---|
| D1 | Dev; Test or QA (we call it TST); Training; Prod |
| D2 | My team; Audit or compliance |
| D3 | Yes (an access report for the auditor) |

### Section E
| Source | Category (secondary) | Product | Records | Patient/personal data | Technical owner (lead) | Notes |
|---|---|---|---|---|---|---|
| eHR user access audit log | Application (Database? not sure) | Epic, version unknown | Sign-ins and sign-outs; Who viewed or changed records | Yes | Epic application analyst team, Nadia O., epic-analysts@company.com | The one audit cares about. |
| eHR application error logs | Application | Epic app and web servers | Errors and debugging; Performance and health; Not sure | Not sure | Epic application analyst team, Nadia O. | Some goes to our vendor monitoring tool. |
| eHR database audit | Database | Microsoft SQL Server 2019 | Who viewed or changed records; Admin and configuration changes | Not sure | DBA team, Suresh R., suresh.r@company.com | Suresh is checking if auditing is on. |
| eHR reporting DB | Database | Microsoft SQL Server | Not sure | Yes (copy of prod data) | DBA team, Suresh R. | Analytics team uses it and may approve changes; contact unknown. |
| eHR app servers (Windows) | Operating system or server | Windows Server | Sign-ins and sign-outs; Admin and configuration changes; Not sure | Not sure | Server/Infra team, Marcus T. | Infra may already send these to Splunk. About 40 to 50 servers (guess). |

### Acknowledgement
[x] R: I understand that logs are sent to the CDL before Splunk and that onboarding includes approval steps.

## Part 2

Shared facts: Dallas on-prem, environments Dev, TST, Training, Prod. TST holds real PHI (Prod copy about 3 times a year); Training uses Epic fictional patients only. Freeze on Epic config, SQL and Windows servers 15 Jan to 15 Mar 2027. No source runs in cloud or SaaS, so X4 is not triggered.

### Source 1: eHR user access audit log (Nadia, lead)
| # | Answer |
|---|---|
| T1 | Epic Access Log; Application; US (Dallas) |
| T1b | A central copy owned by another team (Clarity, DBA team). Source of truth is Chronicles (InterSystems IRIS, Epic ODBA team). |
| T2 | Epic November 2025 (upgrade to November 2026 in Feb 2027). Chronicles on IRIS/Linux; nightly extract to Clarity (SQL Server 2019 Enterprise), table ACCESS_LOG and related. |
| T3 | Against the Application row. Prod: Partly. Reads of patient records: Yes (always on). Sign-ins and failures: Yes. Sign-outs: Partly (timeouts not always logged). Role or permission changes: Partly (security class changes are in Epic's master file audit trail, not ACCESS_LOG; a second Clarity table). Export or bulk download, report runs, print: Partly (some metrics off). API key or token use: No (Interconnect calls not in Access Log). Event fields: user ID yes, outcome yes, source IP No (workstation ID only), timestamp with time zone No (Clarity stores local Central time). TST: Partly (same config, real PHI). Training: Partly (fictional patients). Dev: Partly (almost no users). |
| T4 | Database table (Clarity). Vendor console or integration: Epic near real-time SIEM export exists but is not licensed or built. |
| T5 | Daily batch (about 24 hours behind) |
| T6 | Database rows |
| T7 | Another tool: Imprivata FairWarning (Privacy office pulls a nightly Clarity extract). Not in Splunk. |
| T7b | Keep running. Owner: Privacy office. |
| T8 | 10 to 100 GB (Prod about 25 to 40 GB per day, 60 to 90 million events). TST and Training under 1 GB. |
| T9 | Patient ID (PAT_ID), encounter ID (CSN), MRN via join, user ID and name, workstation ID, report or activity name. Clinical and access events share the table only as activity names; no clinical content. |
| T10 | DBA team (Suresh, Clarity view and ETL window); Epic ODBA (Chronicles); Epic TS (real-time feed); Privacy office (FairWarning). |
| T11 | Change freeze (15 Jan to 15 Mar 2027); Vendor support or licence needed (Epic feed); Another team must approve (DBA for Clarity; Privacy). |
| X1 | Yes, every event has the Epic user ID. Reads are captured, not only changes. |

Central copy holder, Source 1 (Suresh, transport subset): T1 Clarity copy of the Access Log, Dallas. T1b A central copy owned by another team (mine). T4 Database table; I can expose a view that drops or hashes columns. T5 Daily batch, after the Clarity ETL (about 02:00 to 06:00 Central). T10 Epic analysts for table meaning. T11 Change freeze (Clarity is in the upgrade); Performance testing needed (read load during ETL window). Landing: on-prem SQL Server, US.

### Source 2: eHR application error logs (Nadia)
| # | Answer |
|---|---|
| T1 | Epic client and server component logs; Application; US (Dallas) |
| T1b | Each device or host |
| T2 | Epic November 2025: Hyperspace (Citrix), Hyperspace Web, Interconnect (IIS), Epic Print Service, Kuiper. Chronicles server logs belong to ODBA. |
| T3 | Against the Application row: Not applicable. These logs hold errors, not the security events the row lists. Error logging on in all four environments; debug tracing off except during Epic TS cases. |
| T4 | Files on a server (Interconnect, EPS, IIS folders); some errors go to the Windows Application log; Vendor console or integration (Epic System Pulse). |
| T5 | Real time (files), Not sure for System Pulse |
| T6 | Vendor format (plain text, XML fragments) plus Windows event log |
| T7 | Another tool: Epic System Pulse. Partly: Windows Application log is not collected by Splunk. |
| T7b | Keep running. Owner: Epic analyst team (System Pulse). |
| T8 | 1 to 10 GB; 10 to 100 GB when debug tracing is on |
| T9 | Interconnect logs can hold full HL7 or FHIR payloads (patient name, MRN, DOB, sometimes clinical notes). Error text can include patient ID and user ID. Clinical and patient events share the same files. |
| T10 | Marcus's team (servers, forwarder); Splunk team (forwarder outputs) |
| T11 | Change freeze (15 Jan to 15 Mar 2027); No new agents allowed; Other: paths change at each Epic upgrade. I recommend Deferred: low security value, high PHI risk. |
| X1 | Sometimes a user ID in error text. No record reads. |

### Source 3: eHR database audit (Suresh)
| # | Answer |
|---|---|
| T1 | SQL Server Audit on the Clarity and integration instances; Database; US (Dallas) |
| T1b | Each device or host (2-node Always On group) |
| T2 | SQL Server 2019 Enterprise CU22. Note: the core Epic patient database is IRIS (ODBA), not SQL Server. |
| T3 | Against the Database row. Prod: Partly. Logins success and failure: Yes. Privilege and role changes: Yes. Audit configuration changes: Yes. Schema changes (DDL): No. Access to sensitive tables: No, deliberately off (nightly ETL performance). TST: No (error log and default trace only; real PHI). Dev: No. Training: no Clarity instance. |
| T4 | Files on a server (.sqlaudit, read with sys.fn_get_audit_file). Could switch target to Windows Security log for the existing forwarder. |
| T5 | Within an hour (file rollover) or Real time if moved to Windows log |
| T6 | Vendor format (binary .sqlaudit); Windows event log if retargeted |
| T7 | No. Local files roll over after about 10 to 14 days. |
| T8 | Under 1 GB today. 10 to 100 GB if SELECT auditing on Clarity tables is required. |
| T9 | Statement text (can include WHERE PAT_ID or MRN values), server principal, client host, application name. |
| T10 | Marcus's team (GPO "Generate security audits" if retargeted); Epic analysts (which tables are sensitive). |
| T11 | Change freeze (15 Jan to 15 Mar 2027); Performance testing needed (TST first); Another team must approve (CAB). |
| X1 | Partly. Epic and ETL connect through service accounts, so end users are not attributed. Reads are not captured. |

### Source 4: eHR reporting DB (Suresh)
| # | Answer |
|---|---|
| T1 | EHR_Analytics; Database; US (Dallas). Note: the analytics team approves changes, so by the form's rule they are the lead, not me. |
| T1b | Each device or host |
| T2 | SQL Server 2017 Standard, single instance. Upgrade planned for 2027, not scheduled. |
| T3 | Against the Database row. Prod: No. Only SQL error log (failed logins) and the default trace (some DDL and role changes, rolls over within days). No other environments. |
| T4 | Files on a server (if SQL Server Audit is enabled); Database table. Not sure what the analytics team allows. |
| T5 | Not sure |
| T6 | Not sure |
| T7 | No |
| T7b | Skipped |
| T8 | Under 1 GB for logins and permission changes; much more with query auditing (about 50 analysts plus Power BI service accounts). |
| T9 | Ad hoc statement text often filters on names and MRNs; principal name; client host. |
| T10 | Analytics team (owner, contact unknown) |
| T11 | Another team must approve (analytics team); Other: Standard Edition 2017 database-level audit support to be confirmed; Change freeze (same window). |
| X1 | Partly. Analysts use named logins, but Power BI uses shared service accounts. Reads not captured. |

### Source 5: eHR app servers, Windows (Marcus)
| # | Answer |
|---|---|
| T1 | Epic Windows servers; Operating system or server; US (Dallas) |
| T1b | A log collector or forwarder (Splunk Universal Forwarder) |
| T2 | Windows Server 2019 and 2022 on VMware |
| T3 | Against the Windows row (checked auditpol on one server per environment). 4624, 4625, 4672, 4720, 4728, 4732, 4719, 1102: Yes in all environments. 4688: Partly (on, but without command line). Collection: Prod and TST Yes; Dev and Training logged on host but not forwarded. Overall: Prod Partly, TST Partly, Dev Partly, Training Partly. |
| T4 | Already sent by an agent (Splunk UF 9.1, deployment server owned by the Splunk team); CrowdStrike Falcon also installed. |
| T5 | Real time |
| T6 | Windows event log |
| T7 | Splunk (index wineventlog, Security and System logs); Partly: Prod and TST only, Application log not collected. |
| T7b | Not sure. Owner: Splunk platform team. Risk of duplicate events if both feeds run. |
| T8 | 10 to 100 GB (Prod Security log about 30 GB per day, Citrix is noisy) |
| T9 | User names, workstation and client names. Turning on command line in 4688 could expose file paths with patient names. Application log can carry Epic error text with patient IDs. |
| T10 | Splunk platform team (forwarder outputs) |
| T11 | Change freeze (15 Jan to 15 Mar 2027); No new agents allowed (only UF and CrowdStrike); Another team must approve (Splunk team). |
| X2 | 46 hosts: Dev 6, TST 8, Training 4, Prod 28. Windows Server 2019 and 2022 (Citrix, IIS, EPS, Kuiper, SQL). |

## Feedback

### Prem (requestor)
- **Confusing or unanswerable:** A7: our hospitals are our own sites, not "customer sites", and the system runs in the data center; unclear what to tick. E category: access audit as Application or Database is a guess. E technical owner rule ("team that approves configuration changes") worked for four sources; for the reporting DB I still do not know who approves. C7 guide only mentions PCI; a healthcare hint (or "CDL confirms HIPAA with Legal") would help.
- **Resolved since v3:** A5 now optional with Privacy fallback (my biggest v3 worry). C6 accepts "will send with the reference ID". Copy on Part 2 and chasing after 5 days are now promised.
- **Unnecessary:** B8 still odd when the answer is "me, using your guide". B6 was skipped, which is fine.
- **Missing:** timeline, cost and whether my team gets Splunk access are still "to be confirmed". I cannot tell the auditor if 31 Mar 2027 is realistic.
- **Catalogue:** not shown to me (not needed).
- **Time and confidence:** about 18 minutes (v3: 15), confidence about 82% (v3: about 80%). A to D about 88%, E about 70%. Extra time came from the category dropdowns and the new B and C questions.

### Nadia (Epic analyst)
- **Confusing:** Source 1 spans three teams (Epic, ODBA, DBA). T1b "central copy owned by another team" plus the transport subset finally makes this workable, but who is lead is still my guess.
- **Catalogue for T3:** helped a lot for Source 1: "reads, not only changes" matches the audit need exactly, and the per-event fields exposed two real gaps (no source IP, no time zone). Not helpful for Source 2: the Application row lists security events only, so error logs can only be "Not applicable". Suggest the catalogue say error and debug logs are out of scope unless justified. "API key or token use" does not map to the Epic Access Log.
- **Unnecessary:** X1 for error logs; T6 for Source 1 (always database rows).
- **Missing:** local retention or backfill window; sample rows or schema doc; a field for the ODBA (Chronicles) contact (T10 carried it).
- **Resolved since v3:** T5 "Daily batch", multi-select T7 with Partly, T11 licence option.
- **Time and confidence:** Source 1 18 min (80%), Source 2 12 min (80%). v3: 20 and 25 min.

### Suresh (DBA)
- **Confusing:** T4 still overlaps for SQL Audit (file, table or Windows log are all possible); the catalogue's preferred pattern ("native audit to a table or file") settled it. Source 4: by the form's own rule the analytics team should answer; Part 2 needs a "not the right owner, redirect to" option.
- **Catalogue for T3:** helped: per-item check showed Prod meets 3 of 5 events, and DDL is a cheap fix. But "access to tables holding sensitive data" means SELECT auditing on Clarity, which I would push back on for performance; the catalogue should say who names the sensitive tables and that read auditing may come from the application (Epic Access Log) instead. Status "draft" made me unsure if it is final.
- **Unnecessary:** T6 for SQL; T1 region for a single site.
- **Missing:** service account and permissions needed (read on Clarity, VIEW SERVER STATE); local retention (10 to 14 days limits backfill); CR system or queue name.
- **Resolved since v3:** edition in T2, per-environment T3, performance testing option in T11, transport subset for Clarity.
- **Time and confidence:** Source 3 12 min (85%), Source 4 15 min (55%, still waiting on analytics team), Clarity transport subset 5 min (90%). v3: 10 and 15 min.

### Marcus (Windows admin)
- **Confusing:** T7b: the feed belongs to the Splunk team, so I can only answer "Not sure".
- **Catalogue for T3:** the biggest improvement. Event IDs gave me a checklist; I ran auditpol and answered with certainty. The only gap is 4688 command line, and the catalogue does not mention that turning it on may expose patient names in paths; add a privacy note.
- **Unnecessary:** none.
- **Missing:** whether Dev and Training are in scope; network path from servers to the CDL collector; which Splunk index and app to reuse (I added it in T7).
- **Time and confidence:** 15 min (90%). v3: 15 min.

### Comparison with v3
| Role | v3 time | v5 time | v3 confidence | v5 confidence |
|---|---|---|---|---|
| Prem (Part 1) | 15 min | 18 min | about 80% | about 82% |
| Technical owners, 5 sources | 85 min | 72 min (77 with Clarity transport subset) | not recorded | about 78% average (55% to 90%) |

Net: v5 fixes most v3 technical owner complaints (edition, per-environment T3, daily batch, partial T7, licence and performance options, central copy route). The catalogue turned T3 from opinion into a checklist for Database and Windows, and confirmed Source 2 has little security value. Remaining gaps: no redirect option when the named owner is wrong, no backfill or retention question, no service account or network path question, catalogue silent on error logs and on PHI side effects of its own targets, and Part 1 timeline, cost and access placeholders.
