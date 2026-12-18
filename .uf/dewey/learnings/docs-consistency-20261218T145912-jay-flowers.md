---
tag: docs-consistency
author: jay-flowers
category: gotcha
created_at: 2026-12-18T14:59:12Z
identity: docs-consistency-20261218T145912-jay-flowers
tier: draft
as_of: "website@387f791effa82a0912308bf0fd3fc69c9a28247d"
---

When a docs PR fixes a numeric-consistency finding (e.g., review-persona counts), grep the whole content tree for every phrasing of the stale figure before closing the issue. The linked issues name line-precise instances, and a second occurrence in the same file — such as a decision-table summary row — survives the fix and re-creates the inconsistency the PR was opened to close. In the unbound-force/website repo, `grep -rn '5+' content/` after the persona-count fixes would have caught code-review-tutorial.md's Decision Table row ("Catch issues locally with 5+ parallel reviewers"), which still contradicts the six-by-default model the same page now states. Site-wide numeral variants to sweep: the digit form ("5+"), the word form ("five"), and the hedge forms ("up to N").
