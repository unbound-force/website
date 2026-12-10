---
tag: documentation-drift
author: jay-flowers
category: gotcha
created_at: 2026-12-10T14:44:50Z
identity: documentation-drift-20261210T144450-jay-flowers
tier: draft
as_of: "website@1f3b86e59891a6222893bf27bd23083cbabeac83"
---

A command-rename fix is only as complete as its propagation surface. In unbound-force/website PR #574, slash commands were renamed to their shipped /uf.* names everywhere under content/docs and a new scripts/check-reference.py gate was added to keep docs honest — but check_slash globs only content/docs/**/*.md + layouts/**/*.html, so content/blog kept teaching the old names in a published post's title and Open Graph description. Sharper still: the blog had two same-titled posts on the same topic, and the NEWER one (2026-08) taught the OLDER command name while the May post already used /uf.review-pr. When unifying command or capability naming site-wide, enumerate every public surface (docs, blog, landing pages, menus) and make the verification gate's scan scope match that surface; exclusions should be deliberate and documented, like the checker's SLASH_SKIP_DIRS for changelog/roadmap, not accidental.
