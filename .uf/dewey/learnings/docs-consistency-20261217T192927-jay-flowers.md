---
tag: docs-consistency
author: jay-flowers
category: pattern
created_at: 2026-12-17T19:29:27Z
identity: docs-consistency-20261217T192927-jay-flowers
tier: draft
as_of: "website@51d2f60c3dd19c02bb89edff90c6a0aa34f2b048"
---

Count-and-name sweep PRs on the Unbound Force website must be scoped by grepping the whole content tree for the old phrasings (spelled-out and numeral variants, "N+" forms, old env-var names) rather than only the files named in the tracking issues. Stale claims reliably survive in dated blog posts and in tutorial sample-output blocks (e.g., "Discovered 9 review personas" in an expected-output fence) that issues rarely enumerate — a sweep that skips them leaves the site numerically self-contradictory and the linked issue's site-wide acceptance criteria unmet.
