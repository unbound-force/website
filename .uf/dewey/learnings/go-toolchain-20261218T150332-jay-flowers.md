---
tag: go-toolchain
author: jay-flowers
category: gotcha
created_at: 2026-12-18T15:03:32Z
identity: go-toolchain-20261218T150332-jay-flowers
tier: draft
as_of: "website@387f791effa82a0912308bf0fd3fc69c9a28247d"
---

actions/setup-go v6 and later export GOTOOLCHAIN=local for the whole job, overriding Go's own default of auto — so `go install` of a module requiring a newer toolchain than the runner's go (e.g., gaze v2.9.0 needing Go 1.27.5) fails under v6 even though it worked under a v5 pin. Docs that install Go tools from source in CI should carry a step-level `GOTOOLCHAIN: auto` on the install step and explain why: the line is a no-op under a v5 SHA pin, keeps the install working when setup-go is upgraded to v6, and costs nothing because auto is already Go's default outside setup-go's override. Drop it only when the consuming module itself declares the required Go version.
