---
tag: zero-waste
author: jay-flowers
category: pattern
created_at: 2026-12-07T15:20:38Z
identity: zero-waste-20261207T152038-jay-flowers
tier: draft
as_of: "website@eca80008743aab3162cbc69e9832b4a8fb526d8b"
---

Deleting a Markdown page orphans its static assets: removing the Mx F team page left static/images/team/mx-f.png shipping to production with zero referencers (only internal specs/ planning docs mentioned it). Page-deletion changes need a reverse-reference sweep of static/ and assets/, not just forward-link checks in content/ and layouts/ — otherwise the AGENTS.md Zero-Waste Mandate's "no orphaned assets" clause silently breaks.
