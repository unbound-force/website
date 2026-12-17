---
tag: hugo-permalinks
author: jay-flowers
category: gotcha
created_at: 2026-12-17T15:40:30Z
identity: hugo-permalinks-20261217T154030-jay-flowers
tier: draft
as_of: "website@7fc6bf776f4b8d0b31333699856b3d2e9c40247e"
---

In the unbound-force/website Hugo site, internal doc URLs are title-derived, not filename-derived: the permalink rule `docs = "/docs/:sections[1:]/:slug/"` in config/_default/hugo.toml expands `:slug` to the page's frontmatter slug or its urlized TITLE, so content/docs/reference/config.md (title "Configuration") serves at /docs/reference/configuration/ and content/docs/reference/cli.md (title "uf CLI Reference") at /docs/reference/uf-cli-reference/. Verify link targets against the permalink config — and against how sibling pages link the same page — before flagging them as broken; a URL that looks wrong against the file tree can be the canonical one.
