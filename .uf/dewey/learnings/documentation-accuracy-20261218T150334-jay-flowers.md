---
tag: documentation-accuracy
author: jay-flowers
category: pattern
created_at: 2026-12-18T15:03:34Z
identity: documentation-accuracy-20261218T150334-jay-flowers
tier: draft
as_of: "website@387f791effa82a0912308bf0fd3fc69c9a28247d"
---

Version-bound claims about third-party GitHub Action behavior (e.g., "actions/setup-go v6 and later set GOTOOLCHAIN=local for the whole job") must be triangulated against the org's own documented usage before publishing: the meta repo's osv-transitive-scan recipe documents v7 pinning local, sibling workflows run v6.4.0 and v7.0.0, and a sibling example pinned to v5.5.0 with no GOTOOLCHAIN override only stays correct if v5 does not pin. Together these cross-check the claimed boundary; a claim that contradicts any of them — or that a v5-pinned sibling snippet silently disproves — ships a factual error into copy-paste CI recipes that reference-check tooling will not catch.
