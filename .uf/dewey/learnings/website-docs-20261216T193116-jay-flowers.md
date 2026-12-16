---
tag: website-docs
author: jay-flowers
category: gotcha
created_at: 2026-12-16T19:31:16Z
identity: website-docs-20261216T193116-jay-flowers
tier: draft
as_of: "website@53cdd447af083de2810a87d0761518a844d0b1a9"
---

In the unbound-force/website repo, content/docs/tutorials/_index.md maintains its "Available Tutorials" list as manual Markdown bullets; the Doks sidebar auto-generates from page weights, but the index page does not. Adding a tutorial page without adding a matching bullet leaves the tutorial absent from the section's landing page even though it renders in the sidebar. Every new tutorial page needs a hand-added index entry (all five pre-existing tutorials are listed there).
