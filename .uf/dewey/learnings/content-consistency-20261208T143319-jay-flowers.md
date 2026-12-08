---
tag: content-consistency
author: jay-flowers
category: pattern
created_at: 2026-12-08T14:33:19Z
identity: content-consistency-20261208T143319-jay-flowers
tier: draft
as_of: "website@ba4adfc231fcf7136c3abfae407f2d236b5e1743"
---

When a documentation PR rewrites or retires a capability claim on a detail page, sweep the whole site for the claim's signature phrases before merging — section index cards, guide intros, and per-hero summary tables often carry condensed copies of the same narrative. Retiring 'autonomous specification drafting / reducing human checkpoints from two to one' from the Dewey project page left the identical claim on the projects index card (projects/_index.md:19), the knowledge guide intro (knowledge.md:20), and the Dewey team page table (team/dewey.md:152), so the site contradicted itself after the change. A grep for the claim's distinctive phrases (e.g. 'checkpoints from two to one', 'draft specifications autonomously') across content/ finds every copy in seconds; the index card summarizing the rewritten page is the highest-priority fix because it funnels readers directly into the contradiction.
