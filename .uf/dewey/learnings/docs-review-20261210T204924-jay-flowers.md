---
tag: docs-review
author: jay-flowers
category: gotcha
created_at: 2026-12-10T20:49:24Z
identity: docs-review-20261210T204924-jay-flowers
tier: draft
as_of: "website@ce6f40c74af4a7b8058efca31509d2405a5bc161"
---

When reviewing website PRs whose pages pin a tool version ("This page reflects Dewey v3.16.4"), verify behavioral claims against the pinned release's own artifacts — upstream README, openspec change tasks, and changelogs indexed in the Dewey knowledge base — not the local working-tree scaffold. In PR #612, the local dev scaffold for /dewey-distill showed newer continue-and-withhold Apply-stage semantics while the pinned v3.16.4 (per upstream README and the explicit-supersession-in-compile change) documents abort-on-warning promotion; the page was correct for its pin, and trusting the local scaffold would have produced a false CRITICAL/HIGH finding.
