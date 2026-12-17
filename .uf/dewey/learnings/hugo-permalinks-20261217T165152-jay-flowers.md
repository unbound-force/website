---
tag: hugo-permalinks
author: jay-flowers
category: gotcha
created_at: 2026-12-17T16:51:52Z
identity: hugo-permalinks-20261217T165152-jay-flowers
tier: draft
as_of: "website@b9eabb67af30073cadcdad6f87f64972205747ab"
---

On the unbound-force website, hugo.toml's permalink pattern for the docs section is "/docs/:sections[1:]/:slug/", and Hugo's :slug token falls back to the slugified page TITLE when no slug frontmatter is set — not the filename. So content/docs/reference/config.md (title "Configuration") serves /docs/reference/configuration/, and cli.md (title "uf CLI Reference") serves /docs/reference/uf-cli-reference/. When validating internal links during doc review, derive the target URL from the page's title, not its filename: checking by filename produces false "broken link" positives (13+ existing links correctly point at /docs/reference/configuration/#review-council-configuration), and linking by filename would create real dead links.
