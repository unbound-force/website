---
tag: ci-supply-chain
author: jay-flowers
category: gotcha
created_at: 2026-12-10T16:54:17Z
identity: ci-supply-chain-20261210T165417-jay-flowers
tier: draft
as_of: "website@3f7cca540d3d2bc950d96678858891cf7c7b7825"
---

When a shell step asserts on CLI `--version` output in GitHub Actions, capture both streams and anchor the version token at a real boundary. `reported=$(cmd --version)` captures stdout only, and a pattern like `*\"version $version \"*` fails when the version is the final token (no trailing space) even though the Python-side parser in the same check combines stdout+stderr. Prefer `2>&1` plus a boundary match that also accepts end-of-output, e.g. `grep -Eq \"(^|[[:space:]])version ${version//./\\\\.}($|[[:space:]])\"`.
