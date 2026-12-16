---
tag: documentation
author: jay-flowers
category: pattern
created_at: 2026-12-16T16:30:06Z
identity: documentation-20261216T163006-jay-flowers
tier: draft
as_of: "website@f9041ce506ef55957da077a917f8a6c642772b48"
---

A docs PR that standardizes a verb describing pipeline behavior (uf.unleash "pauses" to "exits", website PR #725) should grep the whole content tree for the old verb before merging. The sweep here would have caught developer.md line 123 ("pausing only when human judgment is needed" — same file whose line 87 the PR changes to "exits"), quick-start.md line 56 ("It pauses when it needs you"), and the unleash-in-practice blog section heading "Where It Pauses" — one behavior described with three verbs (exits, halts, pauses) across pages that link to each other.
