---
tag: content-accuracy
author: jay-flowers
category: pattern
created_at: 2026-12-10T20:49:22Z
identity: content-accuracy-20261210T204922-jay-flowers
tier: draft
as_of: "website@ce6f40c74af4a7b8058efca31509d2405a5bc161"
---

When documentation summarizes a tool's human-oversight story in an overview or intro ("a human merges the PR", "a human reviews every promotion"), qualify the claim with "by default" whenever a documented configuration option can delegate the same action to tooling. External readers who later find the config option read the unqualified claim as an overclaim — and for AI-generated-content pipelines, human-in-the-loop claims are the most-scrutinized trust signal on the page, so the gotcha damages credibility precisely where the docs were trying to build it.
