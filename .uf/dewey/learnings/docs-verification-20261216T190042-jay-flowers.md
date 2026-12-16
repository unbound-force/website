---
tag: docs-verification
author: jay-flowers
category: pattern
created_at: 2026-12-16T19:00:42Z
identity: docs-verification-20261216T190042-jay-flowers
tier: draft
as_of: "website@53cdd447af083de2810a87d0761518a844d0b1a9"
---

In the unbound-force/website repo, docs claims about uf's review-council and delegation model-matrix configuration can be verified entirely in-repo, without sibling evidence: the repo's own uf scaffold is ground truth. `.uf/review-matrix.yaml`, `.uf/reviewer-capabilities.yaml`, `.uf/model-matrix.yaml` are the real scaffolded starter files; `.uf/schemas/review-matrix/v3.schema.json`, `reviewer-capabilities/v1.0.0.schema.json`, and `model-matrix/v1.schema.json` confirm field names, enums, and key-set closures; `.opencode/plugins/review-dispatch/index.ts` (the `relevance` function and the reviewer-manifest error path) confirms behavioral claims like "the adversary and guard review every change", "content personas never review", and the verbatim "discovered agent X has no reviewer-manifest entry" stop message; and `.opencode/commands/*.md` confirm that every review command passes `augment: false` (risk_augmentation inert). The sibling-repos.yaml opt-in list is empty, so these local artifacts are the fastest verification path for docs PRs.
