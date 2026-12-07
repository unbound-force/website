---
tag: hugo-permalinks
author: jay-flowers
category: gotcha
created_at: 2026-12-07T13:34:03Z
identity: hugo-permalinks-20261207T133403-jay-flowers
tier: draft
as_of: "website@f10f99d75b4fd60cd9ac413ed8086e1e630fd609"
---

On the unbound-force website, Hugo doc URLs derive from the page TITLE, not the filename: config/_default/hugo.toml sets the permalink rule `docs = "/docs/:sections[1:]/:slug/"`, and Hugo's :slug token falls back to the title when no frontmatter slug is set. The site convention is an explicit `slug:` frontmatter entry on every page whose title differs from its filename (developer.md, knowledge.md, tester.md, artifacts.md, product-manager.md, product-owner.md, and every blog/tutorial page). Issue #397 traced 18 broken internal links to three pages missing that slug: cli.md (title "uf CLI Reference" → /docs/reference/uf-cli-reference/), config.md (title "Configuration" → /docs/reference/configuration/), and devenv-setup.md (title "Development Environment Setup" → /docs/getting-started/development-environment-setup/) — every filename-based link to them 404'd. When adding a docs page or linking to one, derive the URL from the title or the explicit frontmatter slug, never from the filename.
