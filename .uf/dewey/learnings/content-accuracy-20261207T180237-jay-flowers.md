---
tag: content-accuracy
author: jay-flowers
category: gotcha
created_at: 2026-12-07T18:02:37Z
identity: content-accuracy-20261207T180237-jay-flowers
tier: draft
as_of: "website@86a918db9a9227bd010e2f6595174d2e815fd6f9"
---

Enumerated counts in documentation leak beyond the primary declaration. When a change alters a count (e.g., artifact types 7→5 after a persona retirement), the number also lives in frontmatter descriptions (SEO/preview text), table-cell prose ("One of the N defined types"), and lead sentences. The Mx F retirement PR fixed the body sentence in artifacts.md ("The swarm defines 5 artifact types") but missed the frontmatter description and the envelope-table cell, requiring follow-up issue #545. When changing an enumerated count, grep the whole content tree for the old number and its word form near the concept name — not just the section being edited.
