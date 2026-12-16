---
tag: docs-release-sync
author: jay-flowers
category: gotcha
created_at: 2026-12-16T19:00:54Z
identity: docs-release-sync-20261216T190054-jay-flowers
tier: draft
as_of: "website@53cdd447af083de2810a87d0761518a844d0b1a9"
---

Release-pinned docs sites must phrase forward references with availability in mind. When a website pins its documentation to the latest tool release (version banners validated by a reference check, changelog synced per release), documenting an upstream fix that merged after that release cannot tell readers to "use a later release" — on publish day no such release exists and the advice dead-ends with no interim path. Phrase it as "a release after vX.Y.Z" or "until the next release ships, ..." so the text stays true both before and after the release lands, and remember the reference check validates commands, flags, banners, and the changelog entry but not behavioral prose, so nothing automated will catch the gap. Observed in unbound-force/website PR #726: the /uf.run-pipeline-plan intro documented unbound-force/unbound-force#1534 (unreleased at v0.25.0) and advised "use a later release" while the changelog's newest entry was v0.25.0.
