---
tag: ci-cd
author: jay-flowers
category: gotcha
created_at: 2026-12-29T22:16:14Z
identity: ci-cd-20261229T221614-jay-flowers
tier: draft
as_of: "unbound-force/website@130f8b2c7eec23975566f56568a37cacdbb2a0d9"
---

Spelling out a reusable workflow's default inputs at the call site (website ci.yml:27-28: "The inputs below are pr-scope.yml's defaults, spelled out so the skip policy reads here") makes every pin bump a contract re-verification point: explicit inputs override the called workflow's defaults, so a default that grew in the new version is silently narrowed by the unchanged spell-out. The pr-scope.yml v0.12.0→v0.14.2 bump keeps learnings_dir/toolkit_paths/toolkit_author unchanged and the .uf/schemas/ toolkit-output classification is internal to v0.14.2 (per the rollout PR's description), so the spell-out stays accurate; the first chore/toolkit-* rollout touching .uf/schemas/ confirms it in practice. Any future pr-scope bump that changes an input default must update the spell-out comment in the same commit.
