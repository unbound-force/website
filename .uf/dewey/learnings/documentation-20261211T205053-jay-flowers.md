---
tag: documentation
author: jay-flowers
category: pattern
created_at: 2026-12-11T20:50:53Z
identity: documentation-20261211T205053-jay-flowers
tier: draft
as_of: "website@78ae97bcae8a26be5749339c911f26f573310c7f"
---

When a docs change introduces a literal tool-output token that carries a fallback meaning (e.g. `Unresolved threads (all): N`, or `unknown`), audit every new occurrence across all changed pages and attach the explanatory gloss at the FIRST occurrence on each page. Advisory issues tend to name one location, so the fix lands there while sibling paragraphs added elsewhere in the same PR go unglossed — producing a site where the term is explained everywhere except where a reader first meets it.
