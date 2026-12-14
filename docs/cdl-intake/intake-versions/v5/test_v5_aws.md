# Intake Form v5 Test: AWS EKS Payments Workload

Role-play test. All names, IDs and numbers are invented. Facts, people and knowledge limits match the v4 test (v4_test_aws.md).

Cast:
- Requestor: Dana Whitfield, Product Owner, Digital Commerce Payments (not a logging expert)
- Technical owner 1: Marcus Lee, Cloud Platform Engineer (CloudTrail, EKS control plane, VPC flow logs, WAF)
- Technical owner 2: Priya Natarajan, SRE, Commerce SRE (application container logs)
- Other teams: CCoE owns the AWS Organization trail and log-archive account; Cloud Security consumes it today; PCI Compliance office owns the QSA relationship

## Part 1

### Section A. About the request
- A1: Payments Kubernetes cluster ("checkout-payments" on AWS EKS)
- A2: Runs checkout and card payment services for the consumer e-commerce store. Online customers and the order, fraud and finance systems depend on it.
- A3: New platform or estate
- A4: Dana Whitfield, Digital Commerce Payments, dana.whitfield@example.com
- A5: Blank (unsure: me or Head of Digital Commerce)
- A6: Unknown
- A7: AWS
- A8: US only. Note: "us-east-1 and us-west-2. Some customers may be travelling or expats."

### Section B. Risk and sensitivity
- B1: Customers or patients; Employees (support agents via admin API); Other systems or devices only (fraud engine, order system)
- B2: Yes (checkout API behind AWS WAF and an ALB)
- B3: No
- B4: Payment card data; Personal data (PII); Credentials or secrets
- B5: In scope, logs may contain card data. Note: "Card numbers are tokenized, but services handle the PAN briefly and engineers say logs leaked card data once."
- B6: No. Note: "Customers are consumers, no BAA or DPA. Is our processor agreement relevant?"
- B7: Highly Restricted
- B8: My judgement using the guide
- B9: Not sure. "Stage uses test cards. I do not know about database copies in dev."

### Section C. Purpose and timing
- C1: Compliance or audit evidence (main); Alerts on threats; Investigating incidents; Fraud monitoring; Keeping logs longer than today
- C2: "Evidence that Kubernetes and AWS logs for the card environment are retained and reviewed (PCI DSS Req 10)."
- C3: Audit finding
- C4: 2027-04-30 (next PCI DSS assessment)
- C5: Pending, will send by 2027-01-15
- C6: "PCI Compliance office (owner to confirm). QSA found Kubernetes audit logs and some AWS logs for the CDE are not centrally retained or reviewed."
- C7: 12 months
- C8: 3 months
- C9: Regulation: PCI DSS v4.0

### Section D. Readiness
- D1: Dev; Stage or pre-prod; Prod; Other: "engineer sandbox accounts"
- D2: SOC only; Audit or compliance; My team. Note: "Fraud team may want it too. I ticked SOC only and others, which looks contradictory."
- D3: Yes (PCI review reports)

### Section E. Log sources

| Source name | Category | Secondary | Product | Records | Personal or card data? | Technical owner (lead) | Notes |
|---|---|---|---|---|---|---|---|
| AWS CloudTrail for payments accounts | Cloud service or SaaS | | AWS CloudTrail | Cloud API activity; Admin and configuration changes | Not sure | Marcus Lee, Cloud Platform, marcus.lee@example.com | "CCoE holds a company-wide copy (org trail). Cloud Security reads it. I am not sure Marcus or CCoE approves config changes." |
| EKS control plane logs | Container or Kubernetes | Cloud service or SaaS | Amazon EKS (1.29?) | Admin and configuration changes; Sign-ins and sign-outs; Not sure | Not sure | Marcus Lee, Cloud Platform | 4 clusters, I think |
| Payments application container logs | Container or Kubernetes | Application | Java and Go microservices on EKS | Errors and debugging; Who viewed or changed records or data; Performance and health | Yes | Priya Natarajan, Commerce SRE, priya.natarajan@example.com | "Already in Datadog. Past card number leak, see B5." |
| VPC flow logs | Cloud service or SaaS (from hint) | | AWS VPC Flow Logs | Network traffic or connections | Not sure | Marcus Lee, Cloud Platform | Cloud Security pulls some into Security Lake |
| WAF logs | Cloud service or SaaS (from hint) | Network or security device | AWS WAF | DNS or web requests; Security alerts | Yes (IP addresses) | Marcus Lee, Cloud Platform | Cloud Security writes the rules |

### Acknowledgement
- [x] Checked. Comment: "Glad PCI systems are named in step 5. Step 4 says sensitive data is agreed with Privacy; for card data I expected PCI Compliance and our QSA. I still do not know what SLC means."

## Part 2

All owners received the catalogue rows for their primary and secondary categories.

### Block 1: AWS CloudTrail (Marcus Lee)
- T1: AWS CloudTrail for payments accounts, Cloud service or SaaS; logs held in CCoE log-archive account, us-east-1
- T1b: A central copy owned by another team
- T2: AWS CloudTrail, organization trail "org-trail-main", management events all regions; S3 data events on 2 buckets in pay-prod-data
- T3 (vs Cloud service row): pay-prod, pay-prod-data, pay-stage, pay-dev, 4 sandboxes: CloudTrail management events all regions Yes (org trail). GuardDuty: Yes in all accounts, but findings go to Cloud Security, not requested here. VPC flow: see Block 4.
- T4: Native cloud export; Cloud storage with notifications (S3 with SQS in log-archive)
- T5: Within an hour (5 to 15 minutes)
- T6: JSON
- T7: Another team holds the central copy (CCoE, s3://org-cloudtrail-archive, log-archive account); Another tool: Cloud Security Splunk index, 90 days
- T7b: Keep running (owned by CCoE; Cloud Security depends on it)
- T8: 1 to 10 GB (about 3 GB for payments accounts; org-wide over 100 GB)
- T9: userIdentity (assumed-role sessions with employee emails), sourceIPAddress, S3 object keys may hold order IDs. No card data expected.
- T10: CCoE (trail, bucket policy, KMS key), Cloud Security
- T11: Another team must approve: CCoE (cross-account read role, KMS grant)
- X4: 8 accounts: pay-prod 111111111111, pay-prod-data 111111111122, pay-stage 222222222222, pay-dev 333333333333, plus 4 sandboxes (exclude sandboxes?). Workload regions us-east-1, us-west-2; trail covers all regions. Native export enabled at org level by CCoE.
- Note: "I am not the team that approves trail changes; CCoE is. Send CCoE the transport-only Part 2."

### Block 2: EKS control plane logs (Marcus Lee)
- T1: EKS control plane logs, Container or Kubernetes; clusters pay-prod-use1, pay-prod-usw2, pay-stage-use1, pay-dev-use1
- T1b: A vendor or management cloud that relays it (closest to CloudWatch Logs)
- T2: Amazon EKS 1.29 (prod, stage), 1.30 (dev), managed node groups on Bottlerocket
- T3 (vs Container row): Prod: Partly (api, authenticator on; audit off due to CloudWatch cost; controllerManager, scheduler off). Stage: No. Dev: No. Cluster role and binding changes come from audit, so also off.
- T4: Cloud log service subscription (CloudWatch Logs subscription filter); Event stream (Firehose)
- T5: Real time (about 1 minute)
- T6: JSON
- T7: Partly: api and authenticator in CloudWatch only, 30-day retention
- T7b: Can be replaced by the CDL
- T8: 10 to 100 GB (about 25 GB per day prod with audit on)
- T9: Usernames from SSO roles (employee emails), source IPs. Secret and ConfigMap bodies if audit level is RequestResponse: Not sure.
- T10: CCoE (cross-account destination), FinOps
- T11: Change freeze 2026-11-20 to 2027-01-05; New cloud cost (CloudWatch ingestion, about USD 9k per month; who pays?); Another team must approve: PCI Compliance (CDE change)
- X4: pay-prod, pay-stage, pay-dev; us-east-1, us-west-2. Native export partly enabled.
- X8: 4 clusters. Off vs target: audit (all), api and authenticator in stage and dev. Node logs: not needed now (Bottlerocket, no SSH). Application containers: Priya, Block 3.

### Block 3: Payments application container logs (Priya Natarajan)
- T1: Payments application container logs, Container or Kubernetes, secondary Application; pay-prod-use1, pay-prod-usw2
- T1b: A log collector or forwarder (Datadog Agent today; Fluent Bit possible). Datadog archive to S3 would be "vendor cloud that relays it"; only one choice allowed.
- T2: 14 microservices (Java 17 Spring Boot, Go 1.22), Envoy sidecars, Fluent Bit 2.2 and Datadog Agent 7.5x DaemonSets
- T3 (vs Container and Application rows): Container: Prod Yes (stdout to Datadog), Stage Partly (3-day retention), Dev No. Application: sign-ins No (handled by the identity service), admin actions Yes (support agent API), sensitive record reads No, export or bulk download No, token use Partly (payment token use logged). Each event has user ID, UTC timestamp, outcome; source IP only in Envoy logs.
- T4: Already sent by an agent (Datadog Agent); Cloud storage with notifications (Datadog archive to S3, would need SQS)
- T5: Real time
- T6: JSON (Envoy access logs are plain text; mixed)
- T7: Another tool: Datadog (prod and stage, 15 days; archive to S3 30 days)
- T7b: Keep running (owned by Commerce SRE for operations)
- T8: Over 100 GB (about 150 GB per day prod; peak 3x at sales events, no Notes field to put it in)
- T9: Customer email, shipping address, customer ID, IP, order ID, payment token. Card number: masked by a logging filter, but a 2025 incident logged full PAN in a stack trace for 6 hours. Security codes: never logged as far as we know. Envoy logs full URLs with query strings. Secrets: possible in debug-level exceptions.
- T10: Cloud Platform (DaemonSet approval, IRSA roles), PCI Compliance, Datadog admins
- T11: Change freeze 2026-11-20 to 2027-01-05; No new agents allowed (CDE DaemonSet policy); Performance testing needed (checkout latency SLO); Another team must approve: PCI Compliance
- X1: User ID logged for customer and support agent actions. Reads of card or customer records not logged, only changes and payment attempts.
- X4: pay-prod, us-east-1 and us-west-2. No native export; agent based.
- X8: Application containers only: namespaces payments, checkout, tokenizer-proxy, fraud-adapter. Exclude health checks and debug level. No control plane, no node logs.

### Block 4: VPC flow logs (Marcus Lee)
- T1: VPC flow logs, Cloud service or SaaS; VPCs in pay-prod, pay-prod-data, pay-stage
- T1b: A central copy owned by another team (prod only, Security Lake); otherwise each account's S3
- T2: AWS VPC Flow Logs, v5 custom format
- T3 (vs Cloud service row, "VPC flow logs where agreed"): Prod Yes (S3, 14-day lifecycle), Stage Yes, Dev No. Not sure whether "where agreed" means Dev is a gap.
- T4: Native cloud export; Cloud storage with notifications (S3, Parquet). Security Lake not listed.
- T5: Within an hour (10-minute aggregation)
- T6: Flow records
- T7: Another team holds the central copy (Cloud Security, Security Lake, pay-prod only); Partly
- T7b: Not sure (Cloud Security to decide)
- T8: 10 to 100 GB (about 60 GB per day prod)
- T9: Customer source IPs at the ALB
- T10: Network team (Transit Gateway, shared VPC), CCoE, Cloud Security
- T11: Change freeze 2026-11-20 to 2027-01-05
- X4: 3 accounts, us-east-1 and us-west-2, native export enabled.

### Block 5: AWS WAF logs (Marcus Lee)
- T1: WAF logs, Cloud service or SaaS, secondary Network or security device; web ACL "checkout-prod-acl" (CloudFront scope) and one per region for ALBs
- T1b: Not sure (not configured; would be Firehose to log-archive)
- T2: AWS WAF v2, managed rule groups, Bot Control, 12 custom rules
- T3 (vs Cloud service and Network rows): Cloud service row does not mention WAF. Against Network row: traffic logs No (sampled only), threat logs No, configuration change logs Yes (via CloudTrail). Prod: Partly, Stage: No, Dev: No.
- T4: Event stream (Firehose); Cloud storage with notifications (S3)
- T5: Real time (Firehose)
- T6: JSON
- T7: No
- T8: 10 to 100 GB (about 20 GB per day; larger at peak sales)
- T9: Client IP, cookies, Authorization header unless redacted, URI and query string. Card data should not be in URLs; bodies not logged.
- T10: Cloud Security (rules), CCoE (Firehose destination)
- T11: Another team must approve: Cloud Security. Other: redact Cookie and Authorization headers before enabling. New cloud cost (Firehose; who pays?)
- X3a: Not applicable (no devices). One ACL per scope.
- X3b: Logging is per web ACL, not per rule. Full logging off on all ACLs.
- X3c: No privacy exclusions today; header redaction needed.
- X4: pay-prod; us-east-1 (CloudFront and ALB), us-west-2 (ALB). No native export enabled.

## Feedback

### Requestor (Dana)
- Time: about 22 minutes (one engineer question on Section E, one Compliance question on C5 and C6). Confidence: about 70% (v4: 25 min, 55%).
- Confusing or unanswerable:
  - D2: "SOC only" in a multi-select conflicts with other choices.
  - B6: unclear whether a payment processor agreement counts; only BAA and DPA examples.
  - Section E technical owner for CloudTrail: "team that approves configuration changes" is CCoE, but I only know Marcus. Put CCoE in Notes.
  - Acknowledgement step 4 routes sensitive data to Privacy only; card data belongs to PCI Compliance. SLC still unexplained.
- Unnecessary: B3 (quick No, harmless). A5 still a guess, fine as optional.
- Missing: who performs PCI Req 10 log review (SOC or my team); QSA contact and whether interim evidence is accepted (step 6 helps, but no field); a plain statement that sending PAN to the CDL brings the CDL and Splunk into PCI scope; cost still to be confirmed, a real concern at about 260 GB per day.
- Did the catalogue help: not applicable to Part 1.
- PCI scope: now fits. B5 captured it directly, B7 guide and C7 to C9 retention matched PCI exactly (12 months, 3 months searchable, named regulation). Biggest improvement over v4.
- Shared org trail: Section E instruction and Notes let me say CCoE holds the copy without guessing.
- Secondary categories: easy. Category hints resolved VPC flow and WAF; I added Network as secondary for WAF because it filters traffic.

### Technical owner 1 (Marcus, 4 sources)
- Time: about 45 minutes (CloudTrail 10, EKS 15, flow 8, WAF 12; short CCoE check). Confidence: about 80% (v4: 55 min, 70%).
- Confusing or unanswerable:
  - Catalogue Cloud service row: lists GuardDuty (not requested; owned by Cloud Security) and "VPC flow logs where agreed" (agreed by whom, per environment?). No entry for WAF, so I fell back to the Network row via the secondary category.
  - T1b single choice: flow logs are both a central copy (prod) and per-account S3.
  - T4 has no Security Lake or "Other" option.
  - T7b asks "who owns it?" but the dropdown has no owner field.
  - T8 says "add peak in Notes" but Part 2 has no Notes field.
- Unnecessary: X3a for WAF (secondary category triggered it). T1b "vendor cloud" was the closest fit for CloudWatch, wording is off.
- Missing: CloudTrail event scope (data events on card data buckets are PCI-relevant); EKS audit policy level (RequestResponse decides whether secrets reach logs); cross-account access, KMS grants and network path from the CDE to Databricks; dedupe with Cloud Security's Splunk index and Security Lake (T7b helps partly).
- Did the catalogue help: yes. EKS row named the exact log types so T3 became a precise gap list (audit off, stage and dev off). CloudTrail row confirmed "already compliant". Less useful for VPC flow and WAF.
- Shared org trail: fits now. T1b "central copy owned by another team" and T7 option made it explicit; the transport-only path is right for CCoE, but nothing makes the CDL send it to them when Part 1 names Marcus.
- Secondary categories: X4 on every cloud source fixed v4's main complaint. WAF secondary pulled in X3, partly useful (X3b, X3c).
- PCI: T9 now prompts for card numbers and security codes; T11 cost "who pays" captured the CloudWatch blocker.

### Technical owner 2 (Priya, 1 source)
- Time: about 22 minutes (Datadog volume, PAN incident ticket, checking the Application row). Confidence: about 75% (v4: 20 min, 65%).
- Confusing or unanswerable:
  - Application catalogue row: is it a requirement on my services? Marking sensitive reads and exports as "No" implies code changes in a PCI system during freeze. "Gaps become onboarding tasks" sounds like my backlog.
  - T1b single choice: Datadog Agent vs Datadog S3 archive.
  - T6 single choice for mixed JSON and Envoy text.
  - T8 peak factor has no Notes field.
- Unnecessary: X4 (accounts and regions) adds little for app logs, but it took one minute.
- Missing: where PAN masking is enforced (app filter, Fluent Bit, Datadog scanner) and whether the CDL will scan for PAN on ingest; pod metadata needed (cluster, namespace, pod, image tag); whether forking from Datadog is preferred over a second agent.
- Did the catalogue help: Container row yes (confirmed "agreed namespaces", node logs optional). X8 node logs now clear.
- PCI: T9 explicitly lists card numbers and security codes; I could record the 2025 PAN leak without forcing it into "personal data".
- Secondary category: Application secondary made X1 an asked question, not a volunteered one. Works.

### Comparison with v4

| Role | v4 time, confidence | v5 time, confidence |
|---|---|---|
| Requestor | 25 min, about 55% | 22 min, about 70% |
| Cloud engineer | 55 min, about 70% | 45 min, about 80% |
| SRE | 20 min, about 65% | 22 min, about 75% |

All five v4 top changes landed. Remaining fixes for v5.1:
1. Add a Notes field to Part 2 (T8 and T7b refer to it); allow multi-select in T1b and T6.
2. Catalogue: add WAF, define "where agreed", drop or mark GuardDuty optional, add CloudTrail data events for sensitive buckets and EKS audit policy level; state that rows are targets for discussion, not mandated code changes.
3. What happens next step 4: route card data to PCI Compliance as well as Privacy, and state that PAN in logs brings the CDL and Splunk into PCI scope.
4. Route Part 2 to the central-copy team (transport-only path) when Part 1 Notes name one.
5. Ask who performs compliance log review, and fix "SOC only" in D2.
