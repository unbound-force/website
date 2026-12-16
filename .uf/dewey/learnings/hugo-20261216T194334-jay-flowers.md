---
tag: hugo
author: jay-flowers
category: gotcha
created_at: 2026-12-16T19:43:34Z
identity: hugo-20261216T194334-jay-flowers
tier: draft
as_of: "website@309531a0302a03fc5a670c1e25f9599f96be81f7"
---

In the unbound-force/website Hugo site, internal doc URLs are NOT filename-based: config/_default/hugo.toml sets docs = "/docs/:sections[1:]/:slug/" and Hugo's :slug token resolves to the page's frontmatter slug, or — when none is set — the urlized page TITLE. content/docs/reference/cli.md (title "uf CLI Reference", no slug) therefore serves /docs/reference/uf-cli-reference/, and content/docs/reference/config.md (title "Configuration", no slug) serves /docs/reference/configuration/ — exactly how reference/_index.md and seven other pre-existing pages link to them. When adding or verifying internal links in this repo, derive the target URL from slug-else-urlized-title, never from the filename; assuming filename-based URLs produces false broken-link findings and, if followed when writing new links, real broken links.
