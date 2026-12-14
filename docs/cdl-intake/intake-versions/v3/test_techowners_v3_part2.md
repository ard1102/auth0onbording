# CDL Intake v3, Part 2: eHR (Epic) technical owner submission

Respondents (simulated):
- **Nadia O.**, Epic Application Analyst, Security and Access team (Clinical Applications). Answers for: Epic access audit, Epic error and debug logs.
- **Suresh R.**, Senior DBA, Database Services. Answers for: SQL Server DB audit, reporting DB.
- **Marcus T.**, Windows Server Engineer, Server/Infra team. Answers for: Windows app servers.

Shared: Dallas on-prem data center, environments Dev, TST, Training, Prod. TST is refreshed from a Prod copy about 3 times a year (real PHI). Training uses Epic's fictional training patients only.

## Part 2 answers

### Source 1: Epic access audit (Nadia)
| # | Answer |
|---|---|
| T1 | eHR user access audit log (Epic Access Log) |
| T2 | Epic, version November 2025 (upgrade to November 2026 planned for Feb 2027). Access Log lives in Chronicles (Epic's operational DB, InterSystems IRIS on Linux, run by the Epic ODBA team, not us). Extracted nightly to Clarity (SQL Server 2019), table ACCESS_LOG and related tables. |
| T3 | Yes, fully. Access logging is always on in Epic and cannot be turned off. Detail level for some activities (for example report runs, print) is set per metric and a few are off. |
| T4 | Database table (Clarity, nightly batch, about 24 hours behind). Vendor integration: Epic has a near real-time SIEM/audit export feed, but we have not licensed or built it; needs Epic TS and an Epic project. |
| T5 | Database rows (Clarity). Vendor format if the Epic feed is built. |
| T6 | Prod, TST, Training. Dev has logging but almost no users. |
| T7 | Another tool: Imprivata FairWarning (privacy monitoring) pulls a nightly Clarity extract for the Privacy office. Not in Splunk. |
| T8 | 10 to 100 GB (Prod estimate about 25 to 40 GB per day: roughly 60 to 90 million access events). TST and Training under 1 GB. |
| T9 | Patient ID (PAT_ID), MRN via join, encounter ID (CSN), user ID and name, workstation ID, accessed activity/report name. Patient name is not in the raw table but every report we run joins it in. |
| T10 | Not in Epic itself. For the Clarity route, Suresh could build a view that drops or hashes columns. Unknown for the Epic feed. |
| T11 | Epic upgrade freeze on Epic config from 15 Jan to 15 Mar 2027. The near real-time feed needs Epic TS involvement and likely license review (months). Clarity route depends on Suresh (DBA) and the Clarity ETL window. FairWarning already uses this data: Privacy office should be in the loop. |

### Source 2: Epic error and debug logs (Nadia)
| # | Answer |
|---|---|
| T1 | eHR application error logs (Epic client and server component logs) |
| T2 | Epic November 2025: Hyperspace (on Citrix), Hyperspace Web, Interconnect (web services, on Windows/IIS), Epic Print Service, Kuiper. Chronicles server logs (IRIS on Linux) are ODBA's, not mine. |
| T3 | Partly. Error logging on everywhere; verbose/debug tracing only turned on temporarily when troubleshooting with Epic TS. |
| T4 | Files on a server (Interconnect and EPS log folders, IIS logs). Some errors also go to the Windows Application event log. Vendor integration: Epic System Pulse collects health and some errors. |
| T5 | Vendor format (mixed plain text, XML snippets), plus Windows event log. Not consistent across components. |
| T6 | Dev, TST, Training, Prod |
| T7 | Another tool: Epic System Pulse (Epic's monitoring, the "vendor monitoring tool" Prem mentioned). Not Splunk. |
| T8 | 1 to 10 GB normally. Can spike to 10 to 100 GB when debug tracing is on. |
| T9 | Interconnect logs can hold full request/response payloads (HL7/FHIR) with patient name, MRN, DOB, sometimes clinical notes. Error text can include patient ID and user ID. Mixed with access info in places, as Prem suspected. |
| T10 | No. Epic has no reliable scrubbing for these files. Would need to happen in the pipeline. |
| T11 | Same Epic freeze. File paths differ per component and version, they move at upgrade. Agents on Epic servers are Marcus's call (see Source 5). Honestly unsure these are worth security monitoring vs the PHI risk. |

### Source 3: SQL Server DB audit (Suresh)
| # | Answer |
|---|---|
| T1 | eHR database audit |
| T2 | Microsoft SQL Server 2019 Enterprise CU22, Always On availability group (2 nodes Prod). Instances: Clarity (Epic reporting DB) and two integration DBs. Note: the core Epic patient database is NOT SQL Server; it is IRIS, owned by ODBA. |
| T3 | Partly. Prod only: SQL Server Audit server spec for failed and successful logins, role/permission changes, audit changes (enabled 2024 after an earlier audit). No database-level spec (SELECT/UPDATE on tables) because of performance impact on the nightly Clarity ETL. TST and Dev: only the default trace and error log. |
| T4 | Files on a server (.sqlaudit files on local disk, readable with sys.fn_get_audit_file). Could switch the audit target to the Windows Security or Application log, which Marcus's Splunk forwarder would then pick up. |
| T5 | Not sure for transport: binary .sqlaudit today, Windows event log if we switch target. |
| T6 | Prod (audit). Dev, TST only basic error logs. |
| T7 | No. Files roll over after 20 x 100 MB, about 10 to 14 days locally. |
| T8 | Under 1 GB today. If you want SELECT auditing on Clarity tables: 10 to 100 GB and I would push back. |
| T9 | statement text field (can include WHERE PAT_ID = or MRN values), server principal name, client host, application name. |
| T10 | Partly: I can choose which actions are audited, but cannot mask statement text. Answered No. |
| T11 | Change to audit spec needs a CR and CAB approval, plus a performance test in TST. Moving audit target to Windows log needs Marcus's team (GPO for "Generate security audits"). DB servers are inside the Epic freeze window too because Clarity is part of the upgrade. |

### Source 4: Reporting DB (Suresh)
| # | Answer |
|---|---|
| T1 | eHR reporting DB (EHR_Analytics) |
| T2 | Microsoft SQL Server 2017 Standard, single instance, Dallas. Refreshed nightly from Clarity (full PHI). Analytics team has db_owner; we patch and back up. SQL 2017 upgrade planned for 2027, not scheduled. |
| T3 | No. Only SQL error log (failed logins) and default trace. |
| T4 | Files on a server (if we enable SQL Server Audit), Database table. Not sure what the analytics team would allow. |
| T5 | Not sure (same options as Source 3) |
| T6 | Prod only |
| T7 | No |
| T8 | Not sure. Under 1 GB for logins and permission changes; much more if query auditing, about 50 analysts plus Power BI service accounts run queries all day. |
| T9 | Statement text (ad hoc analyst queries often filter on names and MRNs), principal name, client host. |
| T10 | No |
| T11 | Owner question: analytics team approves changes, not me. Standard Edition 2017 supports server-level audit only on our version, database-level audit spec support should be confirmed. Shared Power BI service accounts make "who accessed" hard to attribute. |

### Source 5: Windows app servers (Marcus)
| # | Answer |
|---|---|
| T1 | eHR app servers (Windows) |
| T2 | About 46 Windows Server VMs (2019 and 2022) on VMware: Citrix servers for Hyperspace, Interconnect/IIS, EPS, Kuiper, plus the SQL servers above. Dev 6, TST 8, Training 4, Prod 28. |
| T3 | Yes, fully for the corporate baseline audit policy (logon, account management, policy change, process creation without command line). Not sure if that meets your needs. |
| T4 | Already sent by an agent: Splunk Universal Forwarder 9.1, managed by the Splunk platform team's deployment server. CrowdStrike Falcon also on all of them. |
| T5 | Windows event log |
| T6 | Dev, TST, Training, Prod |
| T7 | Splunk: Security and System logs to index wineventlog, Prod and TST only. Application log not collected. Dev and Training not forwarded. |
| T8 | 10 to 100 GB (Citrix servers are noisy, about 30 GB per day for Prod Security log) |
| T9 | Usernames, workstation and client names. Application log can hold Epic error text with patient IDs (Source 2). Process command lines are off today; if turned on they could include file paths with patient names in exports. |
| T10 | No at the forwarder in practice; filtering is done centrally by the Splunk team. |
| T11 | No new agents on Epic servers: Epic's server spec and our standard allow only UF and CrowdStrike. Any change to UF outputs (to send to CDL) goes through the Splunk team, not me. Freeze 15 Jan to 15 Mar 2027 covers these servers. Duplicate risk: if CDL also collects, Splunk may get the same events twice. |

## Technical owner feedback

### 1. Unclear or could not answer
- **Nadia:** T1 assumes one source equals one system. The access log lives in Epic but is collected from Clarity, which Suresh owns, so who answers? T4 has no option for "batch, a day behind" vs real time, which matters most here. T7 single choice: my error logs go to System Pulse and some via Windows into Splunk. T10 "the system": Epic, or the database it lands in?
- **Suresh:** T2 asks the engine but not edition; Standard vs Enterprise changes what audit can do. T3 "switched on" for which environment? Prod partly, others no; I needed a per-environment answer. T4 options overlap for SQL (files vs table vs event log are all possible). T8 depends entirely on what you want audited, which you have not told me. "Reporting DB" ownership: I run it, the analytics team owns it; they should answer T3 and T11.
- **Marcus:** T3 "fully" against what? Give a target (for example required event IDs). T7 should allow partial (some logs, some environments). T9 is hard for an infra person; I do not know what Epic writes to the Application log.

### 2. Missing questions the CDL team will obviously need
- Server/host count and names per environment, and which ones are in scope.
- Network path: where would a collector sit, firewall rules, does data leave the Epic VLAN.
- Service account and permissions needed (for example read on Clarity, VIEW SERVER STATE).
- Acceptable latency (nightly batch vs near real time), and local retention today (SQL audit files roll over in about 2 weeks, so backfill is limited).
- Whether turning on more audit has a performance or license cost, and who approves it (CAB, Epic TS, analytics team).
- Change freeze and maintenance windows, and the CR system/queue name.
- Existing collection to avoid duplicates (Splunk index name, owner, existing consumers like FairWarning).
- Sample logs or a schema doc we can share, and timestamp/time zone format.
- Epic-specific: is Epic TS or a licensed Epic feature needed. Who is the ODBA contact for Chronicles/IRIS (not on the form at all).

### 3. Time taken per source
| Source | Time | Note |
|---|---|---|
| Epic access audit | 20 min | Had to check with Suresh about Clarity tables and with Privacy about FairWarning |
| Epic error and debug logs | 25 min | Walked file paths on two servers; volume is a guess |
| SQL Server DB audit | 10 min | Ran a query to check audit specs per instance |
| Reporting DB | 15 min | Had to ask the analytics team; no reply yet on T11 |
| Windows app servers | 15 min | Checked deployment server classes with the Splunk team |

The "about 5 minutes per source" estimate is realistic only for owners who already know the answer; plan for 15 to 25.

### 4. Concerns
- **PHI in logs:** Interconnect debug logs and SQL statement text can contain full patient identifiers and clinical content. Nobody here can mask at source; it must be handled in the pipeline and approved by Privacy before any feed starts. Nadia recommends excluding debug tracing entirely.
- **Real PHI in TST:** TST access logs and DB logs carry real patient data; treat as Prod for privacy.
- **Change freeze:** Epic upgrade freeze 15 Jan to 15 Mar 2027 covers Epic config, SQL servers and Windows servers. Only about 2 weeks remain before Prem's 31 Mar audit date. Interim evidence (FairWarning reports from Clarity) should be raised with the auditor now.
- **Agent installs:** No new agents on Epic servers. Reuse the existing Splunk UF or pull from Clarity; both need other teams (Splunk team, DBA).
- **Performance:** SELECT-level SQL auditing on Clarity or the reporting DB could break the nightly ETL. Needs a TST performance test first.
- **Ownership:** Access audit (the one audit cares about) depends on three teams (Epic, ODBA, DBA). Suggest one named lead for that source.
