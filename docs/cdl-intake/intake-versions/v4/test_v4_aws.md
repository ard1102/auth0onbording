# Intake Form v4 Test: AWS EKS Payments Workload

Role-play test. All names, IDs and numbers are invented.

Cast:
- Requestor: Dana Whitfield, Product Owner, Digital Commerce Payments (not a logging expert)
- Technical owner 1: Marcus Lee, Cloud Platform Engineer, Cloud Platform team (CloudTrail, EKS control plane, VPC flow logs, WAF)
- Technical owner 2: Priya Natarajan, SRE, Commerce SRE (application container logs)
- Other teams: Cloud Center of Excellence (CCoE) owns the AWS Organization CloudTrail trail and the log-archive account; Cloud Security uses it today; PCI Compliance office owns the QSA relationship

## Part 1

### Section A. About the request
- A1: Payments Kubernetes platform ("checkout-payments" on AWS EKS)
- A2: Runs the checkout and card payment services for the consumer e-commerce store. Customers paying online and the order, fraud and finance systems depend on it.
- A3: New platform or estate
- A4: Dana Whitfield, Digital Commerce Payments, dana.whitfield@example.com
- A5: Blank. "I think the data owner is me or the Head of Digital Commerce, not sure."
- A6: Unknown
- A7: AWS
- A8: US only. Note: "We run in us-east-1 and us-west-2. We sell to US addresses only, I believe, but some customers may be travelling or expats. Not sure."

### Section B. Risk and sensitivity
- B1: Customers or patients; Other systems or devices only (fraud engine, order system); Employees (support agents via admin API)
- B2: Yes (checkout API is internet-facing behind AWS WAF and an ALB)
- B3: No
- B4: Payment card data; Personal data (PII); Credentials or secrets. Note: "Card numbers are tokenized by our payment processor, but our services handle the card number briefly. Engineers have told me logs have leaked card data before."
- B5: Highly Restricted (from the guide: payment card data)
- B6: My judgement using the guide
- B7: Not sure. "Stage uses test cards. I do not know about the database copies."

### Section C. Purpose and timing
- C1: Compliance or audit evidence (main); Alerts on threats; Investigating incidents; Fraud monitoring; Keeping logs longer than today
- C2: Audit finding
- C3: 2027-04-30 (next PCI DSS assessment, Report on Compliance)
- C4: Pending, will send by 2027-01-15
- C5: "PCI Compliance office (owner to confirm). The QSA said Kubernetes audit logs and some AWS logs for the card environment are not centrally retained or reviewed (PCI DSS Requirement 10)."
- C6: Up to 1 year. Note: "PCI says 12 months, 3 months quickly searchable, per the compliance team. Is 12 months 'up to 1 year' or '1 to 3 years'?"
- C7: Regulation: PCI DSS v4.0

### Section D. Readiness
- D1: Dev; Stage or pre-prod; Prod; Other: "sandbox accounts for engineers"
- D2: Yes (Confluence architecture page, PCI network diagram held by Compliance)
- D3: SOC only; Audit or compliance; My team. Note: "The fraud team may want it too."

### Section E. Log sources

| Source name | Category | Product | Records | Personal data? | Technical owner | Notes |
|---|---|---|---|---|---|---|
| AWS CloudTrail for payments accounts | Cloud service or SaaS | AWS CloudTrail | Cloud API activity; Admin and configuration changes | Not sure | Marcus Lee, Cloud Platform, marcus.lee@example.com | "I was told CloudTrail is already collected by CCoE for the whole company. Maybe we only need access?" |
| EKS control plane audit logs | Container or Kubernetes | AWS EKS (Kubernetes 1.29?) | Admin and configuration changes; Sign-ins and sign-outs; Not sure | Not sure | Marcus Lee, Cloud Platform | |
| Payments application container logs | Container or Kubernetes | Java and Go microservices on EKS | Errors and debugging; Who viewed or changed records or data; Performance and health | Yes | Priya Natarajan, Commerce SRE, priya.natarajan@example.com | "Already in Datadog. Possible card data, see B4." |
| VPC flow logs | Not sure, picked Network or security device | AWS VPC Flow Logs | Network traffic or connections | Not sure | Marcus Lee, Cloud Platform | "Engineer said maybe" |
| WAF logs | Network or security device | AWS WAF | DNS or web requests; Security alerts | Yes (IP addresses) | Marcus Lee, Cloud Platform; Cloud Security writes rules | "Maybe" |

### Acknowledgement
- [x] Checked. Comment: "I did not know what SLC and DPA mean for an internal system, and I do not see where PCI or our QSA fit in these steps."

## Part 2

Note on T3 for all blocks: no pre-filled target settings were attached to the Part 2 the owners received, so they answered against their own understanding.

### Block 1: AWS CloudTrail (Marcus Lee)
- T1: AWS CloudTrail for payments accounts, Cloud service or SaaS, collected from AWS accounts pay-prod (111111111111), pay-prod-data (111111111122), pay-stage (222222222222), pay-dev (333333333333), plus 4 engineer sandbox accounts
- T2: AWS CloudTrail, organization trail "org-trail-main", management events all regions; S3 data events only on 2 buckets in pay-prod-data
- T3: Prod: Yes, Stage: Yes, Dev: Yes, Sandbox: Yes (org trail covers every account). Data events: Prod partly, others No
- T4: Native cloud export (S3 in the CCoE log-archive account, with SQS notifications); Event stream (EventBridge, per account)
- T5: Within an hour (typically 5 to 15 minutes)
- T6: JSON (gzip files in S3)
- T7: Another tool: CCoE log-archive S3 bucket, and Cloud Security reads it into their own Splunk index for 90 days. Partly: org-wide, not filtered to payments
- T8: 1 to 10 GB (payments accounts only, about 3 GB); org-wide trail is over 100 GB
- T9: userIdentity (IAM user names, assumed-role session names containing employee emails), sourceIPAddress, request parameters (S3 object keys may hold order IDs)
- T10: CCoE (owns the trail, bucket, bucket policy and KMS key), Cloud Security (current consumer, may object to duplication)
- T11: Another team must approve: CCoE for cross-account read role and KMS key grant. Other: "We cannot change the org trail ourselves."
- X4: 8 accounts (above), us-east-1 and us-west-2 for workloads, trail covers all regions. Native export already enabled at org level, not by us.

### Block 2: EKS control plane audit logs (Marcus Lee)
- T1: EKS control plane audit logs, Container or Kubernetes, clusters pay-prod-use1, pay-prod-usw2, pay-stage-use1, pay-dev-use1
- T2: Amazon EKS 1.29 (prod), 1.30 (dev), managed node groups on Bottlerocket
- T3: Prod: Partly (api and authenticator on, audit off due to CloudWatch cost), Stage: No, Dev: No
- T4: Native cloud export (EKS to CloudWatch Logs, then subscription filter to Firehose or S3 export). Not sure which the CDL prefers.
- T5: Real time (CloudWatch, about 1 minute)
- T6: JSON
- T7: Partly: api and authenticator logs in CloudWatch only, 30-day retention. Not in Datadog or Splunk.
- T8: 10 to 100 GB (estimate about 25 GB per day across prod once audit is on; audit is noisy from controllers)
- T9: Usernames mapped from IAM roles (employee emails via SSO), source IPs. Secret and ConfigMap request bodies if audit policy level is RequestResponse: Not sure
- T10: CCoE (CloudWatch subscription and cross-account destination), FinOps (CloudWatch ingestion cost)
- T11: Change freeze: 2026-11-20 to 2027-01-05 (peak retail); Another team must approve: CCoE, PCI Compliance for CDE changes
- X4: Accounts pay-prod and pay-stage and pay-dev, us-east-1 and us-west-2. Native export available but only partly enabled.
- X8: 4 clusters. Control plane audit: yes, needed. Node logs: "Do you mean kubelet and OS journal? Not sure if needed." Application container logs: owned by SRE, see Block 3.

### Block 3: Payments application container logs (Priya Natarajan)
- T1: Payments application container logs, Container or Kubernetes, clusters pay-prod-use1, pay-prod-usw2 (namespaces payments, checkout, tokenizer-proxy, fraud-adapter)
- T2: 14 microservices (Java 17 Spring Boot, Go 1.22), Envoy sidecars, Fluent Bit 2.2 DaemonSet, Datadog Agent 7.5x DaemonSet
- T3: Prod: Yes (stdout to Datadog), Stage: Partly (Datadog, 3-day retention), Dev: No (kubectl logs only)
- T4: Already sent by an agent (Datadog Agent); Files on a server (container stdout on nodes, collectable by Fluent Bit); API (Datadog log forwarding/archives to S3)
- T5: Real time
- T6: JSON (services); Vendor format (Envoy access logs, plain text); mixed
- T7: Another tool: Datadog (prod and stage, 15-day retention, Datadog log archive to S3 for 30 days)
- T8: Over 100 GB (about 150 GB per day prod, peaks 3x during sales events)
- T9: Customer email, shipping address, customer ID, IP address, order ID, payment token. Card number (PAN): should be masked by a logging filter, but a 2025 incident logged full PAN from an exception stack trace for 6 hours. CVV: never logged, as far as we know. Envoy logs include full request URLs with query strings.
- T10: Cloud Platform (DaemonSet approval and IAM roles for service accounts), PCI Compliance, Datadog admins (if forwarding from Datadog)
- T11: Change freeze: 2026-11-20 to 2027-01-05; No new agents allowed (cluster policy limits DaemonSets in CDE, needs Cloud Platform and PCI approval); Performance testing needed (checkout latency SLO); Another team must approve: PCI Compliance
- X1 (answered because the logs are application logs, though category is Container): User ID is logged for customer and support-agent actions on payment APIs. Reads of card or customer records are not logged, only changes and payment attempts.
- X4: pay-prod account, us-east-1 and us-west-2. No native export; logs go via agent.
- X8: Need application container logs only, from 4 namespaces. Not control plane (Marcus). Not node logs.

### Block 4: VPC flow logs (Marcus Lee)
- T1: VPC flow logs, category chosen in Part 1: Network or security device (I would say Cloud service), VPCs in pay-prod, pay-prod-data, pay-stage
- T2: AWS VPC Flow Logs, version 5 custom format
- T3: Prod: Yes (to S3 in pay-prod, 14-day lifecycle), Stage: Yes, Dev: No
- T4: Native cloud export (S3, Parquet); Flow export (not NetFlow, but closest)
- T5: Within an hour (10-minute aggregation, file delivery a few minutes later)
- T6: Vendor format (space-delimited text or Parquet; no option fits)
- T7: Another tool: Cloud Security pulls prod flow logs into Security Lake (only pay-prod VPC). Partly.
- T8: 10 to 100 GB (about 60 GB per day prod)
- T9: Source and destination IPs of customers reaching the ALB (personal data under some laws)
- T10: Network team (Transit Gateway and shared VPC in network account), CCoE
- T11: Change freeze: 2026-11-20 to 2027-01-05
- X3 (form asks because of category): "No devices or sites. Not applicable. Traffic logging is per VPC, all traffic accepted and rejected." 
- X4 (not asked for this category, answered anyway): 3 accounts, us-east-1 and us-west-2, native export enabled.

### Block 5: AWS WAF logs (Marcus Lee)
- T1: WAF logs, Network or security device, web ACL "checkout-prod-acl" on the prod ALBs and CloudFront distribution
- T2: AWS WAF v2, AWS managed rule groups plus Bot Control and 12 custom rules
- T3: Prod: Yes (sampled requests only, full logging off), Stage: No, Dev: No
- T4: Native cloud export (Firehose, S3 or CloudWatch Logs; not configured)
- T5: Real time (Firehose) or Within an hour (S3)
- T6: JSON
- T7: No (only sampled requests in the console; Cloudflare is not in front of this store)
- T8: 10 to 100 GB (estimate about 20 GB per day; full request logging at peak sale traffic is larger)
- T9: Client IP, headers (cookies, Authorization header unless redacted), URI and query string. Card data should not appear in URLs, but form bodies are not logged by WAF.
- T10: Cloud Security (owns rule changes), CCoE (Firehose destination in log-archive)
- T11: Another team must approve: Cloud Security. Other: need field redaction of Cookie and Authorization headers before enabling.
- X3: "No devices. One web ACL in us-east-1 (CloudFront scope) and one per region for ALBs. Logging is per web ACL, not per rule."

## Feedback

### Requestor (Dana, product owner)
- Time: about 25 minutes (asked an engineer about B2 and Section E, and Compliance for C5 and C6). Confidence: 55%.
- Confusing or unanswerable:
  - A5 data owner: no idea who owns payment logs; fine that it is optional.
  - B4 says "Payment card data" but nothing asks whether the platform is in PCI scope (the CDE). That is the single most important fact here and I had to put it in a note.
  - C6 buckets: PCI needs exactly 12 months with 3 months readily searchable. "Up to 1 year" vs "1 to 3 years" boundary is unclear, and there is no way to state a hot or searchable period.
  - Section E: did not know whether CloudTrail belongs on my form, since CCoE collects it company-wide. A1 says "list it and add a note", which helped.
  - Section E category for flow logs and WAF: guessed. Container app logs could be Application or Container; I can pick only one.
  - Acknowledgement: SLC, DPA and PRA are privacy and healthcare-oriented; no mention of PCI or QSA evidence.
- Irrelevant for cloud/K8s: B3 (medical device), D1 note on "device estates".
- Missing:
  - "Is this system in PCI DSS scope (cardholder data environment)?" and "Could the logs contain full card numbers or security codes?" (sending CHD to the CDL brings the CDL and Splunk into PCI scope).
  - Who reviews the logs for compliance (PCI Requirement 10 needs daily review evidence; is the SOC doing that or my team?).
  - QSA or auditor contact, and whether interim evidence is acceptable.
  - Cost: our volumes are high; the "to be confirmed" chargeback is a real concern for a product budget.
- Fit of categories: Section E categories mostly fine, but cloud-native network logs (VPC flow, WAF) have no obvious home.

### Technical owner 1 (Marcus, cloud platform engineer), 4 sources
- Time: about 55 minutes total (CloudTrail 15, EKS 15, flow logs 10, WAF 10, plus a CCoE chat). Confidence: 70%.
- Confusing or unanswerable:
  - T3 refers to "target settings pre-filled" that were not in my copy. Also environments are not the unit in AWS: accounts and clusters are. One environment had several accounts.
  - T4 options miss the common AWS paths: S3 with SQS notifications, Kinesis Data Firehose, CloudWatch Logs subscription filter, Security Lake. I chose "Native cloud export" for everything, which tells the CDL little.
  - T6 has no option for VPC flow logs (space-delimited or Parquet).
  - T7 assumes a tool; the real answer for CloudTrail is "an org trail in another team's S3 bucket, also consumed by Cloud Security". No way to say "another team owns the authoritative copy".
  - T5 "Real time" vs "Within an hour" is too coarse; 5 to 15 minutes is typical for S3 delivery.
- Irrelevant for cloud/K8s: X3 for flow logs and WAF (devices, sites, rules) when Part 1 picked Network or security device. T11 "Validated or regulated system" mostly not relevant (PCI change control is the closer concept).
- Missing for this source type:
  - Shared org-level logs: "Is this log owned or collected centrally by another team (for example an AWS Organization trail or log-archive account)? Should the CDL read the existing copy or set up a new one?" Plus owner of the bucket, bucket policy and KMS key.
  - AWS account IDs per environment, and which accounts are in scope versus excluded (sandbox accounts).
  - Event scope for CloudTrail: management events only, or data events (S3, Lambda), and Insights.
  - EKS control plane log types (api, audit, authenticator, controllerManager, scheduler) and the audit policy level.
  - Encryption and access: cross-account IAM role, KMS grants, VPC endpoints or egress rules from the CDE to Databricks.
  - Cost owner for new AWS-side charges (CloudWatch ingestion for EKS audit is the blocker today).
  - Duplicates: same events reach Cloud Security's Splunk index and Security Lake; CDL should dedupe or agree on one feed.
- Fit: X4 worked well for CloudTrail and EKS. X4 plus X8 together for EKS was right. Flow logs and WAF landed in Network or security device and got X3, which did not fit; they need X4 (accounts, regions, native export). Suggest categorizing cloud-native network logs as Cloud service or showing X4 for any AWS/Azure/GCP source when A7 is a cloud.

### Technical owner 2 (Priya, SRE), 1 source
- Time: about 20 minutes (checked Datadog volume and the PAN incident ticket). Confidence: 65%, low on T9.
- Confusing or unanswerable:
  - T3 per environment: Dev has no central logging at all; fine, but the "target settings" were missing.
  - T4: Datadog already collects; is the CDL asking me to add a second agent, or fork from Datadog? The form does not say what the CDL prefers.
  - T6: mixed formats per container (JSON services, plain text Envoy); single dropdown.
  - T9 asks only about personal data; the real risk is card data (PAN, CVV) and secrets in stack traces.
  - Category: logs are application logs running in containers. I answered X1 (Application) even though not asked, because it matters for fraud and audit.
- Irrelevant for cloud/K8s: X4 asks accounts and regions, low value for app logs; "Files on a server" in T4 is a poor fit for container stdout.
- Missing for this source type:
  - "Is card data masked or tokenized before logs leave the cluster? Who enforces it (app filter, Fluent Bit filter, Datadog scanner)?" and "Has card data ever appeared in these logs?" This decides whether the CDL becomes PCI in-scope.
  - Namespaces or services in scope, and how to exclude noisy ones (health checks, debug level).
  - Peak volume factor (sales events 3x) and acceptable sampling or filtering.
  - Agent or DaemonSet constraints in the CDE (T11 option exists, good), and whether forwarding from Datadog archives is acceptable.
  - Pod and node metadata needed (cluster, namespace, pod, image tag) for investigations.
- Fit: Container or Kubernetes with X8 fitted at a high level. X8 "node logs" is unclear. Needs a way to also show X1 when container logs are application logs.

### Top changes suggested for v5
1. Add a PCI scope question in Section B (in CDE? could logs contain PAN or security codes?) and a matching T9 prompt for card data and secrets.
2. Add a "shared or centrally collected log" question (T7 option or new T): owner team, existing copy location, reuse vs new collection.
3. For cloud sources: show X4 whenever A7 includes a cloud, ask account IDs per environment, and expand T4 options (S3 with notifications, Firehose, CloudWatch Logs subscription).
4. Allow a secondary category or show X1 for container application logs; clarify X8 "node logs".
5. C6: add a "searchable or hot period" and fix the 1-year boundary; attach the T3 target settings or remove the reference.
