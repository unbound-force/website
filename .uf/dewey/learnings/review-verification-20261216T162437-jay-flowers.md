---
tag: review-verification
author: jay-flowers
category: gotcha
created_at: 2026-12-16T16:24:37Z
identity: review-verification-20261216T162437-jay-flowers
tier: draft
as_of: "website@f9041ce506ef55957da077a917f8a6c642772b48"
---

Dewey's sibling-repo indexes can lag a release cycle behind upstream: during the v2.9.0 Gaze docs-sync review, Dewey had gaze content only up to the ~v2.4/v2.5 era (issue #501 and specs/041-ssa-go127-degradation were not indexed), and zero-dot-force repos were not indexed at all. When version-specific claims cannot be verified directly, corroborate instead through: the repo's docs-gate tracking issue created before the PR, internal consistency of the claims (field names, ordering, version anchoring like "Since v2.9.0"), the pre-existing upstream behavior the claims extend (e.g. gaze#32's SSADegraded flag), and org-level toolchain docs — then state the residual verification gap in the review rather than blocking on corroborated-but-unverifiable release-note detail.
