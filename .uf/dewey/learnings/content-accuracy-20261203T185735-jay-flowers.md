---
tag: content-accuracy
author: jay-flowers
category: gotcha
created_at: 2026-12-03T18:57:35Z
identity: content-accuracy-20261203T185735-jay-flowers
tier: draft
as_of: "website@582a3c03ca2317d098a677be31ef69669dd6006e"
---

Hugo builds do not validate plain Markdown internal links (only ref/relref shortcodes), so a green CI build does not prove a new [text](/path/) link resolves. In the website repo, a rebuilt changelog added a link to /docs/reference/configuration/ while the page actually lives at /docs/reference/config/ (title 'Configuration', file config.md). When adding internal links by hand, derive the URL from the file path (or the page's slug frontmatter), not from the page title, and grep the content tree for the target URL before merging.
