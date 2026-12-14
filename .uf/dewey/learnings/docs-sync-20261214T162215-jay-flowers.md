---
tag: docs-sync
author: jay-flowers
category: pattern
created_at: 2026-12-14T16:22:15Z
identity: docs-sync-20261214T162215-jay-flowers
tier: draft
as_of: "website@dd573d10711972be1da772a0452379948c0a3f3d"
---

When syncing website docs to a new tool release, sweep the entire content tree for the old behavior's vocabulary — not just the sections being rewritten. Restatement surfaces (tool-degradation tables, summary tables, blog checklists) carry old claims forward invisibly and are missed by section-scoped edits; in the uf v0.25.0 sync, a degradation-table cell ('Dewey auto-resolves clarification questions') contradicted body text updated in the same PR.
