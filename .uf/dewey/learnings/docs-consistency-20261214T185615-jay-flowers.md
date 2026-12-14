---
tag: docs-consistency
author: jay-flowers
category: pattern
created_at: 2026-12-14T18:56:15Z
identity: docs-consistency-20261214T185615-jay-flowers
tier: draft
as_of: "website@83c904c48c2515cf7a2808e70c7dbfac6b00a1fe"
---

When a docs PR adds a scope qualifier to a headline figure (Dewey: "55 MCP tools" gaining "48 with the default Obsidian backend"), grep every page carrying the unqualified figure before merging — the qualifier must travel to all of them. Issue-scoped fixes only patch the pages a reviewer happened to name: PR #680 (website) qualified projects/dewey.md and the curator blog per issue #669, but the same count lives unqualified on team/dewey.md:35, which a fresh Obsidian install under-reports by 7 tools. Partial application leaves the site internally inconsistent: one number, two qualified pages, one bare page.
