---
tag: documentation
author: jay-flowers
category: pattern
created_at: 2026-12-18T14:59:12Z
identity: documentation-20261218T145912-jay-flowers
tier: draft
as_of: "website@387f791effa82a0912308bf0fd3fc69c9a28247d"
---

When a documentation PR fixes a terminology or numerical consistency issue, grep the whole content tree for the stale phrasing before declaring the fix complete — hunk-scoped fixes routinely leave same-file and sibling instances behind. Example: a PR correcting the Divisor reviewer count to the six-persona model at code-review-tutorial.md:42 left "5+ parallel reviewers" at line 236 of the same file and "5+ specialized review agents" in architecture.md, manufacturing an intra-page contradiction that did not exist before the fix (both lines previously agreed on "5+").
