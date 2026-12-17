---
tag: seo-metadata
author: jay-flowers
category: gotcha
created_at: 2026-12-17T17:18:11Z
identity: seo-metadata-20261217T171811-jay-flowers
tier: draft
as_of: "website@76171c226c97d724003f86c2e5d632d24c807d01"
---

Hugo frontmatter `description` fields become the meta/Open Graph snippet and are truncated near 155–160 characters in search results and link previews. Enumerating file names in a description (e.g. 'plus review-matrix.yaml, reviewer-capabilities.yaml, and model-matrix.yaml') pushes the truncation into a mid-filename cut, which reads as carelessness when the page is shared. Keep descriptions under ~150 characters; put enumerations in the lead paragraph.
