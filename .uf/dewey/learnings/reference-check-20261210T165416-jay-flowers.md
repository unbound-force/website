---
tag: reference-check
author: jay-flowers
category: gotcha
created_at: 2026-12-10T16:54:16Z
identity: reference-check-20261210T165416-jay-flowers
tier: draft
as_of: "website@3f7cca540d3d2bc950d96678858891cf7c7b7825"
---

A docs-vs-release reference check that only matches slash-prefixed command mentions cannot see bare command-name lists, which drift just as badly. On the unbound-force website, a docs table row naming commands without a leading slash (review-council, agent-brief, uf-init, cobalt-crush, ...) passed the reference check while documenting pre-rename and nonexistent commands. When a tool's command namespace is renamed, grep for bare names in table cells and prose — not just /slash-command forms — or extend the check to cover backticked bare names in command-listing tables.
