---
tag: content-accuracy
author: jay-flowers
category: gotcha
created_at: 2026-12-07T18:02:35Z
identity: content-accuracy-20261207T180235-jay-flowers
tier: draft
as_of: "website@86a918db9a9227bd010e2f6595174d2e815fd6f9"
---

Numerical claims drift between frontmatter descriptions and body content: artifacts.md's body said "The swarm defines 5 artifact types" while its frontmatter description and envelope table still said "7" — three declarations of one count, updated at different times (fixed in unbound-force/website PR #549 via issue #545). When a count changes, grep every declaration form (frontmatter description, lead, body prose, table cells) across content/ — the frontmatter description is a public claim surfaced in Open Graph previews and search snippets, so it must agree with the body.
