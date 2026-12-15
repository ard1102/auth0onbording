# CDL Intake v6 test: Corporate Palo Alto firewalls (role-play)

Same respondents, facts and knowledge limits as v5:
- **Requestor (Part 1): Greg H.**, Network Infrastructure Manager, Global Network Services. Knows estate and sites; not a logging or privacy expert.
- **Technical owner (Part 2): Anika V.**, Senior Firewall Engineer, Network Security Engineering.
- **Splunk platform engineer: Dev L.** Not named as a technical owner in Section D, so did not receive Part 2 (see Feedback).

Estate: 58 firewalls (29 HA pairs), 21 sites (13 US, 8 EU), Panorama M-600 HA in Chicago, 6 log collectors (4 US, 2 Frankfurt), PAN-OS 10.2.x and 11.1.x, about 9,500 GlobalProtect users. Today: US traffic and threat plus EU threat go by syslog to Splunk US; EU traffic goes nowhere central. About 40 DC rules log nothing. Freeze 15 Dec 2026 to 8 Jan 2027 plus quarter end.

## Part 1

### Section A
| # | Answer |
|---|---|
| A1 | Corporate firewalls (Palo Alto, all sites, incl. Panorama and log collectors) |
| A2 | Perimeter, internet edge and DC firewalls for all US and EU sites, plus GlobalProtect VPN. Every employee, site and DC depends on them. |
| A3 | Greg H., Global Network Services, greg.h@corp.example |
| A4 | Company data center; Company site (office, plant, lab) |
| A5 | Both US and EU |

### Section B
| # | Answer |
|---|---|
| B1 | Yes |
| B2 | No |
| B3 | Personal data; Credentials or secrets; Not sure (URLs to patient portals?) |
| B3a | Skipped |
| B3b | Skipped (no patient or customer data ticked; unsure whether "Not sure" should trigger it) |
| B4 | No (lab pair carries test traffic only) |

### Section C
| # | Answer |
|---|---|
| C1 | Threat alerts (main); Incident investigation; Compliance or audit evidence; Longer retention |
| C1a | Alert on outbound to known bad destinations; 12 months of logs from all sites for audit |
| C2 | Audit finding |
| C2a | 2027-06-30, ref pending (by 2027-01-15) |
| C3 | 12 months (audit says "at least 12 months") |
| C4 | My team (NOC troubleshooting); Audit or compliance |

### Section D
| Source name | Category | Product or vendor | Sensitive? | Technical owner | Notes |
|---|---|---|---|---|---|
| Firewall traffic logs | Network or security device | Palo Alto PA-3400/5400 via Panorama | Yes | Anika V., Network Security Eng., anika.v@corp.example | Splunk team (Dev L.) has some in Splunk today. 58 FWs, 21 sites. Very high volume. |
| Firewall threat logs (URL, WildFire) | Network or security device | Same | Yes | Anika V. | Partly in Splunk today |
| Firewall and Panorama system and config logs | Network or security device | Same plus Panorama M-600 | Not sure | Anika V. | |
| GlobalProtect VPN logs | Network or security device | GlobalProtect on PA-5420 | Yes | Anika V. | ~9,500 users; sign-in via Entra ID |

Not listed: User-ID, HIP, decryption (Greg unsure; no "Not sure" category, so dropped instead of adding a vague row).

### Acknowledgement
[x] I understand the data path and that onboarding includes approval steps.

## Part 2

Technical owner for all four: Anika V. Environments: Prod, Lab (one PA-440 pair).

### Source 1: Firewall traffic logs
| # | Answer |
|---|---|
| T1 | Both (EU logs on Frankfurt collectors) |
| T2 | PA-3440, PA-5420, PA-5450; PAN-OS 10.2.9 / 11.1.4; Panorama M-600 11.1.4 |
| T3 | Prod: Partly (session end on most rules; off on ~40 DC rules; default intrazone/interzone denies not logged). Lab: Yes. |
| T4 | Syslog; Gateway or management platform (Panorama) |
| T5 | A log collector |
| T6 | Real time |
| T7 | US traffic: Splunk US (Chicago heavy forwarders, per our syslog profile). EU traffic: not sent anywhere. Continue: ask SOC / Dev L. |
| T8 | 100 to 500 GB (~280 US + ~130 EU; enabling the 40 rules could pass 500) |
| T9 | Source user, source IP (VPN pool IP maps to user), destination IP and hostname |
| T10 | Change freeze (15 Dec to 8 Jan, last 2 weeks of each quarter); Another team must approve |
| T11 | Firewall change board; Splunk team (Dev L.) for the existing feed |
| T12 | Collector CPU check needed before adding a syslog destination |
| X3 | 58 FWs (29 HA pairs), 21 sites (13 US, 8 EU). Logging off on ~40 DC rules plus default rules. No privacy exclusions for traffic. |

### Source 2: Firewall threat logs (URL, WildFire)
| # | Answer |
|---|---|
| T1 | Both (EU on Frankfurt collectors) |
| T2 | As Source 1; Threat Prevention, Adv. URL Filtering, WildFire on perimeter and edge only |
| T3 | Prod edge: Yes (except Health and Finance URL categories). Prod DC: Partly (IPS only, no URL/WildFire licence). Lab: Yes. |
| T4 | Syslog; Gateway or management platform |
| T5 | A log collector |
| T6 | Real time (WildFire verdicts minutes later) |
| T7 | Threat from US and EU: Splunk US (Chicago). URL logs: US only. Continue: ask SOC. |
| T8 | 10 to 100 GB |
| T9 | Full URL with query strings (names, emails, tokens), source user, file names |
| T10 | Same as Source 1 |
| T11 | Same as Source 1 |
| X3 | 42 edge devices full threat; 16 DC devices IPS only. Health and Finance URL categories excluded for privacy. |

### Source 3: Firewall and Panorama system and config logs
| # | Answer |
|---|---|
| T1 | US (Panorama in Chicago holds all) |
| T2 | As above plus Panorama M-600 HA 11.1.4 |
| T3 | Prod: Yes. Lab: Yes. |
| T4 | Syslog; Gateway or management platform |
| T5 | A manager or console |
| T6 | Real time |
| T7 | No (Panorama only, 90 days) |
| T8 | Under 1 GB |
| T9 | Skipped |
| T10 | Change freeze |
| T11 | Firewall change board |
| X3 | All 58 FWs plus Panorama. N/A for rules and exclusions. |

### Source 4: GlobalProtect VPN logs
| # | Answer |
|---|---|
| T1 | Both (3 gateways each) |
| T2 | GlobalProtect 6.2; PA-5420 on 11.1.4; SAML to Entra ID |
| T3 | Prod: Yes (VPN logs). Lab: none. |
| T4 | Syslog |
| T5 | A log collector |
| T6 | Real time |
| T7 | No (Entra ID sign-ins in Splunk cover SAML step only) |
| T8 | 1 to 10 GB |
| T9 | Username, home public IP and geolocation, device name, host ID |
| T10 | Same as Source 1 |
| T11 | Same as Source 1; Identity team if Entra correlation wanted |
| X3 | 6 gateways (Chicago, Dallas, Phoenix, Dublin, Frankfurt, Amsterdam), ~9,500 users. N/A for rules. |

## Feedback

### Requestor (Greg H.)
- **Time:** about 12 minutes (v5: 20). **Confidence:** 82% (v5: 78%).
- **Overwhelm:** 2/5. Short and mostly one click; only B3 made me stop and think.
- **Confusing:** B3 "Not sure" about PHI in URLs: unclear if B3b should then apply. C4 fixed (no more "SOC only" contradiction). Section D Category has no "Not sure", so I dropped the User-ID/HIP row rather than guess.
- **Missing:** no direct "is any of this already in Splunk?" question (relies on Notes). EU works council or employee monitoring consent still not asked. No way to say "the owner should list extra log types".

### Technical owner (Anika V.)
- **Time:** about 30 minutes for 4 sources (v5: 40). **Confidence:** 85%.
- **Overwhelm:** 3/5. Each source alone is fine, but 13 questions x 4 sources with identical T10/T11 answers felt repetitive.
- **Confusing:** T4 vs T5 overlap (Panorama fits "Gateway or management platform" and "A manager or console"). T7 "should it continue?" is not my call; no "ask SOC" option. T3 "Partly" for threat needed the licence nuance spelled out by hand.
- **Missing:** "same as Source 1" shortcut; place to propose extra log types (User-ID, HIP, decryption, tunnel); syslog transport and format (TCP/TLS, CSV vs CEF); HA duplicate logs; Identity aspects of GlobalProtect now only fit in T11 since secondary category was removed.
- **Catalogue:** helped T3 again; still no subtype list or licence-dependent logs.

### Did v6 catch the EU threat logs going to Splunk US?
- **Yes, from the technical owner this time.** T7 "tool and region" prompted Anika to check the syslog profile and write Splunk US for EU threat logs. EU traffic gap also explicit.
- **Gap:** Dev L. never got Part 2 (only named in Notes). The cutover question and SOC detection dependencies are now answered only as "ask SOC". CDL team must route to central copy owners manually.
