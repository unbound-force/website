---
topic: ci-cd
tier: draft
compiled_at: 2026-12-21T06:24:21Z
compiled_by: dewey-distill-auto
synthesis_model: gpt-6.2-sol
sources:
  - ci-cd-20261211T130639-jay-flowers
  - ci-cd-20261214T195655-jay-flowers
  - ci-cd-20261214T195656-jay-flowers
  - ci-cd-20261217T153414-jay-flowers
  - ci-cd-20261217T153416-jay-flowers
---

# ci-cd

## Match local and CI build toolchains

On Hugo 0.155.x extended, `css.Sass` falls back to embedded LibSass when `dart-sass-embedded` is not on PATH, so installing Dart Sass only in CI can leave local `npm run build` using a different compiler from production [ci-cd-20261211T130639-jay-flowers]. LibSass can accept SCSS that Dart Sass rejects, so a passing local build can mask a CI failure [ci-cd-20261211T130639-jay-flowers]. Declare the Sass compiler in the project toolchain or document the required global installation in the local setup steps so both environments use the same compiler [ci-cd-20261211T130639-jay-flowers].

## Keep advisory steps fail-open

When GitHub Actions invokes a `run:` step with `bash --noprofile --norc -eo pipefail`, errexit is already enabled; `set -uo pipefail` adds nounset and enables pipefail without clearing `-e` [ci-cd-20261214T195655-jay-flowers]. Even a failed write to the step summary at the end of an advisory branch can fail the step and job, as the Dewey lookup skip path in `.github/workflows/reference-check.yml` demonstrated [ci-cd-20261214T195655-jay-flowers]. Guard the final advisory command with `|| true` or run it as an `if` condition so a reporting failure does not turn a deliberate skip into a job failure [ci-cd-20261214T195655-jay-flowers].

## Diagnose cross-repository lookups

The default `${{ github.token }}` is scoped to the workflow’s repository; a successful `gh release view --repo <other-owner>/<repo>` against a public repository does not mean the token grants access to that repository [ci-cd-20261214T195656-jay-flowers]. If a lookup fails, check whether the target was renamed or deleted, became private, or the request was rate-limited [ci-cd-20261214T195656-jay-flowers]. For a private target, supply a dedicated PAT or GitHub App token with access rather than adjusting the default token [ci-cd-20261214T195656-jay-flowers]. Error and skip messages should tell operators to confirm the target is public or supply a token with access, rather than vaguely asking them to check the default token’s access [ci-cd-20261214T195656-jay-flowers].

## Make merge guards enforceable

A standalone guard does not block merges until its status check is required; auto-merge can proceed despite a failing optional guard [ci-cd-20261217T153414-jay-flowers]. Because `needs` cannot reference jobs in another workflow, register the standalone check in branch protection or move the guard job into the same workflow as the existing required-check aggregator [ci-cd-20261217T153414-jay-flowers]. Ship enforcement with the guard, or document the staged rollout in the workflow header so maintainers know when the check is advisory [ci-cd-20261217T153414-jay-flowers].

## Scan repository content and PR text safely

To prevent a forbidden-string guard from matching itself, use shell quote concatenation: `pattern='gh[-_ ]?h''ud'` builds the complete regex at runtime without writing the contiguous pattern into the workflow source [ci-cd-20261217T153416-jay-flowers]. Scan tracked files with `git grep -n -I -i -E "$pattern"` and pipe the PR title and body through a separate case-insensitive scan using the same regex [ci-cd-20261217T153416-jay-flowers]. Pass untrusted PR text through `env:` and read it with a quoted variable expansion that defaults to an empty string, rather than interpolating `${{ github.event.* }}` directly into a `run:` block [ci-cd-20261217T153416-jay-flowers]. Capture the `git grep` exit status and distinguish no match (1) from an error (2) so a broken scan fails closed instead of passing silently [ci-cd-20261217T153416-jay-flowers].
