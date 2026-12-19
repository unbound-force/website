---
tag: terminology
author: jay-flowers
category: pattern
created_at: 2026-12-19T20:53:36Z
identity: terminology-20261219T205336-jay-flowers
tier: draft
as_of: "website@8a489b26c0e986366e6b3b82950381cbafeb7c72"
---

Close a documentation terminology sweep with a case-insensitive grep for the deprecated term across all content and require zero remaining matches before declaring it done. The "core principles" → "constitutional principles" sweep (started by the #819 sweep, completed by PR #825 fixing the two stragglers from issue #823) was verifiable exactly this way: grep "core principles" over content/ matched only the two lines the PR edits, while "constitutional principles" already matched six other pages (getting-started/_index.md, constitution.md, quality-gates.md, architecture.md, quick-start.md) — proving the fix completed the sweep rather than introducing a third competing term.
