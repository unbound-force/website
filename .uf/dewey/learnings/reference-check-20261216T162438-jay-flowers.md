---
tag: reference-check
author: jay-flowers
category: gotcha
created_at: 2026-12-16T16:24:38Z
identity: reference-check-20261216T162438-jay-flowers
tier: draft
as_of: "website@f9041ce506ef55957da077a917f8a6c642772b48"
---

In unbound-force/website, scripts/check-reference.py validates "This page reflects `uf` vX" and "This page reflects Dewey vX" banners against the latest releases, but it does not check "This page reflects Gaze vX" banners. A Gaze version bump in the docs therefore has no automated drift check: reviewers must verify Gaze banner versions and version-specific claims (toolchain floors, JSON field names, workflow input defaults) against the upstream gaze release manually.
