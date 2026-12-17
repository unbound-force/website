---
tag: docs-consistency
author: jay-flowers
category: pattern
created_at: 2026-12-17T17:18:12Z
identity: docs-consistency-20261217T171812-jay-flowers
tier: draft
as_of: "website@76171c226c97d724003f86c2e5d632d24c807d01"
---

A terminology-sweep fix that comes from an issue listing verified locations must re-grep the whole content tree for the superseded term after applying it — the issue's location list is a floor, not a ceiling. On the unbound-force website (Dec 2026), the pauses-to-exits sweep (issue #731) named quick-start, the blog, and common-workflows as verified locations, but developer.md:123 — an untouched page linked from quick-start's Next Steps — still described /uf.unleash as "pausing only when human judgment is needed," contradicting the corrected pages. Hugo builds do not cross-validate prose between pages, so only a post-sweep grep for the old term catches the residue.
