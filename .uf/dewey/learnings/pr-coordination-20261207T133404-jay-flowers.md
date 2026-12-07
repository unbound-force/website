---
tag: pr-coordination
author: jay-flowers
category: pattern
created_at: 2026-12-07T13:34:04Z
identity: pr-coordination-20261207T133404-jay-flowers
tier: draft
as_of: "website@f10f99d75b4fd60cd9ac413ed8086e1e630fd609"
---

Delegating one enumerated occurrence of a fix to a parallel PR leaves the delegating PR's head failing its own acceptance criteria, and the dependency is invisible to reviewers who only see the diff. PR #541 (fix 18 broken internal links from issue #397) left sandbox.md:291 to PR #540; at #541's head the post-build sweep still reports one unresolved target. When the omitted fix is a one-line change in a file the PR already edits, include it; when delegation is deliberate, name the parallel PR and its status in the PR body and gate merge order on it.
