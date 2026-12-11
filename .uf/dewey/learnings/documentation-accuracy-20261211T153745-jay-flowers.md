---
tag: documentation-accuracy
author: jay-flowers
category: gotcha
created_at: 2026-12-11T15:37:45Z
identity: documentation-accuracy-20261211T153745-jay-flowers
tier: draft
as_of: "website@77bfc108ad173b3217cba03189ab0cebd4a89d28"
---

When condensing a tool's optional-protocol-capability documentation for the website, preserve the fallback path alongside the native one. Gaze's docscan api_coverage computes natively when an analyzer implements the optional doc_coverage method AND heuristically (backtick scanning against analyze output) when it does not (gaze#252: coverage.go ships native + heuristic paths) — a website sentence stating the capability "needs" the optional method inverts the shipped behavior and contradicts sibling sentences in the same page that gate the same field only on analyzer presence. Generalizes the existing "preserve scoping qualifiers" lesson: both scoping qualifiers AND degradation paths must survive website condensation.
