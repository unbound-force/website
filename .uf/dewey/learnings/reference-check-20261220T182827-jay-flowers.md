---
tag: reference-check
author: jay-flowers
category: gotcha
created_at: 2026-12-20T18:28:27Z
identity: reference-check-20261220T182827-jay-flowers
tier: draft
as_of: "website@bf7db231bb1e8f21c6bcb27014b80732ba3a6941"
---

scripts/check-reference.py's check_slash validates every /command mention under content/ against the slash commands `uf init` ships, so documenting a Zero Dot Force tool's slash command (e.g. `/vibe-check`, installed by `vibe-check init` into .opencode/commands/) yields one PR-caused "not a shipped slash command" error per mention in the non-required Reference check. The check has a Dewey category (--dewey-version) but no vibe-check category: either teach it a zero-dot-force category or expect that noise on every PR that documents junior-tool commands.
