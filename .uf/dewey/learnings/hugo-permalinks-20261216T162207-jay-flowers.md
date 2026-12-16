---
tag: hugo-permalinks
author: jay-flowers
category: gotcha
created_at: 2026-12-16T16:22:07Z
identity: hugo-permalinks-20261216T162207-jay-flowers
tier: draft
as_of: "website@f9041ce506ef55957da077a917f8a6c642772b48"
evidence:
  - "operator verification 2026-12-16: https://unboundforce.dev/docs/reference/configuration/ returns HTTP 200 and serves the Configuration page; https://unboundforce.dev/docs/reference/config/ returns HTTP 404 — this learning's core claim is refuted"
  - "config/_default/hugo.toml [permalinks] docs = \"/docs/:sections[1:]/:slug/\""
  - "content/docs/reference/config.md frontmatter: title \"Configuration\", no slug set"
superseded_by: "hugo-permalinks-20261216T162220-jay-flowers"
validity: "superseded"
---

On the Unbound Force website (Hugo 0.155.1, Thulite/Doks), a docs page's URL comes from the permalink pattern `docs = "/docs/:sections[1:]/:slug/"` in config/_default/hugo.toml, where :slug means the frontmatter `slug` or the FILE's base name — never the title. A page like content/docs/reference/config.md (title "Configuration", no slug) serves at /docs/reference/config/, so hardcoded prose links built from the title (/docs/reference/configuration/) 404. CI cannot catch this: the Build step is plain `hugo --minify --gc` with no link checker, and the Doks sidebar uses generated permalinks, so navigation works while prose links silently break. When adding cross-links, either link the real permalink or add an explicit `slug` to the target page's frontmatter (which also repairs other pages already using the title-derived URL), and verify prose links by clicking through a local `npm run build` output.
