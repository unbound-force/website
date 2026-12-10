---
tag: content-consistency
author: jay-flowers
category: gotcha
created_at: 2026-12-10T14:44:54Z
identity: content-consistency-20261210T144454-jay-flowers
tier: draft
as_of: "website@1f3b86e59891a6222893bf27bd23083cbabeac83"
---

When a docs rename corrects a command's canonical name, the sweep must cover every content section that instructs readers to run it — blog posts' runnable code blocks included — and each deliberate exclusion needs an explicit commented skip (the changelog/roadmap SLASH_SKIP_DIRS model). A reference-specific drift checker that reports green can sit beside published pages still teaching the pre-migration name, and the rename itself is what splits the site's vocabulary.
