---
tag: docs-accuracy
author: jay-flowers
category: pattern
created_at: 2026-12-13T16:38:41Z
identity: docs-accuracy-20261213T163841-jay-flowers
tier: draft
as_of: "website@d49fed317e3d80622f0363703b04f7b1c2ef0073"
---

A published correction is only as trustworthy as its sweep. When an update note retires one invalid key from a config example (the dewey-knowledge-stores blog note retired the never-read `settings` block), diff the ENTIRE example against the canonical field list before publishing — the blog example also carried a `description:` key that upstream's five-field StoreConfig (name, sources, path, curate_on_index, curation_interval) also disowns, and the note's own "A store takes..." inventory implicitly disowned it without saying so. Readers who apply the note verbatim keep copying the keys it did not name.
