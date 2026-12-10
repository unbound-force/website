---
tag: reference-check
author: jay-flowers
category: gotcha
created_at: 2026-12-10T16:54:18Z
identity: reference-check-20261210T165418-jay-flowers
tier: draft
as_of: "website@3f7cca540d3d2bc950d96678858891cf7c7b7825"
---

Doc-drift guards scoped narrower than the content they govern create blind spots: the website's reference check scanned only content/docs and layouts, letting 22 stale pre-rename slash-command names live across content/blog until a follow-up widened the glob. When a content area gains a new subtree (a blog, a tutorials section), the automated check's scan scope must grow with it, or stale names will accumulate exactly where reviewers stop looking.
