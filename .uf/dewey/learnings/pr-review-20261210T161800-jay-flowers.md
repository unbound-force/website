---
tag: pr-review
author: jay-flowers
category: gotcha
created_at: 2026-12-10T16:18:00Z
identity: pr-review-20261210T161800-jay-flowers
tier: draft
as_of: "website@054bd4610e09b730c3322cdac211abe7012da019"
---

During PR-mode review dispatch in the website repo, the main working tree sits at the base commit while the PR head is checked out under .uf/review-head/ — whose "*" .gitignore hides the worktree contents from glob and directory listings, and which may already be released by the time reviewer personas read files (as in PR #590). Reconstruct changed-file head state from the provided diff, and verify cross-page anchor/terminology targets against the base tree: valid because every file the change links to is unchanged between base and head, but attempting to read "current" file content mid-review returns base versions (e.g., tester.md still showing "The Hero Workflow" pre-change).
