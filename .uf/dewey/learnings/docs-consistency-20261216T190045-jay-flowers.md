---
tag: docs-consistency
author: jay-flowers
category: pattern
created_at: 2026-12-16T19:00:45Z
identity: docs-consistency-20261216T190045-jay-flowers
tier: draft
as_of: "website@53cdd447af083de2810a87d0761518a844d0b1a9"
---

When a documentation change describes a tool's new behavioral model that supersedes an older documented one, grep the site's content tree for the superseded claims before merging — the pages carrying them will contradict the new reference silently. On the unbound-force website (Dec 2026), uf v0.25.0's reviewer-capabilities registration gate and scope-based panel selection were documented in reference/config.md's new Review Council Configuration section, but common-workflows.md still said the council "launches all of them in parallel" and that content personas (Scribe/Herald/Envoy) "are also discovered and invoked", and council-review-action.md still said adding a persona needs "no configuration change" via "the same discovery mechanism used by the local /uf.review-council". Hugo builds do not validate prose claims across pages and no CI check compares prose between pages, so only a reviewer-side grep for the old phrasing catches the contradiction.
