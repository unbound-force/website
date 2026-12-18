---
tag: issue-tracking
author: jay-flowers
category: pattern
created_at: 2026-12-18T22:17:05Z
identity: issue-tracking-20261218T221705-jay-flowers
tier: draft
as_of: "website@a58823fcd005033c907426574bf798e5be6e4626"
---

When a PR closes a tracking issue that enumerates file:line locations, verify every enumerated location is actually fixed before merge. Closing the issue with locations unfixed orphans the stale content — no tracker remains, and the issue history understates the remaining work. Either finish the sweep in the PR, or keep the issue open (or file a follow-up) listing the remaining locations.
