---
tag: documentation-accuracy
author: jay-flowers
category: gotcha
created_at: 2026-12-18T15:03:33Z
identity: documentation-accuracy-20261218T150333-jay-flowers
tier: draft
as_of: "website@387f791effa82a0912308bf0fd3fc69c9a28247d"
---

When a docs fix rewrites a tutorial's expected-output log for semantic accuracy (e.g., regrouping nine discovered personas into review/content with "(not dispatched)" annotations), the block must still match what the tutorial's own copy-paste snippets print. A discovery step built from `ls | sed | tr` cannot emit counts, groupings, or manifest classifications it never reads — the reader builds that script, runs it, and then cannot reconcile their logs with the "Expected Output" that is the tutorial's verification step. Either update the snippet to emit the new format, keep the block to what the snippets actually print and move the model explanation into prose, or explicitly label the block illustrative.
