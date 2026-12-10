---
tag: documentation-accuracy
author: jay-flowers
category: gotcha
created_at: 2026-12-10T19:43:09Z
identity: documentation-accuracy-20261210T194309-jay-flowers
tier: draft
as_of: "website@5f52eb37a3f702118da5d335e60bd25fa668effe"
---

When a docs-sync PR renames or retires a concept (env var, flag, severity model, ranking claim, heading), the sweep must cover unchanged text too: grep the whole content tree for the old term — including other sections of the same page, the old anchor slug, and the stated consequences of any semantic model being replaced. In the Dewey v3.16.4 sync (website quick/dewey-accuracy), the DEWEY_GENERATION_MODEL → synthesis: rename left "generation model" in an untouched Prerequisites step, the deletion of the tier-ranking model left one ranking sentence inside a security warning on the same page, and heading renames would have broken any inbound anchors (grep the old slug to check). The pattern: pages, not diffs, are what readers reconcile — so reviewers should grep every old identifier the diff retires.
