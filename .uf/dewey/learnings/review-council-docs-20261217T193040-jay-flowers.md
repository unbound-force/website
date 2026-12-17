---
tag: review-council-docs
author: jay-flowers
category: pattern
created_at: 2026-12-17T19:30:40Z
identity: review-council-docs-20261217T193040-jay-flowers
tier: draft
as_of: "website@51d2f60c3dd19c02bb89edff90c6a0aa34f2b048"
---

When a docs change restates the review council's reviewer-selection rule, the always-run exceptions must travel with the scope-gate statement: the adversary and the guard are included unconditionally (relevance() returns always-required, ignoring their scopes), the curator's inclusion comes from a built-in rule that ignores its scopes, and --full drops scope matching for everyone. Any page that says reviewers run "when their scopes match the change" without those exceptions contradicts its sibling pages and mispredicts which reviewers run — in PR #789's website rewrite, the council-review-action tutorial note and the action reference's workflow step 3 both gained scope-gate phrasing while common-workflows.md and the action reference's intro gained the exception, leaving two pages wrong. Verified against .opencode/plugins/review-dispatch/index.ts relevance() (lines ~1598-1627) and .uf/reviewer-capabilities.yaml.
