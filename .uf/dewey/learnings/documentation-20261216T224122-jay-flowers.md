---
tag: documentation
author: jay-flowers
category: pattern
created_at: 2026-12-16T22:41:22Z
identity: documentation-20261216T224122-jay-flowers
tier: draft
as_of: "website@6fcbb003992cf80064fec61f1f09aaef89889bc1"
---

When a docs PR migrates a concept's name or operating model across a site (persona→reviewer, all-discovered→manifest-gated), grep the entire content tree for the old phrasing after editing — cross-page contradictions survive on pages outside the diff, especially pages the changed lines link to. In the unbound-force website review-model alignment (PR #723), the four files named by the prior review round were fixed, but code-review-tutorial.md (the direct link target of a changed line), contributing/_index.md, and team/_index.md still described the old all-personas council.
