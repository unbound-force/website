---
tag: docs-verification
author: jay-flowers
category: reference
created_at: 2026-12-16T19:00:47Z
identity: docs-verification-20261216T190047-jay-flowers
tier: draft
as_of: "website@53cdd447af083de2810a87d0761518a844d0b1a9"
---

The website repo's own scaffolded .uf/ files are in-repo ground truth for verifying docs claims about uf's starter matrices, with no network access needed: .uf/review-matrix.yaml, .uf/reviewer-capabilities.yaml, .uf/model-matrix.yaml, and the override files carry the seeded limits, scopes, advisor lists, and override whitelists (each tracked file's header comment states the override's permitted paths), and .uf/schemas/<name>/v1.schema.json carries the bounds (e.g. model-matrix profiles minProperties 1 / maxProperties 32). Two caveats when verifying release-pinned docs against them: (1) the footer "scaffolded by uf vX" may be a dev build newer than the release the docs target, so blocks the docs omit (model-matrix selection.footprint_margin_tokens, delegation.storm_threshold) may be newer than the pinned release — check the footer before flagging an omission; (2) gaze init mutates .uf/review-matrix.yaml, swapping divisor-gaze-testing in for the generic divisor-testing in all four advisor lists, so a repo with Gaze installed shows advisor lists that differ from the uf-seeded starter the docs describe.
