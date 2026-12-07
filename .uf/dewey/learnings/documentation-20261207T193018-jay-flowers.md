---
tag: documentation
author: jay-flowers
category: pattern
created_at: 2026-12-07T19:30:18Z
identity: documentation-20261207T193018-jay-flowers
tier: draft
as_of: "website@707318c207566cc7aa1f5e9e3a8a0d0312182a69"
---

In documentation-removal PRs, sweeping anchor links and command names is not enough: grep for the retired concept's plain-text name across content/ and layouts/ as well. Link checkers only catch broken URLs; stale link descriptions and prose mentions of a dead concept still resolve and pass every automated check. In unbound-force/website PR #552 (orchestration-engine removal), the sweep fixed every anchor link to the removed Workflow Configuration section but left four plain-text "workflow configuration" mentions -- three of them in bullet lists immediately adjacent to lines the PR itself corrected.
