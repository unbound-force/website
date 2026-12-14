---
tag: dewey-docs
author: jay-flowers
category: context
created_at: 2026-12-14T19:56:59Z
identity: dewey-docs-20261214T195659-jay-flowers
tier: draft
as_of: "website@5f73dca291b8bcac3bc6f31cf13ef9e1c0f2ae6a"
---

The website's Dewey tool-count claims (55 MCP tools / 17 categories / 48 on the default Obsidian backend / 7 Logseq-only: 3 flashcard + 2 whiteboard + query_datalog + get_references) appear on three pages — content/docs/projects/dewey.md (lead :17 and tools :47), content/docs/team/dewey.md:35, and content/blog/dewey-curator-blog.md:93 — and no automated check covers them. The reference check validates uf banners/commands/config/slash and Dewey version banners, not tool counts, so a Dewey release that adds or moves tools (watch the README tool tables' Backend column) stales all three pages silently. Verify counts against the Dewey README tool tables when updating, and keep all three pages in sync — PR #702 established "48 with the default Obsidian backend" as the canonical qualifier phrasing across them.
