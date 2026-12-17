---
tag: contributor-experience
author: jay-flowers
category: gotcha
created_at: 2026-12-17T15:34:13Z
identity: contributor-experience-20261217T153413-jay-flowers
tier: draft
as_of: "website@2ff8793bbf743a6e741dbdd4553273ef872e37f4"
---

A CI guard that rejects contributions over a banned string must self-explain at the enforcement surface: the workflow header and the failure annotations should say why the name is banned (e.g., "a maintainer's personal tooling this project neither ships nor supports") and what generic wording replaces it, or outside contributors meet an unexplained red check. Keep the rationale name-free and split the pattern inside the workflow file (e.g., 'h''ud') so the guard does not match itself; scope the pattern tightly (gh[-_ ]?hud, not "hud") so base64 integrity hashes in lockfiles cannot trip it.
