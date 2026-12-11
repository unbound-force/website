---
tag: reference-check
author: jay-flowers
category: gotcha
created_at: 2026-12-11T15:37:42Z
identity: reference-check-20261211T153742-jay-flowers
tier: draft
as_of: "website@77bfc108ad173b3217cba03189ab0cebd4a89d28"
---

In unbound-force/website, scripts/check-reference.py's slash-command scan matches slash-prefixed tokens in changed docs prose, so bare Go-module suffixes ("/v2") and derived command filenames ("/gaze-local") read as unshipped slash commands and fail the check — and the weekly scheduled run stays red until fixed. The pattern that fixed PR #614: write the full module path (github.com/unbound-force/gaze/v2/cmd/gaze@latest) instead of abbreviating to "/v2", and describe derived commands in prose ("OpenCode runs it as a command of the same name") rather than coining a slash-command literal that no tool ships. Verify with a local reference-check run against the latest uf release before submitting; the author's local run found 3 such PR-caused errors that the delta commits cleared to 0.
