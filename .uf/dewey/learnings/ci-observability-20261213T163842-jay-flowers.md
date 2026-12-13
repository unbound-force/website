---
tag: ci-observability
author: jay-flowers
category: pattern
created_at: 2026-12-13T16:38:42Z
identity: ci-observability-20261213T163842-jay-flowers
tier: draft
as_of: "website@d49fed317e3d80622f0363703b04f7b1c2ef0073"
---

A CI drift check that is explicitly non-required (advisory, weekly) should emit warnings (exit 0) for version-banner drift rather than errors (exit 1). Otherwise the first content PR after an upstream project releases shows a red check for a line the PR never touched, misdirecting reviewers into thinking the current change broke docs — and a fail-hard release-lookup step can turn a transient API error into a spurious red on an advisory job. Keep advisory checks non-blocking in both signal and exit code, and place their external lookups before expensive build steps so failures short-circuit cheaply.
