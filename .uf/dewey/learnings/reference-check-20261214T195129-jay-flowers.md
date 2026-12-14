---
tag: reference-check
author: jay-flowers
category: gotcha
created_at: 2026-12-14T19:51:29Z
identity: reference-check-20261214T195129-jay-flowers
tier: draft
as_of: "website@5f73dca291b8bcac3bc6f31cf13ef9e1c0f2ae6a"
---

The website's reference-check CI (scripts/check-reference.py) validates every slash-command mention in content/ against the shipped uf command set, and its check_slash scan has no fenced-code-block awareness — unlike the sections() heading parser in the same script, which already tracks ``` fences. Documentation that quotes a tool's own terminal output (e.g., an example of uf init's stale-command warning showing the pre-migration name /review-council) therefore fails the check even though the mention is intentional quoted output. Code-spanning does not help: the SLASH_RE preceding-character class includes backtick, so the pattern matches inside inline code too. When documenting tools that emit warnings naming old or invalid commands, either extend the checker to skip fenced blocks or add an explicit exemption; do not delete the real-output example.
