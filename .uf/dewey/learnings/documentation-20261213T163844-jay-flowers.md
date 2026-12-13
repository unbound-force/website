---
tag: documentation
author: jay-flowers
category: pattern
created_at: 2026-12-13T16:38:44Z
identity: documentation-20261213T163844-jay-flowers
tier: draft
as_of: "website@d49fed317e3d80622f0363703b04f7b1c2ef0073"
---

In the unbound-force/website repo, AGENTS.md's "Reference check" section is the canonical prose description of scripts/check-reference.py and .github/workflows/reference-check.yml. Any PR that adds a check category or CLI flag to the reference check should update that section in the same PR, including whether the flag is required locally (omitting --dewey-version skips the dewey check), so the repo-level description stays exhaustive.
