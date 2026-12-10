---
tag: documentation-accuracy
author: jay-flowers
category: pattern
created_at: 2026-12-10T19:43:10Z
identity: documentation-accuracy-20261210T194310-jay-flowers
tier: draft
as_of: "website@5f52eb37a3f702118da5d335e60bd25fa668effe"
---

Counts embedded in prose are verifiable claims: when a page says "X tools across Y categories" and then enumerates capabilities, the enumeration must either contain exactly Y items (as mappings the reader can count) or be explicitly framed as representative ("spanning Y categories — from A to B"). When a version bump changes such a count, count the enumeration you ship, not just the headline — the reader who counts will assume the rest of the list was dropped or the number is wrong. Also grep the full site (docs pages, dated blog posts, landing blurb) for the old number: a count update that misses one page creates a cross-site contradiction at merge time.
