---
topic: ci-gating
tier: draft
compiled_at: 2026-12-27T22:29:32Z
compiled_by: dewey-distill-auto
synthesis_model: gpt-6.2-sol
sources:
  - ci-gating-20261128T002157-jay-flowers
  - ci-gating-20261128T002200-jay-flowers
  - ci-gating-20261128T014638-jay-flowers
  - ci-gating-20261128T014640-jay-flowers
  - ci-gating-20261128T014646-jay-flowers
  - ci-gating-20261128T014648-jay-flowers
  - ci-gating-20261128T002208-jay-flowers
---

# ci-gating

## Fail-closed job gating

GitHub Actions implicitly prepends `success() &&` to a job-level `if:` that contains no status function, so `if: needs.scope.outputs.code == 'true'` skips the build when the detector fails instead of running it. [ci-gating-20261128T002157-jay-flowers, ci-gating-20261128T014638-jay-flowers] A job skipped by `if:` can satisfy a required check of the same name, so a detector failure can leave the old merge gate green even though the build never ran. [ci-gating-20261128T002157-jay-flowers, ci-gating-20261128T014638-jay-flowers]

Skip only when the classifier succeeds and explicitly identifies a safe-to-skip change; use `if: ${{ !cancelled() && !(needs.scope.result == 'success' && needs.scope.outputs.code == 'false') }}` so a detector failure does not suppress the build. [ci-gating-20261128T002157-jay-flowers, ci-gating-20261128T014638-jay-flowers] Pair that condition with an always-run aggregate check that independently derives the expected state using a `case` with an explicit `*` arm that fails, so drift in either half fails red rather than green. [ci-gating-20261128T014638-jay-flowers]

For successful classifications, have the aggregate map the classifier output to the expected build state: the build must run for `code==true` and must be skipped for `code==false`, so the aggregate catches gate wiring drift rather than merely checking job outcomes. [ci-gating-20261128T002208-jay-flowers]

The pattern was validated in website PR #467, gaze PR #373, and unbound-force PR #1202. [ci-gating-20261128T014638-jay-flowers] The canonical issues unbound-force#1194, gaze#372, and dewey#251 still show the vulnerable bare-output condition and should be corrected the next time they are touched. [ci-gating-20261128T014638-jay-flowers]

## Prove that skipped changes cannot affect the build

Before allowing a class of changes to skip a required build, enumerate the build’s actual inputs from its configuration and mounts, then verify that none overlap the skip class. [ci-gating-20261128T014640-jay-flowers] Directory names alone are not proof: module mounts can remap paths that the site generator would otherwise ignore. [ci-gating-20261128T014640-jay-flowers] In website PR #467, `config/_default/module.toml` mounted only `content/`, `data/`, `layouts/`, `i18n/`, `archetypes/`, `assets/`, `static/`, and theme paths under `node_modules`; nothing from `.uf/` or `.opencode/` was mounted. [ci-gating-20261128T014640-jay-flowers]

When a SHA-pinned reusable workflow gates a required check, the effective skip contract—paths, author, and branch patterns—lives in the external repo at the pinned revision. [ci-gating-20261128T002208-jay-flowers] Prefer explicit `with:` inputs such as `learnings_dir`, `toolkit_paths`, and `toolkit_author` to make the contract visible at the call site and keep those values stable across pin bumps; if relying on defaults, name the effective defaults in a call-site comment so reviewers know what to verify when the pin changes. [ci-gating-20261128T002208-jay-flowers]

## Verify the truth table before promotion

When an aggregate merge gate takes all its inputs through `env:` from `needs`, run the exact assertion block locally in Bash and loop over every input combination before the first workflow run. [ci-gating-20261128T014648-jay-flowers] Website PR #467 used this approach for the `ci-ok` job’s `SCOPE`/`CODE`/`BUILD` case table. [ci-gating-20261128T014648-jay-flowers] `actionlint` cannot validate cross-repo output names or the mapping from inputs to expected outcomes, and a throwaway PR exercises only one row at a time. [ci-gating-20261128T014648-jay-flowers]

Before making CI OK required, run a throwaway chore PR and verify `scope=success`, `code=false`, Build skipped, and CI OK green; then force a detector failure and verify that the build is not silently skipped and the aggregate fails. [ci-gating-20261128T002157-jay-flowers, ci-gating-20261128T014638-jay-flowers] The PR introducing the gate takes the full-CI path itself, so it does not exercise either of those rows. [ci-gating-20261128T002157-jay-flowers]

## Coordinate the required-check switch

The aggregate only enforces the gating contract once branch protection requires it; coordinate the switch from the gated build to `ci-ok`, ideally requiring both during the transition. [ci-gating-20261128T002157-jay-flowers, ci-gating-20261128T014646-jay-flowers] When required checks are managed centrally through safe-settings in `unbound-force/.github`, the workflow PR cannot switch branch protection on its own; sequence the owning-repo PR before or immediately after the workflow PR. [ci-gating-20261128T002200-jay-flowers] The gaze rollout made the switch a before-merge prerequisite and included a rollback runbook, while replicator could update repo-level `settings.yml` in the same PR. [ci-gating-20261128T002200-jay-flowers]

File a tracking issue in the ruleset-owning repo when opening the workflow PR, and include the verification prerequisites there rather than leaving them only in the PR description. [ci-gating-20261128T014646-jay-flowers] For website PR #467, the switch belonged to safe-settings `website.yml`, and website #469 made runtime truth-table evidence a prerequisite for promoting CI OK. [ci-gating-20261128T014646-jay-flowers] Document the transition window in a workflow comment as well, so the durable workflow explains the behavior operators may see before the switch. [ci-gating-20261128T002200-jay-flowers]

Mark the switch as pending in required-check header comments and include a dependency marker until the branch-protection change lands; as replicator#189 showed, describing the end state as already in effect misleads maintainers during the transition. [ci-gating-20261128T002208-jay-flowers]

## Open Conflicts

- The same-name required-check guidance says an `if:`-skipped build reports success, so a failed detector can allow a merge during the transition without the build ever running. [ci-gating-20261128T002157-jay-flowers]
- The centrally managed safe-settings rollout notes describe chore PRs waiting on a skipped required check and detector failures surfacing as hangs rather than red checks. [ci-gating-20261128T002200-jay-flowers]
