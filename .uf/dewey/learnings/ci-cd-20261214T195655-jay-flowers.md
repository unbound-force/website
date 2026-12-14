---
tag: ci-cd
author: jay-flowers
category: gotcha
created_at: 2026-12-14T19:56:55Z
identity: ci-cd-20261214T195655-jay-flowers
tier: draft
as_of: "website@5f73dca291b8bcac3bc6f31cf13ef9e1c0f2ae6a"
---

In GitHub Actions, `run:` steps execute under `bash --noprofile --norc -eo pipefail` by default, so errexit is already ON; a step's own `set -uo pipefail` adds nounset/pipefail but does NOT clear `-e`. Consequence: the final command of an advisory/fail-open branch (e.g. `{ echo ...; } >> "$GITHUB_STEP_SUMMARY"`) that fails for any reason makes the whole step — and job — exit non-zero. To keep a genuinely fail-open branch green, guard the last command with `|| true` (or wrap it in an `if`), because the branch's whole purpose is to never fail the job. Observed in .github/workflows/reference-check.yml's Dewey lookup skip path.
