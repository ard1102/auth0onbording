# Intake Form v6 Test: AWS EKS Payments Workload

Role-play test. All names, IDs and numbers are invented. Facts, people and knowledge limits match v5_test_aws.md.

Cast: Dana Whitfield (requestor, Product Owner, Digital Commerce Payments, not a logging expert); Marcus Lee (Cloud Platform: CloudTrail, EKS control plane, VPC flow, WAF); Priya Natarajan (Commerce SRE: container logs). CCoE owns the org trail and log-archive account; Cloud Security consumes it; PCI Compliance owns the QSA relationship.

## Part 1

### A. About the platform
- A1: Payments Kubernetes cluster ("checkout-payments" on AWS EKS)
- A2: Runs checkout and card payment services for the consumer web store. Customers plus order, fraud and finance systems rely on it.
- A3: Dana Whitfield, Digital Commerce Payments, dana.whitfield@example.com
- A4: AWS
- A5: US only (us-east-1, us-west-2; some customers are travellers or expats, ignored)

### B. Risk
- B1: Yes (checkout API behind AWS WAF and ALB)
- B2: No
- B3: Payment card data; Personal data; Credentials or secrets
- B3a: Yes, and logs may contain card data (PAN leaked into logs once)
- B3b: Not sure (consumers, no BAA or DPA; do processor agreements count?)
- B4: Not sure (stage uses test cards; unsure about database copies in dev)

### C. Purpose and timing
- C1: Compliance or audit evidence (main); Threat alerts; Incident investigation; Fraud monitoring; Longer retention
- C1a: Skipped
- C2: Audit finding
- C2a: 2027-04-30 (next PCI DSS assessment), reference pending
- C3: 12 months (PCI also wants 3 months immediately searchable; no place to say it)
- C4: My team; Audit or compliance; Other: fraud team (maybe)

### D. Log sources

| Source name | Category | Product | Sensitive? | Technical owner | Notes |
|---|---|---|---|---|---|
| AWS CloudTrail (payments accounts) | Cloud or SaaS | AWS CloudTrail | Not sure | Marcus Lee, Cloud Platform | CCoE holds org trail copy; Cloud Security reads it |
| EKS control plane logs | Container or Kubernetes | Amazon EKS | Not sure | Marcus Lee, Cloud Platform | About 4 clusters |
| Payments app container logs | Container or Kubernetes | Java and Go services on EKS | Yes | Priya Natarajan, Commerce SRE | In Datadog today; past card number leak |
| VPC flow logs | Cloud or SaaS | AWS VPC Flow Logs | Not sure | Marcus Lee, Cloud Platform | Cloud Security pulls some into Security Lake |
| WAF logs | Cloud or SaaS | AWS WAF | Yes | Marcus Lee, Cloud Platform | Cloud Security writes the rules |

### What happens next
- [x] Checked. Comment: "Step 4 now names PCI Compliance, good. Still do not know what SLC means, and lead times and cost are 'to be confirmed' with an April deadline."

## Part 2

Catalogue rows attached by primary category (Cloud service or SaaS; Container or Kubernetes).

### 1. AWS CloudTrail (Marcus), X4
- T1: US
- T2: CloudTrail org trail "org-trail-main"; management events all regions
- T3: Prod Yes, Stage Yes, Dev Yes, sandboxes Yes (org trail). GuardDuty on but owned by Cloud Security, not in scope here
- T4: Native cloud export; Cloud storage with notifications
- T5: A central copy held by another team
- T6: Within an hour
- T7: CCoE log-archive S3 (us-east-1) plus Cloud Security Splunk index (90 days). Must continue.
- T8: 1 to 10 GB
- T9: Employee emails in assumed-role sessions, source IPs
- T10: Another team must approve
- T11: CCoE owns trail, bucket policy and KMS key; they should get this form
- T12: Skipped
- X4: pay-prod, pay-prod-data, pay-stage, pay-dev, plus 4 sandboxes (exclude?). Workloads in us-east-1, us-west-2

### 2. EKS control plane (Marcus), X8
- T1: US
- T2: Amazon EKS 1.29 (prod, stage), 1.30 (dev)
- T3: Prod Partly (api, authenticator on; audit off for cost), Stage none, Dev none
- T4: Native cloud export; Event stream
- T5: A vendor or management cloud (CloudWatch Logs, closest fit)
- T6: Real time
- T7: CloudWatch only, 30 days. CDL can replace it.
- T8: 10 to 100 GB (with audit on)
- T9: Employee emails, source IPs; maybe Secret bodies depending on audit level
- T10: Change freeze (2026-11-20 to 2027-01-05); New cost (about USD 9k per month CloudWatch); Another team must approve (PCI Compliance)
- T11: CCoE, FinOps
- T12: Who pays for audit ingestion?
- X8: pay-prod-use1, pay-prod-usw2, pay-stage-use1, pay-dev-use1. All namespaces (control plane)

### 3. Payments app container logs (Priya), X8
- T1: US
- T2: 14 services, Java 17 Spring Boot and Go 1.22, Envoy sidecars, Datadog Agent 7.5x
- T3: Prod Yes (stdout to Datadog), Stage Partly, Dev none
- T4: Agent or forwarder; Cloud storage with notifications (Datadog S3 archive)
- T5: A log collector; A vendor or management cloud
- T6: Real time
- T7: Datadog, US, 15 days plus 30-day S3 archive. Must continue for ops.
- T8: 100 to 500 GB (about 150 GB, 3x at sales peaks)
- T9: Customer email, address, IP, order ID, payment token; PAN masked by filter but leaked for 6 hours in 2025; Envoy logs full URLs; secrets possible in debug exceptions
- T10: Change freeze; No new agents allowed; Another team must approve (PCI Compliance, Cloud Platform)
- T11: Datadog admins, Cloud Platform
- T12: Prefer forking from Datadog over a second DaemonSet
- X8: pay-prod-use1, pay-prod-usw2; namespaces payments, checkout, tokenizer-proxy, fraud-adapter. Exclude health checks and debug

### 4. VPC flow logs (Marcus), X4
- T1: US
- T2: VPC Flow Logs v5 custom format
- T3: Prod Yes, Stage Yes, Dev none ("where agreed": is Dev a gap?)
- T4: Native cloud export; Cloud storage with notifications
- T5: A central copy held by another team (prod, Security Lake); Each device or host (per-account S3)
- T6: Within an hour
- T7: Security Lake (pay-prod only, Cloud Security). Their call whether it continues.
- T8: 10 to 100 GB
- T9: Customer IPs
- T10: Change freeze
- T11: Cloud Security, Network team
- T12: Skipped
- X4: pay-prod, pay-prod-data, pay-stage; us-east-1, us-west-2

### 5. WAF logs (Marcus), X4
- T1: US
- T2: AWS WAF v2, managed rules, Bot Control, 12 custom rules
- T3: Cloud row does not cover WAF. Guessed: Prod Partly (sampled only), Stage none, Dev none
- T4: Event stream; Cloud storage with notifications
- T5: Not sure (not configured; would be Firehose to log-archive)
- T6: Real time
- T7: No
- T8: 10 to 100 GB
- T9: Client IP, cookies, Authorization header, query strings
- T10: New cost; Another team must approve (Cloud Security)
- T11: Cloud Security, CCoE
- T12: Must redact Cookie and Authorization headers before enabling
- X4: pay-prod; us-east-1 (CloudFront and ALB), us-west-2 (ALB)

## Feedback

### Requestor (Dana)
- Time: about 14 minutes (v5: 22). Confidence: about 70%.
- Overwhelm: 2. Short and plain; only the PCI and contract questions made me stop.
- Confusing: B3b, does a payment processor agreement count? C4 "No one else" still sits in a multi-select. SLC still unexplained.
- Missing: 3-month searchable retention (PCI Req 10) has no field; who performs the PCI log review (SOC or my team); QSA contact; statement that PAN in logs puts CDL and Splunk in PCI scope; cost and lead times against an April deadline.

### Technical owner 1 (Marcus, 4 sources)
- Time: about 32 minutes (CloudTrail 7, EKS 10, flow 6, WAF 9) (v5: 45). Confidence: about 80%.
- Overwhelm: 3. Each source is easy, but repeating T1 to T12 four times is tedious.
- Confusing: Cloud row still lists GuardDuty, still says "where agreed", still has no WAF entry. T5 "vendor cloud" for CloudWatch is a stretch. T11 lets me name CCoE, but the form still came to me first.
- Missing: CloudTrail data events on card data buckets; EKS audit policy level (decides if secrets reach logs); cross-account access, KMS and network path to Databricks; dedupe with Cloud Security's Splunk index and Security Lake. Would like "same as previous source" for shared answers (T1, T10, X4).
- Positive: T12 Notes and multi-select T5 fixed v5 complaints; T3 per environment was quick with the EKS row.

### Technical owner 2 (Priya, 1 source)
- Time: about 15 minutes (v5: 22). Confidence: about 75%.
- Overwhelm: 2. Clear, and T9 gave room for the PAN incident.
- Confusing: Only the Container row was attached; v5's Application row and X1 are gone, so nobody asked whether user IDs and record reads are logged. Unsure whether T3 gaps become my backlog during a freeze.
- Missing: where PAN masking is enforced and whether CDL scans for PAN on ingest; required pod metadata (cluster, namespace, pod, image tag); Datadog fork vs new agent as an explicit option.

### Summary vs v5
| Role | v5 | v6 |
|---|---|---|
| Requestor | 22 min, 70% | 14 min, 70%, overwhelm 2 |
| Cloud engineer | 45 min, 80% | 32 min, 80%, overwhelm 3 |
| SRE | 22 min, 75% | 15 min, 75%, overwhelm 2 |

Top fixes: catalogue Cloud row (WAF, "where agreed", GuardDuty, CloudTrail data events, EKS audit level); "same as previous" for multi-source owners; route Part 2 to the central-copy team; add searchable-retention and PCI log-review owner to Part 1; restore an app-logging question (user IDs, record reads) for container sources running applications.
