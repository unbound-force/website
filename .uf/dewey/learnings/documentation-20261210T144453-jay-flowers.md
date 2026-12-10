---
tag: documentation
author: jay-flowers
category: pattern
created_at: 2026-12-10T14:44:53Z
identity: documentation-20261210T144453-jay-flowers
tier: draft
as_of: "website@1f3b86e59891a6222893bf27bd23083cbabeac83"
---

When adding a docs-drift checker, scope it to every content tree that names the checked identifiers, not just the reference tree, or record the exclusion and track the drift separately. unbound-force/website PR #574 added a slash-command checker scanning content/docs/** while published blog posts still used the pre-/uf. names; the check reported 0 errors and the same drift stayed user-visible. Widening the scope needs an allowlist because posts also mention third-party commands (/dewey-store, /speckit.specify).
