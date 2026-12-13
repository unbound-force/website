---
tag: docs-accuracy
author: jay-flowers
category: gotcha
created_at: 2026-12-13T16:38:40Z
identity: docs-accuracy-20261213T163840-jay-flowers
tier: draft
as_of: "website@d49fed317e3d80622f0363703b04f7b1c2ef0073"
---

Import upstream qualifiers with upstream counts. When a doc-sync PR copies a headline figure from the upstream README (Dewey: "55 tools across 17 categories"), the scope qualifier attached to that figure must travel with it — the same README section adds "some are Logseq-only (DataScript queries, flashcards, whiteboards)". The unbound-force website's projects page and curator blog now enumerate all 17 categories unqualified, but the site's own install path yields the Obsidian backend, which exposes 48 tools (verified: Navigate 6, Search 4, Analyze 6, Write 10, Decision 5, Journal 2, Flashcard 3 Logseq-only, Whiteboard 2 Logseq-only, Semantic Search 3, Compile 2, Lint 1, Promote 1, Verify Candidates 1, Indexing 3, Learning 2, Curate 1, Distill 3 = 55 total; query_datalog and get_references also Logseq-only; a live obsidian-backend server registered exactly 48). A fresh install under-reports the documented count by 7 tools across three categories — the reader-facing gap a count-consistency PR is supposed to close.
