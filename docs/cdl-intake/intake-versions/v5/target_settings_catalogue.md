# CDL Target Settings Catalogue (draft)

One entry per source category. The CDL team attaches the matching entry to each Part 2 so technical owners can answer T3 ("is this logging switched on today?") against a clear target.

**Status:** proposed starting point. Detection engineering should confirm the minimum events per category before go-live.

| Category | Minimum events to have switched on | Preferred collection pattern | Notes |
| --- | --- | --- | --- |
| Application | Sign-ins (success and failure), sign-outs, role or permission changes, admin actions, access to sensitive records (reads, not only changes), export or bulk download, API key or token use | Application writes structured logs (JSON) to a file, API or event stream | Each event should carry a user ID, timestamp with time zone, source IP and outcome |
| Database | Logins (success and failure), privilege and role changes, schema changes (DDL), access to tables holding sensitive data, audit configuration changes | Native database audit to a table or file, collected by the CDL connector | Query text can contain sensitive data; flag it in T9 |
| Operating system or server | Windows: logons and failures (4624, 4625), special privileges (4672), process creation with command line (4688), account and group changes (4720, 4728, 4732), audit policy changes (4719), log cleared (1102). Linux: authentication log, sudo use, auditd rules for privileged commands and file changes | Existing forwarder where one is already approved; otherwise syslog or agent agreed with the server team | Confirm whether logs already go to Splunk through a forwarder |
| Network or security device | Traffic logs (session end, allowed and denied), threat or IPS logs, URL or web filtering, system logs, configuration change logs, VPN or remote access logs | From the manager or log collector where one exists, rather than each device | Record rules with logging off and any privacy exclusions (X3) |
| Cloud service or SaaS | AWS: CloudTrail management events in all regions; GuardDuty findings; VPC flow logs where agreed. Azure: Activity log, Entra ID sign-in and audit logs, diagnostic settings for key services. Google Cloud: Admin Activity and Data Access audit logs. SaaS: admin and user activity audit logs | Native export to cloud storage with notifications, or an event stream | Note who owns any organization-level copy (T7) and the landing account and region |
| Identity | User sign-ins (success, failure, MFA), admin sign-ins, user and group changes, role assignments, application or client changes, policy changes, token or session revocation | Vendor log stream or event bus | Check vendor log retention by plan (X5) |
| Endpoint or EDR | Detections and alerts, response actions, policy and sensor health changes, and process, network and file telemetry where the vendor stream offers it | Vendor stream or API | Telemetry volume can be very high; agree scope first |
| IoT or medical device | Device authentication, configuration and firmware changes, security events, connectivity changes, management platform admin actions | Through the gateway or management platform, not from each device | Changes to regulated devices follow quality design controls; separate security events from clinical data |
| Container or Kubernetes | Control plane audit logs (for EKS: api, audit, authenticator; controllerManager and scheduler optional), cluster role and binding changes, node logs only if agreed, application container logs for agreed namespaces | Native control plane export plus an agreed log collector for containers | Container logs may contain sensitive data; flag in T9 |

## How to use

1. When sending Part 2, attach the row for each source's primary and secondary category.
2. The technical owner answers T3 per environment against this row.
3. Gaps (events off) feed the Effort score and become onboarding tasks.
