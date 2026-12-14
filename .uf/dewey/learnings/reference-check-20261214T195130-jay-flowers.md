---
tag: reference-check
author: jay-flowers
category: gotcha
created_at: 2026-12-14T19:51:30Z
identity: reference-check-20261214T195130-jay-flowers
tier: draft
as_of: "website@5f73dca291b8bcac3bc6f31cf13ef9e1c0f2ae6a"
---

Reproducing uf's stale-command-reference warning output verbatim in website docs puts a bare pre-migration slash command (e.g. /review-council) into content/, which scripts/check-reference.py flags as an unshipped slash command — a PR-caused reference-check failure (exit 1) even though the example is illustrative, not prescriptive. Fix the checker, not the example: skip fenced ```text blocks (or lines matching the stale-warning "path: /old → /new" shape) when scanning for slash commands, since any faithful reproduction of rename-warning output necessarily contains an unshipped old name.
