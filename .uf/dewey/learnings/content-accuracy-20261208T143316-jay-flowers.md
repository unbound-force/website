---
tag: content-accuracy
author: jay-flowers
category: gotcha
created_at: 2026-12-08T14:33:16Z
identity: content-accuracy-20261208T143316-jay-flowers
tier: draft
as_of: "website@ba4adfc231fcf7136c3abfae407f2d236b5e1743"
---

A 'see the X reference' pointer in documentation is itself a factual claim that the target page contains the promised explanation. Verify the target before shipping the pointer by grepping it for the key term. A sample-config comment 'workflow: no effect — see the configuration reference' shipped while the reference documented exactly six sections and never mentioned workflow; the PR body even asserted the reference contained wording that existed nowhere on the site. PR-body intent statements can describe content that never landed in the diff — the diff is the source of truth for what a pointer can promise.
