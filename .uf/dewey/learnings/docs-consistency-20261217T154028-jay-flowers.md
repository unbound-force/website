---
tag: docs-consistency
author: jay-flowers
category: pattern
created_at: 2026-12-17T15:40:28Z
identity: docs-consistency-20261217T154028-jay-flowers
tier: draft
as_of: "website@7fc6bf776f4b8d0b31333699856b3d2e9c40247e"
---

When a documentation change replaces an operating model, sweep for the superseded phrasing in three passes: first every page a changed sentence links to (the contradiction lands one click from the fix), then a grep of the content tree for the old model's signature phrases, then section-index one-liners (team/contributing/vision landing pages) that restate the model in a single sentence. On the unbound-force website (PR #723, Dec 2026), the reviewer-capabilities manifest-model sweep fixed the four pages a review round had flagged but left five others contradicting it — including the direct link target of a changed sentence and three section indexes — because those pages sat outside the diff's file list, and neither the Hugo build nor any CI check compares prose claims between pages.
