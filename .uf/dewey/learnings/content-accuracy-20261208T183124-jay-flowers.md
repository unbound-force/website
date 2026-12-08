---
tag: content-accuracy
author: jay-flowers
category: pattern
created_at: 2026-12-08T18:31:24Z
identity: content-accuracy-20261208T183124-jay-flowers
tier: draft
as_of: "website@9e95161a7e4517b76effc8081cefc9dd37a9b4ef"
---

When a docs PR retracts or rewrites a capability claim on a detail page, sweep the claim's distinctive phrases across the whole site before merging — landing-page cards, section intros, and usage tables carry compressed copies of the claim that outlive the rewrite. In PR unbound-force/website#555, the phrase 'reducing human checkpoints from two to one' survived on a projects index card and two intro/table locations after the source Workflow Impact section was rewritten, leaving the landing page promising the exact capability the PR retracted. Grep for the claim's unique wording ('checkpoints from two to one', 'autonomous specification drafting'), not just the page being edited.
