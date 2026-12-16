---
tag: documentation
author: jay-flowers
category: gotcha
created_at: 2026-12-16T19:43:41Z
identity: documentation-20261216T194341-jay-flowers
tier: draft
as_of: "website@309531a0302a03fc5a670c1e25f9599f96be81f7"
---

In the unbound-force website, a docs PR that documents a new operating model for a cross-cutting mechanism must grep the site for the old model's claims in the same PR: scripts/check-reference.py validates CLI commands, flags, slash-command names, the changelog entry, and version banners — not semantic behavior claims — so CI stays green while other pages keep asserting the retired model. In PR #723, adding the v0.25.0 reviewer-manifest model to config.md left five pages claiming open persona discovery ("launches all of them in parallel", "no configuration change is needed"); searches for "discover", "all of them", and "no configuration" surface them. Companion gotcha: resolve internal links against hugo.toml's permalink pattern and frontmatter slugs, never page titles — "/docs/reference/configuration/" is a 404; the page lives at "/docs/reference/config/".
