---
tag: content-consistency
author: jay-flowers
category: pattern
created_at: 2026-12-17T15:40:29Z
identity: content-consistency-20261217T154029-jay-flowers
tier: draft
as_of: "website@7fc6bf776f4b8d0b31333699856b3d2e9c40247e"
---

When a docs PR rewrites a cross-cutting behavioral model (who runs in a review, what gates a merge), sweep the whole content tree for the retired model's vocabulary before considering the change done: grep for its signature phrases ("all personas", "council of nine", "No configuration flags, no manifest files", "per-persona") and check every page a changed sentence links to — a corrected sentence linking to a page that still publishes the old model creates an immediate reader-visible contradiction. In unbound-force/website that sweep is mandated by the Neighborhood Rule (verify changes against ALL existing pages) and content pack VB-003/VB-004/FA-001.
