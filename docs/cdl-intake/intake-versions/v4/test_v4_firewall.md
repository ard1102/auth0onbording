# CDL Intake v4 test: Corporate Palo Alto firewalls (role-play)

Simulated respondents:
- **Requestor (Part 1): Greg H.**, Network Infrastructure Manager, Global Network Services. Knows the estate and sites; not a logging or privacy expert.
- **Technical owner (Part 2): Anika V.**, Senior Firewall Engineer, Network Security Engineering. Consulted **Splunk team (Dev L., Splunk platform engineer)** on the existing feed.

Invented estate (internally consistent): 21 sites (13 US, 8 EU: Ireland, Germany, Netherlands, Belgium, Italy). 58 firewalls, 29 HA pairs: 36 perimeter (PA-3440/PA-5420 at sites), 16 data center (PA-5450 in Chicago, Dallas, Dublin, Frankfurt DCs), 6 internet edge with GlobalProtect gateways (PA-5420). Panorama M-600 HA pair in Chicago manages all; Dedicated log collectors: 4 M-600 in US (Chicago, Dallas), 2 M-600 in EU (Frankfurt). PAN-OS 10.2.x and 11.1.x mix. About 9,500 GlobalProtect users. Today: traffic and threat logs from US collectors go to Splunk (US) by syslog from Panorama; EU collectors send threat logs only, also to Splunk US. Some high volume rules have logging off. Year end change freeze 15 Dec 2026 to 8 Jan 2027, plus quarter end freezes.

## Part 1

### Section A
| # | Answer |
|---|---|
| A1 | Corporate firewalls (Palo Alto Networks, all sites, including Panorama) |
| A2 | Perimeter, internet edge and data center firewalls for all US and EU sites, plus remote access VPN (GlobalProtect). Every employee, site and data center depends on them for connectivity and segmentation. |
| A3 | New platform or estate. (Note: traffic and threat logs already go to Splunk; not sure if that counts as "already in the CDL". I assume not.) |
| A4 | Greg H., Global Network Services, greg.h@corp.example |
| A5 | Blank (not sure who approves sharing network logs, maybe the CISO or Privacy) |
| A6 | Unknown |
| A7 | Company data center; Office, plant, lab or clinical site |
| A8 | Both US and EU |

### Section B
| # | Answer |
|---|---|
| B1 | Employees; Contractors or vendors; Other systems or devices only. (Note: nobody "uses" a firewall, but all employee and contractor traffic passes through it, and VPN users sign in to it. Admins log in to manage it.) |
| B2 | Yes (perimeter and internet edge) |
| B3 | No. (Medical device traffic from labs passes through, but the guidance says that does not count.) |
| B4 | Personal data (PII); Credentials or secrets; Not sure. (Usernames and IPs for sure. VPN sign-ins. Not sure whether URLs could include patient data.) |
| B5 | Not sure |
| B6 | Not applicable (B5 not answered) |
| B7 | No. (We have a lab pair with test traffic only. "No such environments" was also close.) |

### Section C
| # | Answer |
|---|---|
| C1 | Alerts on threats (main); Investigating incidents; Compliance or audit evidence; Keeping logs longer than today. (Panorama only keeps about 30 days of traffic logs.) |
| C2 | Audit finding |
| C3 | 2027-06-30 |
| C4 | Pending, will send by 2027-01-15 |
| C5 | Internal Audit (owner on the IT General Controls team). EU firewall traffic logs are not in central monitoring and firewall logs are not kept 12 months. |
| C6 | Up to 1 year. (Audit said "at least 12 months". Not sure if that means "Up to 1 year" or "1 to 3 years".) |
| C7 | Audit finding |

### Section D
| # | Answer |
|---|---|
| D1 | Prod; Other: Lab (one PA-440 pair, not connected to prod traffic) |
| D2 | Yes (network topology and HA design docs; nothing about logging) |
| D3 | SOC only; My team (NOC uses logs for troubleshooting today in Panorama); Not sure (maybe Audit) |

### Section E
| Source name | Category | Product | Records | Personal data? | Technical owner | Notes |
|---|---|---|---|---|---|---|
| Firewall traffic logs | Network or security device | Palo Alto PA-3400/5400 series, PAN-OS 10.2/11.1, via Panorama | Network traffic or connections | Yes | Anika V., Network Security Engineering, anika.v@corp.example | Splunk team (Dev L.) runs current syslog feed. Very high volume. |
| Firewall threat logs (incl. URL filtering, WildFire, file blocking) | Network or security device | Same | Security alerts; DNS or web requests | Yes | Anika V. | Partly in Splunk today |
| Firewall and Panorama system and config logs | Network or security device | Same plus Panorama M-600 | Admin and configuration changes; Performance and health; Sign-ins and sign-outs | Not sure | Anika V. | |
| GlobalProtect VPN logs | Network or security device (unsure, maybe Identity) | GlobalProtect on PA-5420 gateways | Sign-ins and sign-outs | Yes | Anika V.; NOC handles day to day user issues | Not sure if this is separate from system logs |
| Others? (User-ID, decryption, HIP) | Not sure | Same | Not sure | Not sure | Anika V. | Anika to confirm if needed |

### Acknowledgement
[x] I understand that logs are sent to the CDL before Splunk and that onboarding includes approval steps.

## Part 2

Shared answers (Anika V., with Dev L. for T7/T10): environments are Prod and Lab only. All collection is from Panorama log collectors (6 total: 4 US, 2 EU in Frankfurt), not from each firewall. Year end freeze 15 Dec 2026 to 8 Jan 2027; quarter end freezes last 2 weeks of Mar, Jun, Sep.

### Source 1: Firewall traffic logs
| # | Answer |
|---|---|
| T1 | Firewall traffic logs, Network or security device, Panorama log collectors (US and EU) |
| T2 | Palo Alto PA-3440, PA-5420, PA-5450; PAN-OS 10.2.9 and 11.1.4; Panorama M-600 on 11.1.4 |
| T3 | Prod: Partly (log at session end on most rules; logging off on about 40 high volume DC rules such as backup, storage replication, and intrazone default). Lab: Yes. Did not see the "target settings" referred to, so answered against current state. |
| T4 | Syslog (from Panorama log collectors, TCP 514 today, TLS possible); API (Panorama XML API, not suited to this volume); Vendor console or integration (Strata Logging Service, not licensed) |
| T5 | Real time |
| T6 | Syslog text (PAN-OS CSV inside syslog). CEF or LEEF possible via custom format. |
| T7 | Splunk; Partly: US collectors only. EU traffic not sent anywhere central. |
| T8 | Over 100 GB (Dev L.: about 280 GB/day from US today; Anika estimates EU adds 120 to 150 GB/day; enabling the 40 disabled rules could add 200+ GB/day) |
| T9 | Source user (User-ID, AD username), source IP (workstation, VPN pool IP tied to a user), destination IP and hostname. No payload. |
| T10 | Splunk team (current syslog destinations, heavy forwarders, existing Palo Alto TA); Firewall change board for Panorama server profile changes |
| T11 | Change freeze (15 Dec 2026 to 8 Jan 2027; quarter end freezes); Performance testing needed (log collector CPU when adding a syslog destination); Another team must approve: Firewall change board, and Splunk team if we change the existing feed |
| X3 | 58 firewalls (29 HA pairs) at 21 sites: 13 US, 8 EU; segments: internet edge, site perimeter, DC core and DMZ. Traffic logging on most rules, off on about 40 high volume DC rules and intrazone/interzone default rules. Log forwarding profiles differ by device group. |

### Source 2: Firewall threat logs (incl. URL filtering, WildFire, file, data filtering)
| # | Answer |
|---|---|
| T1 | Firewall threat logs, Network or security device, Panorama log collectors |
| T2 | Same as Source 1; Threat Prevention, Advanced URL Filtering and WildFire licences on all perimeter and edge devices, not on DC devices |
| T3 | Prod: Yes on perimeter and edge; Partly on DC (no URL or WildFire licence). Lab: Yes. |
| T4 | Syslog (Panorama); API (Panorama) |
| T5 | Real time (WildFire verdicts can arrive minutes later) |
| T6 | Syslog text (PAN-OS CSV) |
| T7 | Splunk: US and EU threat subtype both sent, to Splunk US. URL filtering logs: US only. |
| T8 | 10 to 100 GB (about 35 GB/day, mostly URL logs) |
| T9 | Source user, source IP, full URL (can include query strings with names, emails or tokens), file names, email sender and recipient (WildFire email links), data filtering matches |
| T10 | Splunk team |
| T11 | Change freeze (as above); Another team must approve: Firewall change board. SSL decryption is only on some URL categories, which limits URL detail. |
| X3 | 42 perimeter and edge devices log threats; 16 DC devices log threat (IPS) only. URL logging is on for all allowed categories except Health and Finance (excluded for privacy years ago). |

### Source 3: Firewall and Panorama system and config logs
| # | Answer |
|---|---|
| T1 | System, config and authentication logs, Network or security device, Panorama and log collectors |
| T2 | As above, plus Panorama M-600 HA pair (11.1.4) |
| T3 | Prod: Yes. Lab: Yes. |
| T4 | Syslog (Panorama, system and config can be sent from Panorama itself) |
| T5 | Real time |
| T6 | Syslog text |
| T7 | No (only in Panorama, 90 days) |
| T8 | Under 1 GB |
| T9 | Admin usernames, admin source IPs. Config diffs can include object names; shared secrets are masked. |
| T10 | None |
| T11 | Change freeze |
| X3 | All 58 firewalls plus Panorama. Not applicable to rules. |

### Source 4: GlobalProtect VPN logs
| # | Answer |
|---|---|
| T1 | GlobalProtect logs, Network or security device (Identity also fits), 6 internet edge gateways (3 US, 3 EU) and portal |
| T2 | GlobalProtect 6.2 agent; gateways PA-5420 on PAN-OS 11.1.4; SAML auth to Entra ID |
| T3 | Prod: Yes. Lab: No (no GlobalProtect in lab). |
| T4 | Syslog (Panorama, GlobalProtect log type) |
| T5 | Real time |
| T6 | Syslog text |
| T7 | No (Entra ID sign-in logs already in Splunk cover the SAML part only) |
| T8 | 1 to 10 GB (about 2 GB/day) |
| T9 | Username, public home IP and geolocation, device name, host ID, client OS, assigned VPN IP |
| T10 | Identity team (Entra ID app owner) if correlation with sign-in logs is wanted |
| T11 | Change freeze |
| X3 | 6 gateways (Chicago, Dallas, Phoenix, Dublin, Frankfurt, Amsterdam), about 9,500 users. Not applicable to rules. |

Not submitted as sources (Anika note): User-ID, HIP match, decryption and tunnel logs exist; low value or high volume, ask CDL if wanted.

## Feedback

### Requestor (Greg H.)
- **Confusing or unanswerable:** A3 when part of the data already goes to Splunk (is that "in the CDL"?). A5 data owner for network logs: no obvious owner. B1 "uses or connects" does not fit infrastructure that traffic passes through. B4 about what the firewall "sees": everything crosses it, so is that all data types? B7 for one lab pair: "No" vs "No such environments". C6 buckets: "at least 12 months" fits two options.
- **Irrelevant for network gear:** B3 (quick No, fine thanks to the clarifier), B7, D2 mostly.
- **Missing:** Ask whether some logs are already sent to Splunk and whether the existing feed must stay running (cutover). EU works council or employee monitoring consent for logging named employees' traffic and URLs. Count of devices and sites at Part 1 level (helps triage before Part 2).
- **Category fit:** Section E category worked for traffic, threat and system logs. GlobalProtect was unclear (Network or Identity). Did not know which "other" log types exist; listing them was guesswork.
- **Time and confidence:** 20 minutes. Confidence 70% (low on B4, B5, C4/C5, A5).

### Technical owner (Anika V.)
- **Confusing or unanswerable:** T3 refers to "target settings pre-filled by the CDL team" that were not present. T1 "system it is collected from": device vs Panorama vs log collector is ambiguous for this architecture. T7 needed free text to explain US vs EU split; the multi-select alone loses this. T8 buckets: "Over 100 GB" hides a 280 vs 600 GB difference that matters for licensing and cost.
- **Irrelevant for network gear:** T6 options mostly fine; T9 example "query text" and "patient ID" not relevant; X3 "all rules or only some" irrelevant for system and GlobalProtect sources.
- **Missing (matters for firewalls):** collection point (each device, Panorama, log collectors, Strata Logging Service) and where collectors sit (EU collectors in Frankfurt but current EU threat feed goes to Splunk US: a residency issue the form did not surface); which log subtypes are wanted (traffic, threat, URL, WildFire, User-ID, HIP, decryption, tunnel); log at session start vs end; HA pair counting and duplicate logs; syslog transport (UDP, TCP, TLS) and format (default CSV vs custom); time zone and NTP; existing Splunk TA and parsing dependencies; whether the CDL replaces or runs in parallel with the current Splunk feed (Splunk team needs this); licence dependent log types (URL, WildFire not on DC devices); privacy carve outs already in place (Health and Finance URL categories excluded).
- **Category fit:** Network or security device fitted Sources 1 to 3. X3 is a good start but too short: one question covering device count, sites and rule logging leaves collection point and subtypes out. GlobalProtect fits partly; an Identity-style question (sign-ins with user ID) was more useful than X3.
- **Time and confidence:** about 45 minutes total for 4 sources (included a 15 minute check with Dev L. on the Splunk feed and volume). Confidence 80% (volume and EU traffic estimates are rough).
