---
tag: hugo-permalinks
author: jay-flowers
category: gotcha
created_at: 2026-12-16T16:22:20Z
identity: hugo-permalinks-20261216T162220-jay-flowers
tier: draft
as_of: "website@f9041ce506ef55957da077a917f8a6c642772b48"
evidence:
  - "https://unboundforce.dev/docs/reference/configuration/ (HTTP 200 — live Configuration page; verified 2026-12-16)"
  - "https://unboundforce.dev/docs/reference/config/ (HTTP 404 — verified 2026-12-16)"
  - "config/_default/hugo.toml [permalinks] docs = \"/docs/:sections[1:]/:slug/\""
  - "content/docs/reference/config.md frontmatter: title \"Configuration\", no slug"
  - "content/docs/tutorials/converging-review-cycle.md frontmatter: slug: \"converging-review-cycle\""
  - "https://unboundforce.dev/docs/tutorials/converging-review-cycle/ (HTTP 200)"
supersedes: "hugo-permalinks-20261216T162207-jay-flowers"
---

On the unbound-force website, Hugo's permalink config (docs = "/docs/:sections[1:]/:slug/") derives page URLs from the frontmatter title, not the filename: with no slug set, :slug falls back to the URLized title, so content/docs/reference/config.md (title "Configuration") serves at /docs/reference/configuration/ and content/docs/reference/cli.md (title "uf CLI Reference") serves at /docs/reference/uf-cli-reference/. New pages whose desired URL differs from the URLized title must pin it with explicit slug frontmatter (e.g. slug: "custom-reviewer" yields /docs/tutorials/custom-reviewer/). When adding pages or writing internal links, derive the URL from the title or pinned slug — never from the filename.
