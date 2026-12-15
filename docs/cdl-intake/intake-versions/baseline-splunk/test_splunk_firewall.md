# Splunk form test: Corporate Palo Alto firewalls (role-play)

Respondent: Greg H., Network Infrastructure Manager (requestor). Asked Anika V. (Senior Firewall Engineer) two things over Teams: collection method plus TA (one message) and daily volume.

**Submission choice: one combined form** for all Palo Alto logs (traffic, threat, system/config, GlobalProtect). Greg's reasoning: it is one product, one Panorama, one engineer, and Q12 "Collection Information" has the same answer for all of it. The form has no place to list several sources, so source detail went into Q2/Q3 text.

## Filled form

| # | Answer |
|---|---|
| 1 | Audit finding from Internal Audit (IT General Controls): firewall logs from all sites must be in central monitoring and kept at least 12 months. Also want SOC alerting on threats. |
| 2 | Palo Alto Networks, Firewall logs (all sites, via Panorama) |
| 3 | Firewall log event data: traffic, threat/URL, system and config, GlobalProtect VPN. 58 firewalls, US and EU. |
| 4 | Network; Security |
| 5 | Global Network Services (Greg H.) |
| 6 | Anika V., Network Security Engineering, anika.v@corp.example |
| 7 | Threat alerting, incident investigation, audit evidence (12 months of logs) |
| 8 | 200GB+ (Anika: roughly 450 GB/day all in, could go past 500 GB if more rules get logging turned on) |
| 9 | Unknown (SOC, plus maybe 3 to 5 from NOC) |
| 10 | Yes |
| 11 | 1 Year |
| 12 | TCP Syslog (Anika: from Panorama log collectors, TLS possible) |
| 13 | Anika: Palo Alto TA, already used for the current feed |
| 14 | Unknown, Anika can provide |
| 15 | SOC; Internal Audit (ITGC team); NOC for troubleshooting |
| 16 | Yes |
| 17 | Not sure. Maybe GDPR for EU sites. No HIPAA as far as I know. |
| 18 | Internal Use Only (guess, did not look up policy I1-05; no supporting documentation attached) |

## Feedback

- **Time:** about 10 minutes, including waiting on Anika (v5 intake: 20 min requestor plus 40 min technical owner).
- **Confidence:** about 55%. Fast to fill, but Q9, Q14, Q17, Q18 are guesses, and Greg suspects the real gaps will come back as questions later.
- **Overwhelm:** 2 of 5. Short and familiar, but the last two privacy questions assume knowledge a network manager does not have.
- **Confusing:**
  - One form or many: Q2 implies one source per form, but nothing says so. Combining four log types hides that they differ a lot in volume, personal data and existing coverage.
  - Q4 "Sourcetype" clashes with the Splunk meaning of sourcetype; Greg picked categories.
  - Q8 options (50/100/200 GB) top out below the real volume.
  - Q16 "critical" undefined; it actually drives index separation and access, which Greg did not realise.
  - Q18 cites policy I1-05 and asks for evidence; Greg had neither.
  - Q12 note about Universal Forwarders is irrelevant to appliances.
- **Expected but not asked or told (lost vs v5 intake):**
  - Region and data residency: nothing on US vs EU, so the EU traffic gap and EU threat logs landing in Splunk US are invisible.
  - Existing feed: no question on whether any of this is already in Splunk; the partial US-only feed is not captured.
  - Logging gaps: no question on whether logging is enabled (about 40 DC rules off, default rules not logging denies, URL and WildFire unlicensed on DC).
  - Personal data in content: no prompt for usernames, full URLs with query strings, VPN home IPs and geolocation; Q17 answer is weak as a result. Health and Finance URL exclusions not surfaced.
  - Employee monitoring or EU works council consent.
  - Deadline (2027-06-30 audit due date), driver evidence, environments (lab pair), change freeze and firewall change board.
  - The CDL path: form says Splunk only, nothing about CDL first, approvals, dev to prod gates or what happens next.
  - Retention split (SOC hot vs 12 month audit) and cost or licence impact of about 130 GB/day more EU traffic.
- **Verdict:** quicker and less tiring than the v5 intake, but it collects a Splunk build request, not an intake decision. Most facts the v5 form caught (EU split, existing feed, logging gaps, PII detail, deadline, gates) would need follow-up meetings.
