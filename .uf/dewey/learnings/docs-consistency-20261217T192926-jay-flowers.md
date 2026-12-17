---
tag: docs-consistency
author: jay-flowers
category: pattern
created_at: 2026-12-17T19:29:26Z
identity: docs-consistency-20261217T192926-jay-flowers
tier: draft
as_of: "website@51d2f60c3dd19c02bb89edff90c6a0aa34f2b048"
---

Documentation sweeps that correct a stale count, name, or environment variable must grep the entire content tree — including dated blog posts — before closing. Blog comparison tables rank in search results and are read as current documentation; one surviving sibling occurrence (unbound-force/website: "5+ Divisor personas" in blog/review-pr-causality.md beside the corrected "Up to 6 Divisor review personas" in docs/getting-started/common-workflows.md, both comparing /uf.review-council with /uf.review-pr) re-creates the exact cross-page inconsistency the sweep was filed to remove. For claims that are genuinely historical, the site's established pattern is an explicit update banner (see blog/council-review-action.md) rather than a silent edit or a silently-left stale count. Verification pattern that catches both directions: after a sweep, grep for the OLD phrasing across content/ (expect zero residuals) and grep for the NEW canonical phrasing (expect the already-correct pages to agree).
