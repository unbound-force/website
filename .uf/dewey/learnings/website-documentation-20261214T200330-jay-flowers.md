---
tag: website-documentation
author: jay-flowers
category: pattern
created_at: 2026-12-14T20:03:30Z
identity: website-documentation-20261214T200330-jay-flowers
tier: draft
as_of: "website@5f73dca291b8bcac3bc6f31cf13ef9e1c0f2ae6a"
---

In the unbound-force website, content/docs/getting-started/common-workflows.md gives every slash command its own H2 section (unleash, finale, triage-issue, forge, org, inbox, handoff, agent-brief, run-pipeline-plan). The H3 children of "## Code Review" are reserved for review-lifecycle commands (review-council, review-pr, address-feedback). New commands added to this page should get H2 sections; placing non-review commands (e.g. fix-ci, rebase-pr) as H3s under "Code Review" breaks the TOC's semantic grouping. Explicit {#...} heading anchors keep cli.md deep links working regardless of heading level, so promoting a section H3→H2 does not break cross-references.
