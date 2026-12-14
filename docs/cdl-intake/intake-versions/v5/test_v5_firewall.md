# CDL Intake v5 test: Corporate Palo Alto firewalls (role-play)

Same simulated respondents, facts and knowledge limits as the v4 test:
- **Requestor (Part 1): Greg H.**, Network Infrastructure Manager, Global Network Services. Knows the estate and sites; not a logging or privacy expert.
- **Technical owner (Part 2): Anika V.**, Senior Firewall Engineer, Network Security Engineering (approves Panorama config changes).
- **Central copy and transport owner: Dev L.**, Splunk platform engineer (Splunk US). Answers the transport subset for the existing feed.

Estate: 58 firewalls (29 HA pairs) at 21 sites (13 US, 8 EU). Panorama M-600 HA pair in Chicago; log collectors 4 in US (Chicago, Dallas), 2 in EU (Frankfurt). PAN-OS 10.2.x and 11.1.x. About 9,500 GlobalProtect users. Today: US traffic and threat logs, plus EU threat logs, go by syslog to Splunk US; EU traffic goes nowhere central. About 40 high volume DC rules have logging off. Freeze 15 Dec 2026 to 8 Jan 2027, plus quarter end freezes.

## Part 1

### Section A
| # | Answer |
|---|---|
| A1 | Corporate firewalls (Palo Alto Networks, all sites, including Panorama and log collectors) |
| A2 | Perimeter, internet edge and data center firewalls for all US and EU sites, plus GlobalProtect remote access VPN. Every employee, site and data center depends on them. |
| A3 | New platform or estate. (Clear now: the option says "already in the CDL", and we are in Splunk, not the CDL.) |
| A4 | Greg H., Global Network Services, greg.h@corp.example |
| A5 | Blank (no obvious data owner for network logs; left for CDL to confirm with Privacy, as the form allows) |
| A6 | Unknown |
| A7 | Company data center; Office, plant, lab or clinical site |
| A8 | Both US and EU |

### Section B
| # | Answer |
|---|---|
| B1 | Employees; Contractors or vendors. (Used the network device note: answered for traffic passing through. VPN users and admins also sign in.) |
| B2 | Yes |
| B3 | No |
| B4 | Personal data (PII); Credentials or secrets; Not sure. (Usernames, IPs, URLs. Not sure if URLs to patient portals count as PHI.) |
| B5 | Skipped (B4 has no card data) |
| B6 | Skipped (B1 has no customers or patients) |
| B7 | Not sure |
| B8 | Skipped |
| B9 | No (lab pair carries test traffic only) |

### Section C
| # | Answer |
|---|---|
| C1 | Alerts on threats (main); Investigating incidents; Compliance or audit evidence; Keeping logs longer than today (Panorama keeps about 30 days of traffic) |
| C2 | Alert on outbound connections to known bad destinations; 12 months of firewall logs from all sites for audit |
| C3 | Audit finding |
| C4 | 2027-06-30 |
| C5 | Pending, will send by 2027-01-15 |
| C6 | Internal Audit, IT General Controls team. Requires EU firewall traffic in central monitoring and firewall logs kept at least 12 months. |
| C7 | 12 months (audit says "at least 12 months"; picked 12 months, less ambiguous than v4) |
| C8 | 3 months (followed the PCI guide; audit did not say) |
| C9 | Audit finding |

### Section D
| # | Answer |
|---|---|
| D1 | Prod; Lab or bench (one PA-440 pair) |
| D2 | SOC only; My team (NOC troubleshooting); Audit or compliance. (Ticked "SOC only" plus others, which contradicts itself.) |
| D3 | No |

### Section E
| Source name | Category | Secondary | Product | Records | Personal data? | Technical owner | Notes |
|---|---|---|---|---|---|---|---|
| Firewall traffic logs | Network or security device | | Palo Alto PA-3400/5400, PAN-OS 10.2/11.1, via Panorama | Network traffic or connections | Yes | Anika V., Network Security Engineering, anika.v@corp.example | Splunk team (Dev L.) holds a copy in Splunk today, not sure which sites. 58 firewalls, 21 sites. Very high volume. |
| Firewall threat logs (incl. URL, WildFire) | Network or security device | | Same | Security alerts; DNS or web requests | Yes | Anika V. | Partly in Splunk today (Dev L.) |
| Firewall and Panorama system and config logs | Network or security device | | Same plus Panorama M-600 | Admin and configuration changes; Sign-ins and sign-outs; Performance and health | Not sure | Anika V. | |
| GlobalProtect VPN logs | Network or security device | Identity | GlobalProtect on PA-5420 gateways | Sign-ins and sign-outs | Yes | Anika V. | NOC handles user issues; about 9,500 users |
| Other log types (User-ID, HIP, decryption) | Not sure | | Same | Not sure | Not sure | Anika V. | Anika to confirm |

### Acknowledgement
[x] I understand that logs are sent to the CDL before Splunk and that onboarding includes approval steps.

## Part 2

Shared (Anika V.): environments Prod and Lab. Collection from Panorama log collectors (4 US, 2 Frankfurt). T10 and T11 identical for all sources unless noted: T10 Splunk team; Firewall change board. T11 Change freeze 15 Dec 2026 to 8 Jan 2027 and last 2 weeks of Mar, Jun, Sep; Another team must approve: Firewall change board, Splunk team if the existing feed changes. X4 not applicable (on premises).

### Source 1: Firewall traffic logs
| # | Answer |
|---|---|
| T1 | Firewall traffic logs, Network or security device. Region: US and EU; EU logs held on Frankfurt collectors. |
| T1b | A log collector or forwarder (Panorama log collectors) |
| T2 | PA-3440, PA-5420, PA-5450; PAN-OS 10.2.9 and 11.1.4; Panorama M-600 11.1.4 |
| T3 | Against catalogue (session end, allowed and denied): Prod: Partly. Session end on most rules; off on about 40 high volume DC rules; intrazone and interzone default rules do not log, so some denies missing. Lab: Yes. |
| T4 | Syslog (Panorama log collectors, TCP today, TLS possible); API (not suited to volume); Vendor console or integration (Strata Logging Service, not licensed) |
| T5 | Real time |
| T6 | Syslog text (PAN-OS CSV) |
| T7 | Splunk; Partly: US collectors only. EU traffic not sent anywhere. |
| T7b | Not sure (Dev L. owns it; SOC decides) |
| T8 | 100 to 500 GB. Notes: about 280 GB US today plus 120 to 150 GB EU; enabling the 40 rules could add 200+ GB, pushing over 500 GB. |
| T9 | Source user (AD username), source IP incl. VPN pool IP tied to a user, destination IP and hostname. No payload. |
| T10, T11 | As shared; plus Performance testing needed (collector CPU when adding a syslog destination) |
| X3a | 58 firewalls (29 HA pairs), 21 sites (13 US, 8 EU); segments: internet edge, site perimeter, DC core and DMZ |
| X3b | Most rules log at session end; off on about 40 DC rules and default intrazone/interzone rules. Log forwarding profiles differ by device group. |
| X3c | None for traffic |

### Source 2: Firewall threat logs (incl. URL filtering, WildFire)
| # | Answer |
|---|---|
| T1 | Threat logs, Network or security device. Region: US and EU; EU on Frankfurt collectors. |
| T1b | A log collector or forwarder |
| T2 | As Source 1; Threat Prevention, Advanced URL Filtering, WildFire on perimeter and edge only |
| T3 | Against catalogue (threat or IPS; URL or web filtering): Prod perimeter and edge: Yes, except Health and Finance URL categories. Prod DC: Partly (IPS only, no URL or WildFire licence). Lab: Yes. |
| T4 | Syslog (Panorama) |
| T5 | Real time (WildFire verdicts minutes later) |
| T6 | Syslog text |
| T7 | Splunk; Partly: threat subtype from US and EU, URL logs US only. (Did not note which Splunk; Anika assumes "the" Splunk.) |
| T7b | Not sure |
| T8 | 10 to 100 GB (about 35 GB/day) |
| T9 | Source user, source IP, full URL with query strings (names, emails, tokens), file names, email sender and recipient, data filtering matches |
| T10, T11 | As shared |
| X3a | 42 perimeter and edge devices full threat; 16 DC devices IPS only |
| X3b | URL and WildFire unlicensed on the 16 DC devices |
| X3c | Yes: Health and Finance URL categories excluded from URL logging for privacy |

### Source 3: Firewall and Panorama system and config logs
| # | Answer |
|---|---|
| T1 | System, config and admin auth logs, Network or security device. Region: US (Panorama in Chicago holds all). |
| T1b | A manager or console (Panorama) |
| T2 | As above plus Panorama M-600 HA pair 11.1.4 |
| T3 | Against catalogue (system logs; configuration change logs): Prod: Yes. Lab: Yes. |
| T4 | Syslog (from Panorama) |
| T5 | Real time |
| T6 | Syslog text |
| T7 | No (Panorama only, 90 days) |
| T8 | Under 1 GB |
| T9 | Admin usernames and source IPs; config diffs with object names; secrets masked |
| T10, T11 | Firewall change board only; Change freeze |
| X3a | All 58 firewalls plus Panorama |
| X3b, X3c | Not applicable |

### Source 4: GlobalProtect VPN logs
| # | Answer |
|---|---|
| T1 | GlobalProtect logs, Network or security device (secondary Identity). Region: US and EU (3 gateways each). |
| T1b | A log collector or forwarder |
| T2 | GlobalProtect 6.2 agent; PA-5420 gateways on 11.1.4; SAML to Entra ID |
| T3 | Against catalogue (VPN or remote access): Prod: Yes. Lab: No GlobalProtect. Identity row: MFA and admin sign-ins are in Entra ID, not here. |
| T4 | Syslog (Panorama, GlobalProtect log type) |
| T5 | Real time |
| T6 | Syslog text |
| T7 | No (Entra ID sign-ins in Splunk cover the SAML step only) |
| T7b | Skipped |
| T8 | 1 to 10 GB (about 2 GB/day) |
| T9 | Username, home public IP and geolocation, device name, host ID, client OS, assigned VPN IP |
| T10, T11 | As shared; plus Identity team if correlation with Entra ID wanted |
| X3a | 6 gateways (Chicago, Dallas, Phoenix, Dublin, Frankfurt, Amsterdam), about 9,500 users |
| X3b, X3c | Not applicable |
| X5 | Partly applicable: no tenant here; IdP is Entra ID (one tenant, owned by Identity team). Retention 90 days on collectors. |

Not submitted (Anika): User-ID, HIP match, decryption, tunnel logs. Ask CDL if wanted.

### Central copy and transport owner: Splunk team (Dev L.), existing feed
| # | Answer |
|---|---|
| T1 | Existing Palo Alto syslog feed (traffic and threat). Region: collected from US and Frankfurt collectors. |
| T1b | A central copy owned by another team (Splunk) |
| T4 | Syslog (TCP 514 to Splunk US heavy forwarders, Palo Alto TA) |
| T5 | Real time |
| T10 | SOC detection engineering (searches and correlation rules depend on current sourcetypes) |
| T11 | Another team must approve: SOC (detections); Splunk licence (EU traffic adds about 130 GB/day if it lands in Splunk) |
| Landing | Splunk US indexers, Chicago. Includes EU threat logs from Frankfurt collectors. 90 days hot. |

## Feedback

### Requestor (Greg H.)
- **Confusing or unanswerable:** A5 data owner for network logs (blank was allowed, fine). B4 "Not sure" on PHI in URLs remains. C8 had no basis; the PCI guide nudged 3 months for a non-PCI estate. D2 "SOC only" inside a multi-select contradicts other picks.
- **Unnecessary:** B3 (quick No). B5, B6, B8 skipped cleanly via conditions; B9 one click.
- **Missing:** EU works council or employee monitoring consent for logging named employees' traffic and URLs (raised in v4, still absent). No direct Part 1 question on "is any of this already sent to Splunk"; it now relies on E Notes, and Greg only knew "partly".
- **Improvements vs v4:** A3 options no longer confuse an existing Splunk feed with the CDL. B note for network devices resolved B1 and B4 framing. B9 removed the lab ambiguity. C7 "12 months" fits "at least 12 months". E Notes captured size (58 firewalls, 21 sites) and the Splunk copy. Secondary category settled GlobalProtect.
- **Catalogue:** not seen by requestor (as designed).
- **Time and confidence:** about 20 minutes (v4: 20). Confidence about 78% (v4: 70%); low on B4, C8, A5.

### Technical owner (Anika V.)
- **Confusing or unanswerable:** T7 does not ask where the existing feed lands (which Splunk, which region), so Anika wrote "Splunk" for EU threat logs without flagging US. T7b dropdown has no "Run in parallel, then replace" option and no field for the owner the question asks for. X5 on a secondary Identity source half fits (IdP is elsewhere). Repeating T10 and T11 per source was tedious; a "same as Source 1" shortcut would help.
- **Unnecessary:** X3b and X3c for system and GlobalProtect sources (answered N/A). T6 optional and adds little.
- **Missing:** wanted log subtypes beyond the catalogue row (WildFire, User-ID, HIP, decryption, tunnel); HA pair duplicate logs; syslog transport and custom format (UDP, TCP, TLS; CSV vs CEF); time zone and NTP; dependency on the existing Splunk TA and sourcetypes.
- **Catalogue:** helped. T3 became a gap check (default rules not logging denies, DC unlicensed for URL and WildFire, Health and Finance exclusions) instead of a guess, and X3b and X3c lined up with its Notes. Gaps: no subtype list beyond the six items, no mention of licence dependent logs, and "session end" was implicit only for traffic. The Identity row was of little use for a VPN.
- **Time and confidence:** about 40 minutes for 4 sources (v4: 45), plus Dev L. 10 minutes on the transport subset. Confidence about 85% (v4: 80%); volume and EU estimates still rough.

### Splunk team (Dev L.)
- Transport subset was quick and clear. "Landing account and region" is cloud wording but prompted the answer that matters: Splunk US.
- Missing: a question on detections and sourcetypes that depend on the feed, and parallel run duration.
- Unclear whether the CDL team sends Part 2 to a central copy owner listed only in E Notes; the form says Part 2 goes to technical owners.

### Are the EU threat logs to Splunk US and the existing feeds now caught?
- **Existing feeds: yes.** E Notes (central copy), T1b, T7 with "Partly (please say which)" and T7b surface the Splunk feed and the US vs EU split. Cutover is asked but the answer is "Not sure" from the technical owner.
- **EU threat logs to Splunk US: partly.** Not caught by the technical owner's answers: T1 says EU region and T7 says Splunk, but nothing asks the destination region. Caught only by the Splunk team's landing region line, and only if the CDL team routes Part 2 to them. Fix: add "and where it lands (instance and region)" to T7, and state that central copy owners named in E Notes receive Part 2.
