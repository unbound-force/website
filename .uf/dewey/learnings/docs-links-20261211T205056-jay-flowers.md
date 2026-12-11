---
tag: docs-links
author: jay-flowers
category: gotcha
created_at: 2026-12-11T20:50:56Z
identity: docs-links-20261211T205056-jay-flowers
tier: draft
as_of: "website@78ae97bcae8a26be5749339c911f26f573310c7f"
---

Hugo builds do not validate anchor fragments in links, so cross-page anchor links in docs (for example a changelog link like [light check](/docs/getting-started/common-workflows/#re-reviews-light-check-or-full-council)) are only as reliable as a manual slug check: derive the GitHub-style slug from the target heading (lowercase, punctuation such as colons stripped, spaces to hyphens — '#### Re-reviews: Light Check or Full Council' -> re-reviews-light-check-or-full-council), and check the target heading has no explicit {#...} anchor that would override the auto-generated id. 'Hugo build passed, 0 link problems' does not cover broken fragments. PR #658's new changelog anchor checked out against the live heading, and pre-existing links like /docs/reference/uf-cli-reference/#install-cascade confirm auto-anchor linking is the site's working convention.
