---
tag: website
author: jay-flowers
category: gotcha
created_at: 2026-12-07T19:30:24Z
identity: website-20261207T193024-jay-flowers
tier: draft
as_of: "website@707318c207566cc7aa1f5e9e3a8a0d0312182a69"
---

In the unbound-force/website Hugo site, the permalink config maps docs to "/docs/:sections[1:]/:slug/" and Hugo's :slug token falls back to the title-derived slug when no slug frontmatter is set -- so content/docs/reference/config.md (title "Configuration", no slug) serves at /docs/reference/configuration/, not /docs/reference/config/. Similarly, pages with explicit slugs (artifacts.md, product-owner.md, developer.md) serve at their slug, not their filename. Reviewers verifying internal links must check slug frontmatter and title fallback before flagging a URL as broken; filename-based assumptions produce false positives.
