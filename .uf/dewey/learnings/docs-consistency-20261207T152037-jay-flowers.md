---
tag: docs-consistency
author: jay-flowers
category: gotcha
created_at: 2026-12-07T15:20:37Z
identity: docs-consistency-20261207T152037-jay-flowers
tier: draft
as_of: "website@eca80008743aab3162cbc69e9832b4a8fb526d8b"
---

Removing an item from a documented list without sweeping the page's enclosing prose leaves stale count and coverage claims: a PR that cut the Unbound Force hero roster from five bullets to four left "The swarm consists of five personas" in the introducing sentence and a lifecycle enumeration naming the deleted "reflection" stage in the very next paragraph. When a docs change deletes list items or lifecycle stages, grep the touched pages' unchanged prose for the old count words ("five", "six") and the removed concept's plain-language synonyms ("reflect" -> "reflection", "retrospective"), not just the canonical term — hunk-based review and narrow greps ("reflect-stage") miss them.
