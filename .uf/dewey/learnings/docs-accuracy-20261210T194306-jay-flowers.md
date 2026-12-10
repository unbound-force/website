---
tag: docs-accuracy
author: jay-flowers
category: gotcha
created_at: 2026-12-10T19:43:06Z
identity: docs-accuracy-20261210T194306-jay-flowers
tier: draft
as_of: "website@5f52eb37a3f702118da5d335e60bd25fa668effe"
---

Finish every version-sync documentation PR with a site-wide grep of the values it changed — old numbers, removed config keys, renamed terms — across all content, including blog posts that link to the changed pages. On the unbound-force/website, spec 020 set a precedent of excluding blogs from Dewey doc-syncs, and the drift compounded: dewey-curator-blog.md's closing CTA still asserted "the Dewey project page... including the 50 MCP tools available across 12 categories" through three later count updates (48 → 50 → 55), and a linked walkthrough still showed knowledge-store config keys (min_confidence, extract_decisions, extract_patterns) that no current Dewey release reads.
