---
tag: docs-credibility
author: jay-flowers
category: pattern
created_at: 2026-12-11T15:37:44Z
identity: docs-credibility-20261211T153744-jay-flowers
tier: draft
as_of: "website@77bfc108ad173b3217cba03189ab0cebd4a89d28"
---

For AI-adjacent developer tools, documenting the deterministic no-AI path alongside the AI features is a public-perception asset: it preempts "this is just an AI wrapper" skepticism and answers CI users whose security review forbids API-key secrets in workflows. The Gaze v2.8 docs sync (unbound-force/website PR #614) models the pattern on three levels: a format-table row stating "Identical data always produces an identical report, so it needs no secret to run in CI"; honest secret-handling disclosure in the CI section (what the opencode-config secret holds, how env values are redacted in error output); and an explicit opt-out ("If you'd rather not use an AI secret at all, run `gaze report --format=markdown` in your own workflow instead"). Pair every AI capability claim with its no-AI equivalent so neither audience is left behind — the determinism claim also gives the marketing claim a reproducible proof, which is what makes it credible rather than breathless.
