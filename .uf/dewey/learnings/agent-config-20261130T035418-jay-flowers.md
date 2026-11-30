---
tag: agent-config
author: jay-flowers
category: gotcha
created_at: 2026-11-30T03:54:18Z
identity: agent-config-20261130T035418-jay-flowers
tier: draft
as_of: "website@f691472c2304563e5e5a32a78ab9805e9cd4521a"
---

Provider-specific `model:` pins in `.opencode/agents/*.md` frontmatter (e.g. `model: google-vertex-anthropic/claude-opus-4-6@default`) make that persona hard-fail with "Model not found" on any machine without the provider configured — and vertex-anthropic models additionally require manual per-project enablement in the Vertex Model Garden. Observed in the #482 council review (divisor-pr and divisor-techwriter silently dropped from the panel); fixed by unbound-force/website PR #485. Org convention (unbound-force archived openspec change 2026-04-28-unified-config, decision D11): NO agent file pins a model — subagents inherit the invoking session's model via opencode's config hierarchy; model choice is an OpenCode config concern, not UF infrastructure. Agent .md files copied between unbound-force repos must have model pins stripped (the website repo's two stragglers were created after the org-wide cleanup). Detect drift with `grep '^model:' .opencode/agents/`.
