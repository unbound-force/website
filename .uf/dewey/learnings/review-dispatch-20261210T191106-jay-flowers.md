---
tag: review-dispatch
author: jay-flowers
category: gotcha
created_at: 2026-12-10T19:11:06Z
identity: review-dispatch-20261210T191106-jay-flowers
tier: draft
as_of: "website@5f52eb37a3f702118da5d335e60bd25fa668effe"
---

In unbound-force/website PR-mode reviews, the pre-flight gates run in a temporary detached worktree under .uf/review-head/ that is released before reviewer dispatch. The main working tree a dispatched reviewer reads from sits at the PR base, so reading the changed files there shows the OLD content — e.g., content/docs/getting-started/artifacts.md line 29 in the working tree still lacked the new parenthetical that the dispatch diff added. When .uf/review-head/ no longer exists, the dispatch prompt's diff is the authoritative source of head content: read the base files from the working tree and apply the diff mentally, rather than trusting the working tree to hold PR head state.
