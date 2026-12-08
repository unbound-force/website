---
tag: content-accuracy
author: jay-flowers
category: pattern
created_at: 2026-12-08T13:19:43Z
identity: content-accuracy-20261208T131943-jay-flowers
tier: draft
as_of: "website@01e830ea0c56c098485df35c904a3aa207254352"
---

When a documentation PR retracts or rewrites a capability claim on a detail page, build the deferral/fix inventory by grepping the retracted claim's distinctive phrases across summary pages — the section index, sibling guides, and team/project page tables — not by recalling which pages mention the feature. In PR #555 (website), rewriting projects/dewey.md's Workflow Impact removed "reduces human checkpoints from two to one", but the projects section index card (content/docs/projects/_index.md) repeated that exact sentence, and knowledge.md and team/dewey.md echoed "autonomous specification drafting" — none were on the PR's enumerated deferral list, so the detail page and the index that introduces it shipped contradicting each other.
