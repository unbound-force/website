---
tag: documentation-consistency
author: jay-flowers
category: pattern
created_at: 2026-11-30T00:45:51Z
identity: documentation-consistency-20261130T004551-jay-flowers
tier: draft
as_of: "website@d7d0126668f994133180f60268608eb60ee6d7ac"
---

When correcting a false claim in AGENTS.md (or any widely-echoed doc), grep the whole file and repo for residual occurrences of the old phrasing before merging: PR #482 fixed "Hugo is installed via npm" at AGENTS.md:28, but the same "Hugo (via npm/thulite)" phrasing survived in ~11 auto-appended Active Technologies/Recent Changes ledger entries (AGENTS.md ~426–445) and in historical spec plan files, leaving the document internally inconsistent. Changed-line review confinement never surfaces those residuals.
