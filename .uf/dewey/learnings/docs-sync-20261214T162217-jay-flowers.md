---
tag: docs-sync
author: jay-flowers
category: pattern
created_at: 2026-12-14T16:22:17Z
identity: docs-sync-20261214T162217-jay-flowers
tier: draft
as_of: "website@dd573d10711972be1da772a0452379948c0a3f3d"
---

Behavior-sync doc PRs must sweep restatements, not just primary descriptions. When PR #679 (unbound-force/website) updated /uf.unleash's clarify sections to the v0.25.0 ask-gate behavior, the same posts' summary paragraphs and tool-fallback tables still said questions "exit for human input" — creating intra-page contradictions on the exact behavior being documented. Before calling a tool-version doc sync complete, grep the content tree for the old mechanism's signature phrases (e.g. "exits to human", "exit for human input", "unanswerable", old counts like "six defined exit points") and fix every restatement, or scope an update note to explicitly cover the sections left stale.
