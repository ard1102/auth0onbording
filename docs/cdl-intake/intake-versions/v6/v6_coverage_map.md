# Version 6 coverage map (internal, CDL team only)

Every question must feed either the **onboarding priority** or the **onboarding environment** the CDL team prepares. Anything else was moved to a CDL lookup or to onboarding.

## 1. Priority: what decides Onboard now, Phase 2 or Deferred

| Priority input | Rubric use | Answered by |
| --- | --- | --- |
| Identity or authentication events | Security Value High | D Category (Identity), X5 |
| Cloud control plane | Security Value High | D Category (Cloud), X4, T3 vs target |
| Internet or customer facing | Security Value High | B1, A4 (customer sites) |
| Regulated data or products | Security Value High | B2, B3, B3a, B3b |
| Enables detections, use cases | Security Value High or Medium | C1, C1a, T3 (what is logged) |
| Audit finding or regulatory commitment | Security Value High, deadline bump | C2, C2a |
| Duplicate of existing feed | Security Value Low | T7 |
| Debug or storage only | Security Value Low | C1, T3 |
| Existing connector or pattern | Effort Low | D Product, T4, CDL connector inventory |
| Standard format, native export | Effort Low | T4, T6 |
| Volume | Effort | T8, X2, X3, X6, X7 (counts) |
| Custom connector, gateway, agent | Effort High | T4, T5, T10 |
| Masking needed | Effort Medium or High | B3, D Sensitive, T9 |
| Both regions | Effort High | A5, T1 |
| Blockers and lead time | Timing, Phase 2 | T10 (freeze, licence, regulated), C2a |

## 2. Onboarding environment: what the CDL team prepares

| Preparation item | Answered by |
| --- | --- |
| Which lake (US or EU) and residency check | A5, T1, T7 (where existing feed lands) |
| Environments to onboard first, and whether non-prod holds real data | T3 (per environment), B4 |
| Connector: reuse or new Ziz build | T4, T5, D Product, connector inventory |
| Collection point and placement | T5 |
| Landing pattern and latency | T4, T6 |
| Sizing | T8, X counts |
| Masking and Privacy scope | B3, B3a, B3b, T9 |
| PCI scope for CDL and Splunk | B3a |
| Approval path (CR, PRA, SLC, DPA, or regulated / SaaS / PCI path) | B2, B3a, T10 |
| Day-to-day onboarding contact | A3a |
| Issues and incidents contact (feed outages, data problems, security incidents; seeds the handoff Contacts tab) | A3b |
| Teams to engage | D Technical owner, T11, D Notes |
| Existing feed cutover (keep or replace) | T7 |
| Retention configuration | C3 (detail confirmed with Legal) |
| Splunk access groups | C4 |
| Gaps to fix before go-live | T3 vs Target Settings |

## 3. Moved out of the requestor form (and where they went)

| Removed from v5 Part 1 | Now handled by |
| --- | --- |
| Request type (new or adding sources) | CDL checks its own inventory |
| Data owner | CDL confirms with Privacy |
| Security contact | CDL CMDB lookup |
| Who uses it directly | B1, B3 and A4 cover the risk signal |
| Classification under I1-05, and how decided | CDL confirms with Privacy during PRA |
| Searchable period, who set retention | Onboarding, with Legal or Records |
| Environments list | Part 2 T3 (per source, more accurate) |
| Dashboard or alert help | Handoff template |
| What the source records, secondary category | Part 2 T3 and X questions; CDL assigns secondary category |

## 4. Splunk questionnaire coverage

| Splunk question | v6 |
| --- | --- |
| 1 Why Splunk, 7 Use cases | C1, C1a |
| 2 Name, 3 Description, 4 Sourcetype | D Source name, A2, D Category |
| 5 Data owner, 6 Technical contact | A3, D Technical owner (data owner via CDL and Privacy) |
| 8 Volume | T8 |
| 9 Users, 15 Reviewers | C4; counts in onboarding |
| 10 Dashboard help | Handoff template |
| 11 Retention | C3 |
| 12 Collection | T4, T5 |
| 13 App or TA | CDL lookup |
| 14 Sample log | Onboarding (redacted or synthetic) |
| 16 Critical, 17 Regulations, 18 Classification | B2, B3, B3a; classification via CDL and Privacy |
