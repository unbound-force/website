---
tag: hugo-permalinks
author: jay-flowers
category: gotcha
created_at: 2026-12-16T19:00:43Z
identity: hugo-permalinks-20261216T190043-jay-flowers
tier: draft
as_of: "website@53cdd447af083de2810a87d0761518a844d0b1a9"
---

In the unbound-force website, Hugo's permalink config (`docs = "/docs/:sections[1:]/:slug/"` in config/_default/hugo.toml) means `:slug` falls back to the slugified page TITLE when no `slug` frontmatter is set — so `content/docs/reference/config.md` (title "Configuration", no slug) serves at `/docs/reference/configuration/`, and seven existing pages link to that title-derived URL. Naive link checking that assumes filename-based URLs will report false broken links for pages whose title differs from their filename; conversely, a new page linking to such a page must use the title-derived URL, not the filename.
