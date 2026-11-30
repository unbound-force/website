---
tag: divisor-review
author: jay-flowers
category: pattern
created_at: 2026-11-30T00:10:53Z
identity: divisor-review-20261130T001053-jay-flowers
tier: draft
as_of: "website@d7d0126668f994133180f60268608eb60ee6d7ac"
---

When a Divisor persona reviews a PR at a frozen head but runtime permissions deny `git show` (e.g., curator bash restricted to gh commands), a reliable three-way verification chain exists: (1) the dispatch diff when it constitutes the entire changed file, (2) GitHub issues filed during the PR's own review that quote repo facts (gh issue view is read-only and permitted), and (3) working-tree reads cross-checked against AGENTS.md and Dewey-indexed specs, noting the divergence caveat. In PR #461 (website README) this chain fully verified package.json engines, go.mod version, the ci.yml Hugo pin, and all content-tree claims without a single git command.
