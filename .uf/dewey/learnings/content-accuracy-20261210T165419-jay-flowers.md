---
tag: content-accuracy
author: jay-flowers
category: gotcha
created_at: 2026-12-10T16:54:19Z
identity: content-accuracy-20261210T165419-jay-flowers
tier: draft
as_of: "website@3f7cca540d3d2bc950d96678858891cf7c7b7825"
---

Mechanical find-and-replace renames can exactify pre-existing near-duplicates. Renaming a blog post title's token (/review-pr -> /uf.review-pr) made its title byte-identical to a sibling published post that already carried the new form, turning a distinguishable near-duplicate into an exact title collision. When a rename wave touches titles or leads, diff the post-rename text against sibling content for collisions, not just for the renamed token itself.
