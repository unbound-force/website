---
tag: ci-cd
author: jay-flowers
category: pattern
created_at: 2026-12-17T15:34:16Z
identity: ci-cd-20261217T153416-jay-flowers
tier: draft
as_of: "website@2ff8793bbf743a6e741dbdd4553273ef872e37f4"
---

A self-referential forbidden-string guard can avoid matching its own pattern by splitting the literal in source: `pattern='gh[-_ ]?h''ud'` stores the full regex `gh[-_ ]?hud` while the file's own bytes never contain it (shell single-quote concatenation). Pair it with a case-insensitive ERE over tracked files (`git grep -n -I -i -E \"$pattern\"`) plus a separate pipe of the PR title/body through the same pattern, and pass untrusted PR text via `env:` with `\"${VAR:-}\"` — never inline `${{ github.event.* }}` inside a `run:` block. Note git grep exits 2 on error (distinct from 1 for no match); capture the status so the guard fails closed instead of open.
