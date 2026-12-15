# CDL intake form versions

Three versions of the CDL intake form, kept separately for review, plus the old Splunk questionnaire as a baseline.

| Folder | What changed | Requestor time | Requestor confidence |
| --- | --- | --- | --- |
| baseline-splunk | Old Splunk New Data Onboarding questionnaire | 25 min | about 50% |
| v1 | First CDL intake form (platform-level questions) | 35 min | about 65% |
| v2 | Plain language, per-source PHI and event type, What happens next | 20 min | about 70% |
| v3 | Split: Part 1 requestor, Part 2 technical owner per source | 15 min (plus 85 min across 5 technical owners) | about 80% |
| v3.1 | v3 with wording fixes from the v3 test (not yet re-tested) | n/a | n/a |
| v4 | General version for any log source: common core plus source category and category questions; tested on Auth0, firewalls, medical device fleet, AWS EKS | 20 to 30 min (avg 24) plus about 14 min per source | about 61% avg |
| v5 | v4 plus target settings catalogue, residency and existing-feed questions, PCI scope, secondary category, Splunk form gaps (use cases, dashboard help); re-tested on eHR and the four v4 scenarios | avg 20 min plus about 13 min per source | about 75% avg |
| v6 (lite) | Only questions that set onboarding priority or prepare the onboarding environment; coverage map included. Tested on 5 scenarios alongside the Splunk form | avg 11.6 min (Splunk 12.8) plus about 8 min per source | about 76% (Splunk 50%) |
| v6.1 | v6 plus contacts, criticality, retirement, GxP, backfill, per-source internet exposure, per-environment grid, onboard-first environment, post go-live duties (not yet re-tested) | n/a | n/a |
| v7 | Manager's brief: who you are and what you expect, PRA and DPP documents replace classification questions, no Part 2 (not yet tested) | about 10 min (estimate) | n/a |

Each folder has the workbook, the form text, and the test results. `v3/comparison_all_versions.md` `v4/comparison_v4_four_scenarios.md` `v5/comparison_v5_five_scenarios.md` and `v6/comparison_v6_v5_splunk.md` have the scorecards and the decisions needed before go-live.

**Note:** all test submissions are simulated role-play using a hypothetical eHR request. Names, systems, dates and answers in the `test_*` files are invented for testing the form and are not real data or real people's answers.
