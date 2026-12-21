---
topic: ci
tier: draft
compiled_at: 2026-12-21T06:24:05Z
compiled_by: dewey-distill-auto
synthesis_model: gpt-6.2-sol
sources:
  - ci-20261125T212341-jay-flowers
  - ci-20261128T002204-jay-flowers
  - ci-20261210T144453-jay-flowers
---

# ci

## PR-Time CI Parity

When the repository’s only CI workflow runs on pushes to `main` and there are no PR checks, “CI green” at PR time means passing the CI Parity Gate’s local replication, not obtaining a green check run [ci-20261125T212341-jay-flowers]. Cross-reference the CI Parity Gate wherever policy documents list “CI green” as a PR acceptance criterion so authors and reviewers know how to verify it [ci-20261125T212341-jay-flowers].

## Merge-Gate Dependencies and Recovery

Using a personal repository’s reusable workflow, such as `jflowers/ship pr-scope.yml`, as the merge gate’s scope detector creates a recovery deadlock: if the repository is deleted, made private, or renamed, or the pinned commit becomes unreachable, scope correctly fails closed on every PR, including the PR that would repair the pin [ci-20261128T002204-jay-flowers]. Replicator and Gaze avoided this external dependency by inlining their scope detectors while retaining the same pattern of skipping heavy jobs [ci-20261128T002204-jay-flowers].

If the detector remains a reusable workflow, document the break-glass and repin procedure at the `uses:` line, including the symptom: a red CI OK check with `::error::scope: failure` [ci-20261128T002204-jay-flowers]. Follow CI-002 when repinning: resolve the source’s `main` branch or tag and obtain the SHA from the API, never from memory [ci-20261128T002204-jay-flowers]. The recovery paths are an administrator merge that bypasses branch protection or an emergency org safe-settings edit; verify before an outage whether branch protection applies to administrators [ci-20261128T002204-jay-flowers].

## Checker Subprocess Failures

When a CI checker invokes the tool it validates, check the child’s return code before interpreting its output, and fail with a diagnostic that names the command and includes its stderr [ci-20261210T144453-jay-flowers]. Returning combined stdout and stderr without checking the exit status can make “the tool could not run” look like “the tool reported nothing,” particularly with a hardcoded `PATH` such as `/usr/bin:/bin`; inheriting `HOME` also lets local runs mutate user-level state [ci-20261210T144453-jay-flowers]. The `run()` helper in `scripts/check-reference.py` on unbound-force/website PR #574 illustrated how the underlying failure can surface as a traceback for a missing output file or as false findings that every documented slash command is missing [ci-20261210T144453-jay-flowers].
