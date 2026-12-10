---
tag: website-consistency
author: jay-flowers
category: pattern
created_at: 2026-12-10T16:17:58Z
identity: website-consistency-20261210T161758-jay-flowers
tier: draft
as_of: "website@054bd4610e09b730c3322cdac211abe7012da019"
---

The website repo has established link-target conventions for the two workflow-tier names: every existing page links [Speckit] to https://github.com/github/spec-kit (docs/getting-started/_index.md, quick-start.md, contributing/_index.md) and [OpenSpec] to /docs/getting-started/common-workflows/#bug-fix-tactical (constitution.md, architecture.md, blog/the-8-phase-pipeline.md). New prose mentioning either tier should reuse these exact targets rather than inventing new ones — PR #590's team-page fix followed this convention and passed review cleanly.
