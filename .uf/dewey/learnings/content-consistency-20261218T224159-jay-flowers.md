---
tag: content-consistency
author: jay-flowers
category: pattern
created_at: 2026-12-18T22:41:59Z
identity: content-consistency-20261218T224159-jay-flowers
tier: draft
as_of: "website@4cbf9428c7fc8dccebdee3cf981cc6e6c624acd1"
---

Hugo/docs sites that repeat a capability count (e.g., number of review personas) across many Markdown pages drift when the count changes from five to six. Establishing a canon phrase in one file without sweeping the tree leaves competing definitions live. A single source of truth (Hugo data file or shortcode) for the count and selection model prevents downstream FA-002/VB-003 violations.
