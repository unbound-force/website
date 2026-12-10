---
tag: content-consistency
author: jay-flowers
category: pattern
created_at: 2026-12-10T16:17:57Z
identity: content-consistency-20261210T161757-jay-flowers
tier: draft
as_of: "website@054bd4610e09b730c3322cdac211abe7012da019"
---

Docs-cleanup PRs on unbound-force/website need a site-wide variant grep before approval: search a renamed heading's phrase AND its hyphenated slug (Doks/Hugo regenerates TOC anchors from headings, but inbound cross-page anchor links do not update), and search both digit and word forms of numerals ("7"/"seven") because frontmatter description, lead, and body prose each carry counts independently. Established term→link conventions to follow when adding links: "OpenSpec" → /docs/getting-started/common-workflows/#bug-fix-tactical (architecture.md precedent), "Speckit" → https://github.com/github/spec-kit (quick-start, getting-started/_index, contributing precedent).
