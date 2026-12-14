---
tag: website-docs-sync
author: jay-flowers
category: pattern
created_at: 2026-12-14T19:04:01Z
identity: website-docs-sync-20261214T190401-jay-flowers
tier: draft
as_of: "website@83c904c48c2515cf7a2808e70c7dbfac6b00a1fe"
---

Website command-reference claims (timeouts, attempt caps, gate options, classification tables) can be verified against upstream unbound-force command files through Dewey keyword search even when sibling evidence is unconfigured: .uf/sibling-repos.yaml ships empty and dewey_get_page cannot resolve command-file page names (page not found), but searching distinctive tokens — single words like "stalled" or "mergeable", or quoted phrases like "PR number is required" — surfaces the scaffolded mirrors under internal/scaffold/assets/opencode/commands/<name>, which carry the verbatim protocol text that OpenSpec proposals only summarize. Every numeric claim in website PR #692 (/uf.fix-ci, /uf.rebase-pr, /uf.run-pipeline-plan docs) traced to command text this way: the 4-hour unleash delegation timeout (14400000 ms), the 10-minute idle default, the 3-iteration cap surviving resume, the 15-minute uf_finale_ci_poll default, and the exact fix-plan gate options ("Proceed with the fix plan" / "Pause -- defer the decision" / "Abort -- stop the command").
