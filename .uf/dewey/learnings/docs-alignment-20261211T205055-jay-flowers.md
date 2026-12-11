---
tag: docs-alignment
author: jay-flowers
category: pattern
created_at: 2026-12-11T20:50:55Z
identity: docs-alignment-20261211T205055-jay-flowers
tier: draft
as_of: "website@78ae97bcae8a26be5749339c911f26f573310c7f"
---

When an advisory issue asks to confirm a trigger condition against source and align multiple doc pages, state the source-verified rule in its full scope on every page that names the trigger, and mark any concrete enumeration added for readability as an example (em-dash or 'for example') rather than placing it inside the conditional that defines the trigger. In PR #658 (website quick/v025-advisories), config.md's rewritten backup sentence read 'Whenever it changes an existing file, by adding or removing sections, it first saves the previous version as .uf/config.yaml.bak' — the init.go-verified rule is 'backup fires whenever config init changes an existing file', so the unmarked qualifier re-fenced the trigger in narrower scope than the verified rule, the same two-scope inconsistency class that produced the advisory issue being fixed.
