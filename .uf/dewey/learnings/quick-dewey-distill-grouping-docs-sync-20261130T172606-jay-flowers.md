---
tag: quick-dewey-distill-grouping-docs-sync
author: jay-flowers
category: gotcha
created_at: 2026-11-30T17:26:06Z
identity: quick-dewey-distill-grouping-docs-sync-20261130T172606-jay-flowers
tier: draft
as_of: "website@b8c4ad3c5bbd9e8325ba0ba338d9dac5eaa9f5d2"
---

When a /uf.unleash run pauses because the review-dispatch planner fails closed on missing .uf/reviewer-capabilities.yaml entries, the recovery that works is: obtain explicit human consent for the manifest repair through the orchestrator's pause-relay gate, register the missing personas with capability: review and their documentation scopes, and treat the manifest edit as part of the change's diff — flag it in the dispatch's review_context so the council reviews it alongside the content changes. On the resumed run the planner returns ready, the repaired personas join the panel as host-fallback runs, and in the dewey distill grouping docs sync (website issue #481, 2026-11-30) those two repaired personas (divisor-pr and divisor-techwriter) produced all eight advisory findings while the four baseline reviewers approved cleanly. The lesson: a fail-closed planner on a persona-manifest gap is a configuration repair, not a code problem, and the repaired reviewers are often the ones with the most to say about the change.
