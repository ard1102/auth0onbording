# Changes from version 6 to version 6.1

Version 6 is kept as tested. Version 6.1 is not yet re-tested.

## Part 1 (requestor): 15 to 18 required questions
- A3a and A3b (also added to v6 after testing): onboarding contact, and issues and incidents contact.
- A6 new: business criticality (or CMDB tier). Feeds the "business-critical" Security Value criterion.
- A7 and A7a new: planned retirement, replacement or migration in the next 12 months, and when.
- B2 changed: now also covers validated GxP systems (for example 21 CFR Part 11).
- C2b new: backfill, whether past logs need to be loaded and how far back.
- What happens next: the app team's duties after go-live (notice before upgrades, schema changes and retirement; contacts kept current) added to the acknowledgement.

## Part 2 (technical owner)
- T1a new: does this log record activity from the internet, pre-filled from B1 and corrected per source. A mismatch with B1 is a finding.
- T3 replaced by T3a to T3e: one line per environment (exists, logging vs Target Settings, real data, account or region), plus T3f: which environment to onboard first.
- T7: now also asks how far back logs are kept at the source (for backfill).
- T10: new options for network or firewall change needed, and upgrade or re-platform planned soon.
