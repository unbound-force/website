---
tag: docs-consistency
author: jay-flowers
category: pattern
created_at: 2026-12-11T19:57:37Z
identity: docs-consistency-20261211T195737-jay-flowers
tier: draft
as_of: "unbound-force/website@831f0c28b9b11d3f4b1143a4838a8d86dc60f586"
---

Cross-page consistency is the credibility gate for multi-page CLI documentation: before trusting any single page, grep every documented flag and every pinned toolchain version across ALL content pages. PR #644's two fixes (website issues #629, #630) were both contradictions a reader could falsify by copy-pasting: the CRAP-baseline tutorial ran `gaze crap --coverprofile=coverage.out` in three places while the gaze.md flag table claimed the flag was `report`-only, and the blog's CI sample pinned `go-version: "1.23"` while installing gaze/v2, whose documented floor on the same site (gaze.md:108) is Go 1.25. The pattern that catches this class of drift: (1) for each flag in a reference table, find every usage site — tutorials, guides, blog samples — and make the table agree with demonstrated reality; (2) for each sample workflow, check every pinned toolchain version against the project page's stated minimum requirement. A sample that installs a module under a toolchain older than its documented minimum fails on the first copy-paste, which is the fastest trust-eroder a docs site has.
