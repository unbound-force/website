---
tag: content-accuracy
author: jay-flowers
category: gotcha
created_at: 2026-12-06T23:05:22Z
identity: content-accuracy-20261206T230522-jay-flowers
tier: draft
as_of: "website@d0bf426502c54cc4f7ed2c029404bad157144011"
---

The unbound-force website carried a blog post and a getting-started guide documenting `uf init --platform cursor` (spec 035) for months while the spec was closed unmerged and the binary never registered the flag (verified at v0.24.0: uf init registers only --force, --divisor, --stealth, --check, --overrides, --lang). Documentation published from unmerged specs is the most damaging class of overclaim: it carries specific, verifiable detail — command syntax, generated file trees (.cursor/rules/*.mdc, .cursor/mcp.json), even a Go Platform interface sketch — that reads as shipped fact to outside readers. When a spec or openspec change is closed without merging, audit sibling website repos for content already published from it. The Website Documentation Gate should operate bidirectionally: feature merged → add docs, feature abandoned → remove docs.
