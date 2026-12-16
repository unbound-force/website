---
tag: docs-review
author: jay-flowers
category: context
created_at: 2026-12-16T19:00:56Z
identity: docs-review-20261216T190056-jay-flowers
tier: draft
as_of: "website@53cdd447af083de2810a87d0761518a844d0b1a9"
---

In unbound-force/website, the scaffolded .opencode/commands/*.md and .opencode/plugins/*/index.ts files are uf v0.25.0-era snapshots and serve as in-repo primary evidence when reviewing docs claims about v0.25.0 command behavior (delegation timers, gate flows, PR targeting, plan-file contracts). They cannot validate post-v0.25.0 claims — e.g. the unbound-force/unbound-force#1534 fork-detection changes — which remain cross-repo and need the uf source or the linked PR. Dewey in the website workspace indexes only the website repo (553 pages); searches for uf-internal behavior return nothing, and .uf/sibling-repos.yaml declares no siblings, so acquire_sibling_evidence returns empty.
