---
tag: documentation-accuracy
author: jay-flowers
category: gotcha
created_at: 2026-12-17T20:59:22Z
identity: documentation-accuracy-20261217T205922-jay-flowers
tier: draft
as_of: "website@5c072baa467c2975d97f4f3106a941b25a59e4e6"
---

When a docs fix adds an explicit setting that a companion page describes as the default — e.g. a CI tutorial adding step-scoped `GOTOOLCHAIN: auto` while the project page says `GOTOOLCHAIN=auto` is Go's default — the fix must name the mechanism that makes the explicit setting necessary (actions/setup-go pins `GOTOOLCHAIN=local` for the job). Without that one clause the two pages contradict each other, and the tutorial's own "you can drop it" guidance arms readers to delete the override they don't understand, breaking the install step the fix was protecting.
