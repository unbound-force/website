---
tag: documentation
author: jay-flowers
category: gotcha
created_at: 2026-12-17T15:34:17Z
identity: documentation-20261217T153417-jay-flowers
tier: draft
as_of: "website@2ff8793bbf743a6e741dbdd4553273ef872e37f4"
---

A PR that both rewords documentation and adds a CI check must re-verify the reworded claims against the new check's triggers. unbound-force/website PR #744 rewrote a tutorial paragraph carrying "learnings-only pull requests run no CI" while adding name-guard.yml with `on: pull_request` and no path filter, so every learnings-only PR now runs a check that greps file contents — the absolute claim went stale in the same PR that falsified it. Phrasing that matches the workflow's own vocabulary ("skip the build", as ci.yml's scope comment says) survives added checks; absolute claims ("run no CI") do not.
