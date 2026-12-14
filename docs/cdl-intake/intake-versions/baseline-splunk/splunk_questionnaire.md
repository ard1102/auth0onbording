# Splunk New Data Onboarding questionnaire (the old form, used before the CDL)
1. Why is this data being requested to be logged to SIEM (Splunk)? (Is this compliance or audit related? Why do you want this data in Splunk?)
2. Data Source Name (e.g. 'McAfee, Web Proxy Activity Logs')
3. Data Source Description (e.g. 'Firewall log event data' or 'Application web server log event data for application')
4. Data Sourcetype (e.g. Security, Application, Privacy, Network, Authentication, etc.)
5. Data Owner (the team or individual that owns the data and has the right to forward it and share it with others)
6. Technical Contact Individual (responsible for helping configure log collection; first point of contact for issues)
7. Intended Data Source Use Cases (what is this data going to be used for once it is in Splunk, i.e. what are the use cases?)
8. Predicted Daily Data Volumes (50GB, 100GB or 200GB etc)
9. How many users will need access to Splunk environment?
10. Need assistance from Splunk Engineering Team for Dashboards, Reports & Alerts? (Yes or No)
11. Retention Requirements (30 Days, 90 Days, 1 Year or more)
12. Collection Information (File, TCP Syslog, UDP Syslog, File Monitor. If file based and not on a network share, a Splunk Universal Forwarder must be installed on the host)
13. Is there a Splunk App or TA available? If yes, name them. If unknown, answer the same
14. Sample Log Event (paste a raw example event)
15. Who will be reviewing the data? (Team name or individuals and their contacts)
16. Is the data critical? (If not critical, it goes in the appropriate index. If critical, its own index with strict restrictions)
17. Does the data contain any regulations? (GDPR, HIPAA, PCI, etc)
18. Please provide Privacy Sensitivity Classification (Ref policy I1-05): Highly Restricted / Restricted / Internal Use Only / Public / Does Not Apply (No Structured Data). Please also provide evidence from supporting submitted documentation.
