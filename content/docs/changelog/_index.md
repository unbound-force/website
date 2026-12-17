---
title: "Changelog"
description: "Release history for the Unbound Force toolchain — user-facing changes per release, sourced from actual release artifacts."
lead: "User-facing changes per release."
date: 2026-05-02T00:00:00+00:00
draft: false
weight: 10
toc: true
---

Each entry summarizes the user-facing changes in a `uf` release. The full notes, including internal and dependency changes, are on the [releases page](https://github.com/unbound-force/unbound-force/releases).

## v0.26.0 — 2026-12-16

Re-run `uf init` in each repo to pick up the updated review commands, plugin, and `.gitignore` entries.

### Changed

- **Risk augmentation follows the review matrix** -- The review commands now honor `risk_augmentation.enabled` in `.uf/review-matrix.yaml`, which the starter matrix sets to `true`. A security-sensitive change gets one extra adversary run, and a diff over 500 lines gets one extra architect run, each on the neighboring profile. Before v0.26.0 the block had no effect. Set `enabled: false` to turn it off. See [Review Council Configuration](/docs/reference/configuration/#review-council-configuration).

### Fixed

- **Command arguments reach seven commands reliably** -- `/uf.review-pr`, `/uf.address-feedback`, `/uf.triage-issue`, `/uf.rebase-pr`, `/uf.fix-ci`, `/uf.agent-brief`, and `/uf.init` read their arguments from the top of the prompt. Before, `/uf.review-pr 123` could miss the PR number and fall back to auto-detecting the PR.
- **`.gitignore` gaps after `uf init`** -- `uf init` no longer leaves `.opencode/.gitignore` ignoring itself, so fresh clones get the file and `.opencode/package.json` stays tracked. The managed root `.gitignore` block now also covers `.uf/gateway.pid`, `.uf/replicator/replicator.log`, and `.opencode/undefined/`. `uf doctor` warns in its "Scaffolded Files" group when `.opencode/.gitignore` is ignored.
- **`/uf.run-pipeline-plan` works outside the uf repo** -- It opens PRs against your own repo, or its fork parent, instead of a hardcoded uf repo. Its scaffold-sync steps run only in repos that have `internal/scaffold/assets/`.

## v0.25.0 — 2026-12-11

Re-run `uf init` in each repo to pick up the updated review commands and plugin tools.

### Added

- **`/uf.review-pr --body-only`** -- Posts every finding, advisories included, as a numbered entry in the review body instead of inline comments. Findings keep stable `UF-<n>` ids across review rounds, and a re-review after a body-only review still qualifies for the [light check](/docs/getting-started/common-workflows/#re-reviews-light-check-or-full-council), the cheaper re-review that skips the full council.
- **`/uf.review-pr --result <path>`** -- Writes what the run posted, or that it posted nothing, as JSON: the verdict, review event and URL, head SHA, findings, and resolved ids.
- **`/uf.review-pr` resolves its own threads** -- When a `/uf.review-pr` re-review finds one of its earlier inline findings fixed, or accepts the author's rebuttal, it resolves that thread. It only resolves threads posted by the account running it; everyone else's stay open.
- **Rebuttal backstop in `/uf.address-feedback`** -- When a reviewer approves the PR after you rebutted one of their threads, the command shows the thread and asks whether to resolve it. It never resolves one without your yes.
- **Unresolved thread count** -- `/uf.review-pr` and `/uf.address-feedback` both end with `Unresolved threads (all): N` for the whole PR, or `unknown` if GitHub couldn't be read.

### Removed

- **The `workflow` config section** -- It only configured the orchestration engine and its `workflow-*` commands, removed in v0.20.0, so it had no effect. `uf config init` no longer writes it and removes it from an existing `.uf/config.yaml`, keeping a backup in `.uf/config.yaml.bak`. An uncommented `workflow:` key is still ignored, and `uf config validate` warns about it without failing.

## v0.24.0 — 2026-12-06

Re-run `uf init` in each repo to pick up the patched OpenCode plugin dependencies.

### Added

- **Stale model pin warning** -- `uf init` warns when a `.opencode/agents/*.md` file pins a `model:` that its template no longer sets. Pinned agents fail with "Model not found" on machines without that provider. The warning names each file and model; a plain `uf init` never edits agent files, so remove the pin by hand or keep it on purpose (`uf init --force` resets the agent files uf ships, discarding your edits). `uf doctor` reports the same drift as a warning in its "Scaffolded Files" group.

### Security

- The scaffolded `.opencode/package.json` overrides `cross-spawn` to 7.1.2, fixing a Critical and a High advisory in the 7.0.6 copy pulled in by the OpenCode plugin SDK.

## v0.23.0 — 2026-11-26

### Added

- **Reviews gate on the frozen PR head** -- In PR mode, review runs against the PR head as it stood when the review started, so a push mid-review can't slip unreviewed commits into the verdict.

### Fixed

- Delegations that fail while writing their report are recovered instead of lost.
- Council prepare errors are routed and reported, and the review's working directory is scoped correctly.
- `speckit.testreview.md` is scaffolded by Gaze again.

## v0.22.0 — 2026-11-16

Unattended runs now either do the work or fail visibly. Re-run `uf init` in each repo to pick up the new commands, plugin tools and gate fixes; `uf doctor` now requires Replicator v0.7.0 or later.

### Added

- **`uf gate`** -- A headless check that the work meets the constitution for each phase (specify, plan, implement, review, pr). Prints JSON and exits non-zero on failure, for use in a harness or git hook.
- **`/uf.fix-ci [PR]`** -- Diagnoses each failing check from its logs, classifies the cause, and asks before fixing anything.
- **`/uf.rebase-pr <PR>`** -- Rebases a conflicted PR onto its base and force-pushes with lease.
- **Project-declared pre-flight checks** -- Declare your own deterministic checks in `.uf/preflight.yaml`; pre-flight runs them and reviewers see their output.
- **Capability-based model selection** -- `uf_delegate_command` picks a model by capability (`spec-authoring`, `code-writing`, `content-writing`, `mechanical`) from `.uf/model-matrix.yaml`. Personal choices go in a gitignored override file that `uf init` seeds and never overwrites.
- **New Divisor personas** -- `divisor-linguist` and the `instruction-lint` linter review the prose that drives agents; `divisor-determinism` reviews against the determinism rules.
- **Nightly command evals** for `/uf.review-council`.

### Changed

- **Reviews and gates fail closed** -- A reviewer that runs out of output can no longer count as an approval, a spec review can't move past an undecided REQUEST CHANGES, and a gate override must point to a recorded human decision.
- **Long unattended delegations** -- Nested delegations share one timeout budget, model selection checks context-window fit, compaction loops are caught, and `/uf.unleash` task budgets are sized to the task.
- **`/uf.address-feedback`** asks through the question tool at every decision point and only changes code for CRITICAL and HIGH findings.
- **`/uf.review-pr`** re-reviews when the PR head has moved, and posts an advisory-only verdict as an approval.
- **Large changesets** are reviewed from a manifest with on-demand diff chunks instead of the whole diff in every prompt.

### Security

- `/uf.triage-issue` posts through dedicated tools, closing a heredoc breakout; the heredoc ban now covers escaped delimiters and scans agents and skills.

## v0.21.0 — 2026-10-26

`/uf.unleash` is now autonomous and self-healing end to end.

### Added

- **Autonomous tier routing** -- On `main` or an unrecognized branch, `/uf.unleash` picks Speckit, OpenSpec or the new Quick tier itself. Risk signals rule out Quick for risky changes, and issue references carry through so `/uf.finale` writes `Closes #N`.
- **Self-healing gates** -- A failing check at a blocking gate goes to the build-test-fix loop instead of halting the pipeline.
- **Review inside the pipeline** -- Review councils run directly in `/uf.unleash`, spec review decides per finding, and a `review-voice` convention pack keeps reviewer tone consistent.

### Changed

- **`/uf.finale`** syncs with the base branch before pushing, so PRs aren't born stale.
- **Deterministic delegation fails closed** without a verified skill or script reference.

### Fixed

- `uf init` no longer skips Speckit scaffolding on an existing install.
- The uf-workflow and uf-finale plugins no longer corrupt the OpenCode TUI with stray console output.

## v0.20.0 — 2026-10-13

### Added

- **Review dispatch tools** -- `dispatch_agent_run`, `build_review_prompts`, `dispatch_review_runs` and `fetch_pr_review_context` move review orchestration out of prose and into plugin tools, with stateful sessions and consolidated verdicts.
- **Checkpoint progress tracking** -- The uf-workflow plugin records pipeline progress, so `/uf.unleash` resumes from checkpoints.
- **`/uf.finale` plugin tools** cut its token use by about 70%, and finale stages Dewey knowledge artifacts.

### Removed

- **Muti-Mind and Mx F** -- The Product Owner and Manager heroes, the `mutimind` and `mxf` CLIs, and the orchestration engine with its `workflow-*` commands are removed.

### Fixed

- Local review diffs no longer use a stale base ref.

## v0.19.1 — 2026-10-08

### Added

- **`/uf.review-pr` uses Divisor multi-agent fan-out**, with agent counts capped by tier.
- **`/uf.run-pipeline-plan`** -- Orchestrates the plan stage.
- **`uf init --stealth`** -- Scaffolds through `.git/info/exclude` without touching tracked files, so the tooling stays local. `--check` verifies the tree is still clean.

### Fixed

- `uf init` skips plugin activation when `opencode` isn't on `PATH`.

## v0.19.0 — 2026-10-02

### Added

- **Issue threading** -- The originating issue carries through OpenSpec to the PR body.

### Fixed

- Sandbox port forwarding reads `forwardPorts` from `devcontainer.json` correctly, including JSONC comments and string ports.
- Remaining `/review-council` references point to `/uf.review-council`.

## v0.18.0 — 2026-09-18

### Added

- **Progress tracking** in pipeline commands.

### Fixed

- Subagent output no longer passes through context twice.
- Stale command references in skill templates are updated, and old swarm tool names are renamed to Replicator's.

## v0.17.0 — 2026-09-03

### Added

- **Stale command detection** -- `uf init` flags stale command references in a project's root `AGENTS.md`.
- **Concurrency checklist** for the Divisor adversary persona.

### Fixed

- Persistent Podman sandbox sessions start OpenCode in the project directory.

## v0.16.0 — 2026-08-21

### Added

- **`uf.` command namespace** -- Unbound Force slash commands are prefixed `uf.` (`/uf.unleash`, `/uf.finale`, `/uf.review-pr`).
- **council-review-action** -- The Divisor council as a composite GitHub Action. See [Council Review Action](/docs/reference/council-review-action/).
- **`/uf.triage-issue`** and **`/uf.address-feedback`** -- Multi-agent issue triage and PR review-feedback triage.
- **Python convention pack** with doctor checks, and a **CI convention pack** for workflow authoring.
- **`uf setup` on Fedora/RHEL** -- dnf/RPM and binary download fallbacks.
- **`/uf.review-council` posts GitHub reviews** and soft-gates on CI causality.
- **Compression resilience** -- Commands keep their confirmation gates when an agent's context is compressed, and `uf init` scaffolds a DCP configuration with a doctor check.

### Changed

- `uf init` runs sub-tool inits concurrently and embeds a starter constitution that `--force` won't overwrite.
- `uf init` no longer scaffolds `CLAUDE.md` or `.cursorrules` bridge files.

## v0.15.0 — 2026-05-13

### Added

- **DevPod as the sandbox backend** -- DevPod with Podman replaces Eclipse Che / Dev Spaces, and the gateway is wired into persistent workspaces.
- **Sandbox IDE selection** -- `--ide` on `uf sandbox start` and `uf sandbox create` (vscode, openvscode, fleet, jupyternotebook, cursor, or none).
- **Podman and DevPod in `uf setup` and `uf doctor`**.
- **`/uf.finale` confirms** the PR title and body before creating it, and asks for the target when working from a fork.
- **`/review-pr` knows GitHub review state.**
- **Signed releases** -- Release artifacts are signed with Cosign and ship an SBOM.

### Removed

- Mx F is no longer installed by `uf setup` or checked by `uf doctor`.

## v0.14.0 — 2026-05-05

### Fixed

- `uf init` normalizes `skill/` to `skills/` and updates stale managed blocks in bridge files.

## v0.13.0 — 2026-05-06

### Added

- **`uf gateway`** -- An LLM reverse proxy that keeps cloud credentials out of sandbox containers, with Vertex AI translation. See [Gateway](/docs/reference/gateway/).
- **Unified configuration** with layered resolution. See [Configuration](/docs/reference/configuration/).
- **`/review-pr`** -- GitHub PR review with walkthroughs, suggestion blocks and verdict-aligned posting.
- **`/agent-brief`** -- AGENTS.md lifecycle management.
- **`/unleash` on OpenSpec branches.**
- **Sibling repositories in the sandbox** -- The parent directory is mounted for access to sibling repos.

### Fixed

- Gateway Vertex and Bedrock providers no longer fail silently when a token expires.
- A missing region is an actionable error instead of a silent global fallback.

## v0.12.0 — 2026-04-14

### Added

- **Containerized development sessions** -- New `uf sandbox` command group for launching, managing, and extracting changes from containerized OpenCode sessions. Supports Podman (local) and Eclipse Che / Dev Spaces (CDE) backends.
- **Linux cross-platform install** -- RPM packages and Homebrew Formula for Linux installations.
- **Externalized Speckit commands** -- Speckit, OpenSpec, and Gaze init assets are now externalized from embedded assets, enabling independent updates.
- **Workflow phase boundaries** -- Speckit commands now enforce phase boundaries (spec vs. implementation), preventing out-of-phase changes.

### Fixed

- Guardrails added to `/opsx-propose` to prevent phase boundary violations.
- Anthropic Vertex environment variables now forwarded to sandbox containers.
- Google Cloud config directory mounted for Vertex AI auth in sandbox.
