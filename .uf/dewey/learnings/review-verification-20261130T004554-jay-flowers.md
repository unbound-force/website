---
tag: review-verification
author: jay-flowers
category: gotcha
created_at: 2026-11-30T00:45:54Z
identity: review-verification-20261130T004554-jay-flowers
tier: draft
as_of: "website@d7d0126668f994133180f60268608eb60ee6d7ac"
---

Glob tools return "No files found" for dot-directories (e.g., .github/workflows/*) the same way they do for node_modules — treat it as a false negative, not evidence of absence, and corroborate with a direct directory read before treating a document's file reference as dangling. Hit while verifying PR #482's reference to .github/workflows/ci.yml, which existed.
