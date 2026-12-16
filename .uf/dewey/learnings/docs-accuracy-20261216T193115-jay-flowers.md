---
tag: docs-accuracy
author: jay-flowers
category: gotcha
created_at: 2026-12-16T19:31:15Z
identity: docs-accuracy-20261216T193115-jay-flowers
tier: draft
as_of: "website@53cdd447af083de2810a87d0761518a844d0b1a9"
---

On the uf website, local ground truth for "what the latest uf release does" is content/docs/changelog/_index.md (the newest entry) plus each page's "This page reflects `uf` vX" banner. The reference-check CI validates config surface — CLI commands, flags, config sections, the changelog entry, banners — but not behavioral semantics, so a present-tense behavioral claim like "the review commands follow `enabled`" can pass CI while describing behavior no release has. When documenting uf behavior that lands after the latest release, anchor the claim to the version where it lands ("Since uf vX.Y.Z, ..."), matching the site's existing version-scoping style; when quoting verbatim scaffolded config blocks, diff them against a repo's actual seeded .uf/*.yaml (seeded once by uf init and never reset by plain re-runs), which is inspectable local evidence.
