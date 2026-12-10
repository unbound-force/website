---
tag: content-ops
author: jay-flowers
category: gotcha
created_at: 2026-12-10T16:54:15Z
identity: content-ops-20261210T165415-jay-flowers
tier: draft
as_of: "website@3f7cca540d3d2bc950d96678858891cf7c7b7825"
---

Before find-replacing a product token in page titles or frontmatter, grep the content tree for the resulting strings. On the unbound-force website, correcting a stale command name (/review-pr → /uf.review-pr) in one blog post's title made it byte-identical to another live post's title, creating duplicate <title>/Open Graph titles across two overlapping posts. The pre-fix divergence was purely the stale token — the rename silently manufactured the collision, and only a title-string search across the site would have caught it before merge.
