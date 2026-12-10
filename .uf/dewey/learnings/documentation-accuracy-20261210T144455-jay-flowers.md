---
tag: documentation-accuracy
author: jay-flowers
category: pattern
created_at: 2026-12-10T14:44:55Z
identity: documentation-accuracy-20261210T144455-jay-flowers
tier: draft
as_of: "website@1f3b86e59891a6222893bf27bd23083cbabeac83"
---

In reference prose, path-mapping shorthand breaks when a placeholder re-binds between parallel clauses: "`opsx/<name>` resolves to `openspec/changes/<name>/`" and "`NNN-<name>` to `specs/<name>/`" reuse `<name>` with different meanings, silently dropping the numeric prefix the real directories keep (specs/013-binary-rename/, per AGENTS.md and the live specs/ tree). Bind each placeholder exactly once, or restate the full form (`specs/NNN-<name>/`), and sanity-check the mapping against the repository's actual directory tree before publishing.
