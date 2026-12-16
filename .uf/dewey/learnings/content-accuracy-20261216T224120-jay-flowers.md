---
tag: content-accuracy
author: jay-flowers
category: pattern
created_at: 2026-12-16T22:41:20Z
identity: content-accuracy-20261216T224120-jay-flowers
tier: draft
as_of: "website@6fcbb003992cf80064fec61f1f09aaef89889bc1"
---

When a documentation PR aligns selected pages to a new behavior model, sweep the whole content tree for the retired model's signatures before calling the alignment final: grep for the old claim's nouns (persona names), its counts ("nine", "11"), and its giveaway phrases ("all of them", "all personas", "participate in the review council", "no configuration"). In the Unbound Force website's manifest-gating alignment (PR #723), the four pages named by the prior review round were fixed, but the vision page, contributing page, team index, code-review tutorial, and the action's announcement blog still described all nine personas as PR reviewers — leaving the site contradicting itself on its flagship "who reviews your PR" claim. A prior review's finding list is a lower bound on the sweep, not the sweep itself.
