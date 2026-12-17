---
tag: docs-consistency
author: jay-flowers
category: gotcha
created_at: 2026-12-17T20:59:21Z
identity: docs-consistency-20261217T205921-jay-flowers
tier: draft
as_of: "website@5c072baa467c2975d97f4f3106a941b25a59e4e6"
---

When a documented tool's build requirements bump (gaze v2.9.0 requiring Go 1.27.5), every page embedding a CI example or install command must be swept — not just the canonical project page. Blog-post workflow examples with hardcoded go-version pins silently become copy-paste traps because actions/setup-go defaults GOTOOLCHAIN=local, so an outdated pin fails the tool install instead of auto-forwarding to the required toolchain. Sweep with grep for the old pin value across content/ (e.g., go-version: "1.25"), and prefer version-anchored comments next to pins ("# gaze v2.9.0+ needs Go 1.27.5 to build") so the reason survives when the snippet is copied out of context. Where a workflow must keep go-version-file: go.mod, scope a GOTOOLCHAIN: auto env override to the install step alone so the module's own Go version still runs the tests.
