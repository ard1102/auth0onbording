# Splunk Form Test: AWS EKS Payments Workload

Role-play test of the old Splunk New Data Onboarding questionnaire. Requestor: Dana Whitfield, Product Owner, Digital Commerce Payments. Facts from v5_test_aws.md. All names and numbers invented.

Submission choice: ONE combined form. The form reads as one source per submission (Q2, Q3, Q4, Q12 to Q14), but five forms of 18 questions each was too much. I listed all five sources in Q2 and gave per-source lines only where I had an answer. I asked Marcus Lee (Cloud Platform) two things on Teams: daily volumes (Q8) and how the logs get out (Q12).

## Filled form

1. **Why in Splunk?** Compliance/audit. Our PCI assessor (QSA) found Kubernetes audit logs and some AWS logs for the card environment are not centrally kept or reviewed (PCI DSS Req 10). Next assessment 2027-04-30. Also useful for fraud and incidents.
2. **Data Source Name:** Payments cluster "checkout-payments" (AWS EKS): (a) AWS CloudTrail, (b) EKS control plane logs, (c) Payments app container logs, (d) VPC flow logs, (e) AWS WAF logs.
3. **Description:** Logs for the checkout and card payment services: AWS API activity, Kubernetes admin activity, application logs (Java/Go microservices), network traffic, and web firewall requests for the checkout API.
4. **Sourcetype:** (a) Security/Cloud, (b) Security/Authentication, (c) Application, (d) Network, (e) Network/Security. Not sure these are the right words.
5. **Data Owner:** Dana Whitfield, Digital Commerce Payments (or Head of Digital Commerce, not sure). Note: CloudTrail copy is owned by CCoE, not us.
6. **Technical Contact:** Marcus Lee, Cloud Platform (a, b, d, e); Priya Natarajan, Commerce SRE (c).
7. **Use Cases:** PCI Req 10 evidence (logs kept and reviewed), threat alerts, incident investigation, fraud monitoring.
8. **Daily Volume:** Per Marcus: CloudTrail about 3 GB, EKS about 25 GB (once audit is turned on), app logs about 150 GB (Priya's number via Marcus), flow logs about 60 GB, WAF about 20 GB. Roughly 260 GB/day total, higher at sales events. Option list stops at 200GB, so I wrote it in.
9. **Users needing Splunk access:** Unknown. Maybe 3 to 5 from my team plus Fraud. Does PCI Compliance need access?
10. **Need Splunk Engineering help (dashboards, reports, alerts)?** Yes.
11. **Retention:** 1 Year or more (PCI: 12 months, 3 months searchable).
12. **Collection Information:** Per Marcus: none of these options fit, it is all cloud. CloudTrail is in an S3 bucket owned by CCoE; EKS goes to CloudWatch (audit log currently off); app logs go to Datadog via an agent; flow logs in S3; WAF logging not set up yet. We cannot install a Universal Forwarder in the payments cluster (no new agents allowed). Change freeze until 2027-01-05.
13. **Splunk App or TA?** Unknown. Marcus thinks there is an AWS add-on.
14. **Sample Log Event:** Unknown. Will ask engineers if needed. Not pasting app logs here in case they contain card data.
15. **Who reviews the data?** Unknown. SOC? PCI Compliance office? My team? Nobody has told us who does the Req 10 review.
16. **Is the data critical?** Yes (card environment, PCI).
17. **Regulations:** PCI. Possibly GDPR for travelling customers (unsure). Not HIPAA.
18. **Privacy Classification:** Highly Restricted. Evidence: Unknown what to attach. PCI review reports exist; app logs leaked full card numbers once (2025). Policy I1-05 not available to me.

## Feedback

- **Time:** about 15 minutes (two Teams questions to Marcus, about 5 minutes of waiting).
- **Confidence:** about 40%. Q1, Q7, Q11, Q17 fine; Q4, Q12, Q13, Q14, Q15, Q18 mostly guesses or Unknown.
- **Overwhelm:** 3 of 5. Short and plain, but a third of it is Splunk plumbing (forwarders, TAs, sourcetypes, sample events) that a product owner cannot answer, so it felt quick but not useful.

**Confusing**
- One source per form or combined? Not stated. Five forms would repeat Q1, Q5 to Q11, Q15 to Q18 five times.
- Q12 options are all on-premise (syslog, file, forwarder). Nothing for S3, CloudWatch, Datadog or Firehose.
- Q8 option list tops out at 200GB; our total is higher and peaks are not asked.
- Q4 "Sourcetype" means something specific in Splunk; the examples are categories, so I was unsure which was wanted.
- Q18 asks for evidence and policy I1-05, which I do not have.
- Q5 owner vs Q6 contact: CloudTrail copy is owned by another team (CCoE), no place to say that cleanly.

**Expected to be asked or told, but was not**
- That data goes to the CDL first, then Splunk (form says Splunk only). Nothing about US/EU or where data is stored.
- Card data in logs: no question on PAN or masking. Q17 "PCI" is a single word, so the 2025 leak only fits in Q18.
- Which environments (prod, stage, dev, sandboxes) and whether non-prod has real data.
- Whether the data already lives elsewhere (Datadog, Cloud Security's Splunk index, Security Lake) and whether that keeps running. Risk of duplicate ingestion.
- Approvals and blockers: change freeze, PCI Compliance sign-off for CDE changes, CCoE approval for CloudTrail access, new cloud cost (CloudWatch about USD 9k/month, who pays?).
- Deadline field: my audit date (2027-04-30) had to go in Q1.
- What happens next: timeline, dev to prod gates, CR, what my team must do. No acknowledgement section.
- Who performs PCI Req 10 log review and whether interim evidence is acceptable to the QSA.

**Compared with v5 intake form:** faster (15 vs 22 min) but much lower confidence (40% vs 70%). The old form captures the "why" well but misses PCI scope, environments, existing copies, owners per source, blockers, and next steps, which v5 covers.
