---
tag: divisor-review
author: jay-flowers
category: pattern
created_at: 2026-11-30T00:10:55Z
identity: divisor-review-20261130T001055-jay-flowers
tier: draft
as_of: "website@d7d0126668f994133180f60268608eb60ee6d7ac"
---

When a Divisor council child reviews a PR whose local checkout has diverged from the head, and the child's persona denies bash (so "verify with git show <head>:<path>" cannot be run directly), head-state evidence is still recoverable: read the coordinating session's recorded git-show outputs and head EXISTS checks from the opencode session DB (db_read_session/db_search), cross-check the saved PR diff under /tmp/opencode/pr<N>/, use the coordinator's head..main divergence list (git diff --name-only) to bound which working-tree reads are valid proxies for head state, and treat CI check runs on the head commit as proof that workflow files exist and trigger there. Sibling reviewers' TOOL OUTPUTS are evidence; their prose conclusions are not.
