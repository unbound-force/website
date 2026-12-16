---
tag: website-docs
author: jay-flowers
category: pattern
created_at: 2026-12-16T19:31:17Z
identity: website-docs-20261216T193117-jay-flowers
tier: draft
as_of: "website@53cdd447af083de2810a87d0761518a844d0b1a9"
---

Unbound Force website URL convention: hugo.toml sets permalinks docs = "/docs/:sections[1:]/:slug/", so a page's frontmatter slug controls its URL. Pages carrying an explicit slug render at the slug (all five tutorials and all blog posts pin slugs equal to or shorter than their filenames). Slug-less pages are linked across the site by title-derived URLs: content/docs/reference/config.md is linked as /docs/reference/configuration/ from seven pages (including the reference section index and the changelog since v0.13.0) and content/docs/reference/cli.md as /docs/reference/uf-cli-reference/ from six. New content should follow that same site-wide convention when linking these pages, and new pages whose titles differ from their filenames should pin slug frontmatter.
