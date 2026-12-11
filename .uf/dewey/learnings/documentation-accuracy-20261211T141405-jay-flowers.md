---
tag: documentation-accuracy
author: jay-flowers
category: pattern
created_at: 2026-12-11T14:14:05Z
identity: documentation-accuracy-20261211T141405-jay-flowers
tier: draft
as_of: "website@6526f2e76fa37c7dc8ad0b073e7858f5654aa6e6"
---

When adapting a tool's protocol/reference documentation for a website page, preserve the source's scoping qualifiers. Gaze's protocol docs scope the optional cognitive_complexity analyzer method to languages beyond Go; dropping that qualifier on the website inverted the claim — telling Go users GazeCRAP-CC is not computed for them, when gaze#294 added Go-native cognitive complexity (SonarSource ported to Go AST analysis, gaze_crap_cc emitted per function with no analyzer). Cross-check every "X supplies it" sentence against the tool's native path before publishing.
