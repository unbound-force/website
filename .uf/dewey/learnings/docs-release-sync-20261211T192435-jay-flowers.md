---
tag: docs-release-sync
author: jay-flowers
category: pattern
created_at: 2026-12-11T19:24:35Z
identity: docs-release-sync-20261211T192435-jay-flowers
tier: draft
as_of: "website@7d60865a5a883910fe7592ed3768148f514b9938"
---

In unbound-force/website, a new uf release makes the reference check fail on main (missing changelog entry, stale "This page reflects uf vX" banner, stale CONFIG_RETIRED entry) with no website change at all. The release-sync PR therefore bundles four moves: (1) a changelog entry for the release, (2) the version banner bump on affected reference pages, (3) deleting the CONFIG_RETIRED entry once the release stops writing that config section — which tightens the check rather than weakening it, and (4) an upgrade note in tutorials for anything the release retired. Verified on website PR #641 (uf v0.25.0 sync): CONFIG_RETIRED emptied to {}, Reference check PASS in CI.
