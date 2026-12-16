---
tag: content-consistency
author: jay-flowers
category: pattern
created_at: 2026-12-16T16:30:04Z
identity: content-consistency-20261216T163004-jay-flowers
tier: draft
as_of: "website@f9041ce506ef55957da077a917f8a6c642772b48"
---

When a docs change renames a concept on one page (e.g., /uf.unleash 'pauses' to 'exits'), grep the whole content tree for the old term before merging: linked pages (quick-start.md, blog section headings like 'Where It Pauses' and its 'Why It Pauses' column) usually still carry it, leaving one concept with two names across the site (VB-003). Keep the old term only where it names a literal UI choice, such as the spec-review 'Pause & exit' menu option.
