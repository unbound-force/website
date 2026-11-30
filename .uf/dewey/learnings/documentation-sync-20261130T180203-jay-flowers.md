---
tag: documentation-sync
author: jay-flowers
category: pattern
created_at: 2026-11-30T18:02:03Z
identity: documentation-sync-20261130T180203-jay-flowers
tier: draft
as_of: "website@962333b6ff08367ba2eae90a37d5eb6e02fed18b"
---

When syncing configuration documentation from an upstream repo into a docs site, grep the site for the feature's introducing content before porting the reference. If no page introduces the workflow, the sync PR must add a minimal intro (2-4 sentences sourced from the upstream repo) or link to one — configuration knobs documented for an unexplained workflow fail the so-what test for first-time readers, and the gap compounds when a mention lands in a getting-started/installation path. Observed on unbound-force/website PR #492 (dewey distill grouping sync): four pages gained calibration references while the term "distill" appeared nowhere else on the site.
