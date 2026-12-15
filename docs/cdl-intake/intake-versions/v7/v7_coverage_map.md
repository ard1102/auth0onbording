# Version 7 coverage map (internal, CDL team only)

## 1. The six questions the intake must answer (from the manager's email)

| Intake question | Answered by |
| --- | --- |
| Is this telemetry important enough to onboard? | Q8 platform profile, Q9 drivers, Q10 outcomes, PRA or DPP (classification, sensitive data), Q7 if no documents |
| What security, fraud, compliance or operational outcomes does it support? | Q9 drivers, Q10 outcomes |
| How much effort is required? | Section 4 (technology, volume, already collected), Q4 net-new or enhancement, Q7a or PRA (region), CDL connector inventory |
| Does it enable meaningful detection opportunities? | Section 4 telemetry sources, Q8 (internet-facing, identity-related), Q10 (threat detection), reviewed by detection engineering in the meeting |
| Is it a higher priority than other requests? | Intake Analysis scoring (Security Value x Effort) across requests |
| Are there deadlines or commitments driving the request? | Q11, Q11a |

## 2. The manager's recommended form items

| Item in the email | Question |
| --- | --- |
| Application or platform name | Q1 |
| Business purpose and classification | Q2, Q7 (or PRA or DPP) |
| Business, technical and security contacts | Q3a, Q3b, Q3c (plus Q3d onboarding and Q3e issues and incidents) |
| Internet-facing, customer-facing, identity-related, regulated products or devices | Q8 |
| Security, fraud, compliance, operational or business drivers | Q9 |
| Key technologies and telemetry sources | Section 4 |
| Net-new or enhancement | Q4 |
| Already collected in Splunk or another centralized platform | Section 4 |
| High-level volume estimates by telemetry source | Section 4 |
| Target date, audit finding, regulatory commitment, launch, remediation, other deadline | Q11, Q11a |
| Expected outcomes | Q10 |

## 3. CDL reading checklist for an attached PRA or DPP

Fill these into the Intake Analysis before the review meeting. If a document does not answer one, ask the requestor or mark it Unknown.

| Look for | Typically in | Used for |
| --- | --- | --- |
| Data classification | PRA, DPP | Security Value, Privacy scope |
| Personal, patient or card data processed | PRA | Security Value, masking effort |
| Hosting location and data residency (US, EU) | PRA, DPP | Which lake, residency check |
| Data flows and third parties (vendors, SaaS) | PRA | Effort, approvals |
| Retention commitments | PRA, DPP | Retention setting during onboarding |
| Protection controls (encryption, masking, access) | DPP | Masking approach, effort |
| Date and owner of the document | PRA, DPP | Whether it is current enough to rely on |

## 4. Moved to onboarding (after approval)

Log formats, collection mechanism, mappings, retention configuration, access requirements, detection content, environments and lower-environment testing, per-source technical details, and the Target Settings check. These were Part 2 in versions 3 to 6.1.
