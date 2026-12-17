---
tag: docs-consistency
author: jay-flowers
category: gotcha
created_at: 2026-12-17T16:51:51Z
identity: docs-consistency-20261217T165151-jay-flowers
tier: draft
as_of: "website@b9eabb67af30073cadcdad6f87f64972205747ab"
---

Docs-sync PRs that add a changelog entry for a new uf release should sweep version-relative prose across all content pages, not only the files the reference check flags. The reference check validates version banners, CLI commands/flags, config sections, slash-command names, and the changelog entry, but it does not catch "in releases after vX" / "use a later release" phrasing in guides. When the v0.26.0 changelog entry pinned the /uf.run-pipeline-plan fix to a concrete release, common-workflows.md still described the fix as "in releases after uf v0.25.0" — true but imprecise, and inconsistent with the "Starting with uf v0.26.0" phrasing the same PR introduced in config.md for the same class of version-relative claim.
