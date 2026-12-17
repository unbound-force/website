---
title: "uf CLI Reference"
description: "Complete command reference for the uf CLI — all command groups, subcommands, and flags for the Unbound Force toolchain."
lead: "The uf CLI is the entry point for the Unbound Force toolchain. It scaffolds projects, installs tools, runs health checks, manages configuration, launches sandboxed sessions, and provides an LLM gateway."
date: 2026-05-02T00:00:00+00:00
draft: false
weight: 10
toc: true
---

> This page reflects `uf` v0.26.0. Run `uf --help` for the latest.

## Overview

```text
uf [command] [flags]
```

The `uf` CLI (alias for `unbound-force`) manages the full Unbound Force toolchain. Each command group handles a distinct concern — from project scaffolding to containerized development sessions.

**Global flags:**

| Flag              | Description          |
| ----------------- | -------------------- |
| `-h`, `--help`    | Help for any command |
| `-v`, `--version` | Print the uf version |

## init

Scaffold the Unbound Force specification framework into the current directory. Creates OpenCode commands and agents, Divisor review personas, convention packs, the starter constitution, and OpenSpec schema files. Also initializes sub-tools when available — including Dewey (knowledge retrieval), Speckit (the full `.specify/` framework, via `specify init`), and OpenSpec. A tool that is already set up shows as "already configured" in the summary.

User-owned files (templates, scripts, agents, config) are skipped if they already exist. Tool-owned files (Speckit commands, OpenSpec schema, convention packs) are updated if their content has changed.

```bash
uf init [flags]
```

| Flag                  | Description                                                                                                                                                               |
| --------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `--divisor`           | Deploy only Divisor review agents and convention packs                                                                                                                    |
| `--force`             | Overwrite all existing files and re-index Dewey workspace (with `--no-embeddings` — embedding generation is deferred)                                                     |
| `--lang <string>`     | Project language for convention pack selection: `go`, `python`, or `typescript` (auto-detected from `go.mod`, `pyproject.toml`, `setup.py`, `package.json`, etc. if omitted) |
| `--overrides`         | Create only the per-developer override stubs and the managed `.gitignore` block. Cannot be combined with `--divisor`, `--force`, `--stealth` or `--check`                    |
| `--stealth`           | Scaffold locally without changing tracked files: scaffolded files are hidden through `.git/info/exclude` instead of `.gitignore`. Local-only; re-run after a fresh clone     |
| `--check`             | With `--stealth`, verify the working tree is still clean without writing any files                                                                                           |

If any sub-tool fails during initialization, `uf init` displays the actual error output from the failing command so you can diagnose the issue directly.

`uf init` also warns about old command names in `.opencode/agents/` and the root `AGENTS.md` without changing them: it never edits the root `AGENTS.md`, and a plain run leaves agent files alone. `uf init --force` resets the agent files uf ships to uf's versions, which clears their old names but discards your edits; agent files uf doesn't ship are never touched. It also keeps runtime dependencies you added to `.opencode/package.json`. Afterwards, run [`/uf.init`](/docs/getting-started/common-workflows/#uf-init-customizations) in OpenCode to apply the customizations that edit other tools' files, such as the Speckit command guardrails. See [the `uf init` lifecycle](/docs/getting-started/common-workflows/#uf-setup-uf-init-lifecycle) for details.

## setup

Install and configure the Unbound Force development toolchain. Detects existing versions, package managers, and platform capabilities, then installs missing tools through the appropriate method. Configures the Swarm plugin in `opencode.json` and scaffolds project files. Idempotent — safe to run multiple times.

```bash
uf setup [flags]
```

| Flag             | Description                                                                                   |
| ---------------- | --------------------------------------------------------------------------------------------- |
| `--dir <string>` | Target directory for setup (default `.`)                                                      |
| `--dry-run`      | Print actions without executing                                                               |
| `--yes`          | Skip confirmation prompts (does **not** auto-confirm third-party curl installers — see below) |

### Install cascade

For each tool, `uf setup` tries install methods in order until one succeeds:

1. **Homebrew** — used when `brew` is available (macOS, or Linux with Linuxbrew)
2. **System package manager** — `dnf` on Fedora/RHEL, `apt` on Debian/Ubuntu (used when Homebrew is absent and the tool has a native package)
3. **Curl installer** — official install scripts from the tool's vendor (Ollama, DevPod). Requires interactive confirmation (see below)
4. **Skip** — prints a download link and continues to the next tool

The cascade is automatic. On macOS with Homebrew, all tools install via `brew`. On Fedora without Homebrew, Podman installs via `dnf`, while Ollama and DevPod use their official curl installers.

### Interactive prompts for third-party installers

When `uf setup` falls back to a curl installer (e.g., `curl -fsSL https://ollama.com/install.sh | sh`), it asks for explicit **y/n confirmation** before running the script. This is a security gate — these scripts execute third-party code that may request elevated privileges.

- **Interactive terminal**: You see a prompt like `Install Ollama via curl installer? [y/N]`
- **Non-interactive mode** (CI pipelines, `--yes` flag): Curl installers are **skipped**, not auto-confirmed. The `--yes` flag confirms package manager installs but deliberately does not confirm third-party script execution. The tool is skipped with a download link instead.

If you want to audit an install script before running it, download and inspect it first:

```bash
curl -fsSL https://ollama.com/install.sh -o install-ollama.sh
less install-ollama.sh
sh install-ollama.sh
```

If a tool installation or configuration step fails, `uf setup` displays the actual error output from the failing command so you can diagnose the issue directly.

### Podman and DevPod installation

Setup includes Podman and DevPod as part of the install cascade:

- **Step 14** — Podman installation (container runtime for sandboxes)
- **Step 15** — DevPod installation (workspace management)
- **Step 16** — DevPod Podman provider configuration

On macOS, both install via Homebrew. On Fedora/RHEL, Podman installs via `dnf` and DevPod uses the official curl installer.

See the [Quick Start](/docs/getting-started/quick-start/) for a walkthrough of `uf setup`.

## doctor

Check for required tools, version managers, scaffolded files, hero availability, Swarm plugin status, MCP server configuration, and agent/skill integrity. When a Python project is detected, additionally checks Python-specific tooling (python3, pytest, formatters, linters, type checkers). Produces a colored terminal report by default, or structured JSON for CI pipelines.

Exit code 0 when all checks pass or only warnings exist. Exit code 1 when any check fails.

```bash
uf doctor [flags]
```

| Flag                | Description                                      |
| ------------------- | ------------------------------------------------ |
| `--dir <string>`    | Target directory to check (default `.`)          |
| `--format <string>` | Output format: `text` or `json` (default `text`) |

### Platform-aware install hints

When doctor detects a missing tool, the suggested install command matches your platform and configured package manager:

- **macOS / Homebrew**: `brew install <formula>`
- **Fedora / RHEL (dnf)**: `dnf install <package>` for tools available in Fedora repos (e.g., Podman)
- **No package manager**: a download URL for manual installation

This means a Fedora user running `uf doctor` sees `dnf install podman` rather than `brew install podman`. The hints reflect what will actually work on your system.

### Podman and DevPod health checks

Doctor includes checks for the containerized development toolchain:

- **Podman runtime health** — verifies Podman is installed and functional (platform-aware: checks Podman machine on macOS, rootless on Linux). Detects Docker-to-Podman shim configuration. Severity: **Fail** (exit code 1 if missing).
- **DevPod version** — verifies DevPod is installed and meets the minimum version requirement (>= 0.5.0). Severity: **Warn** (exit code 0 if missing).
- **DevPod provider configuration** — verifies a DevPod provider is registered and available. Severity: **Warn** (exit code 0 if unconfigured).

## config

Manage the unified `.uf/config.yaml` configuration file.

```bash
uf config [command] [flags]
```

### Subcommands

| Subcommand | Description                                            |
| ---------- | ------------------------------------------------------ |
| `init`     | Create or update `.uf/config.yaml`                     |
| `show`     | Display effective configuration after all layers merge |
| `validate` | Validate config file against known field values        |

### config init

```bash
uf config init [flags]
```

| Flag             | Description                    |
| ---------------- | ------------------------------ |
| `--dir <string>` | Target directory (default `.`) |

### config show

```bash
uf config show [flags]
```

| Flag                | Description                                      |
| ------------------- | ------------------------------------------------ |
| `--dir <string>`    | Target directory (default `.`)                   |
| `--format <string>` | Output format: `text` or `json` (default `text`) |

### config validate

```bash
uf config validate [flags]
```

| Flag                | Description                                      |
| ------------------- | ------------------------------------------------ |
| `--dir <string>`    | Target directory (default `.`)                   |
| `--format <string>` | Output format: `text` or `json` (default `text`) |

## gate

Run the constitution checks for one workflow phase. It is built for headless use: CI pipelines, validation loops, and pre-commit or pre-PR hooks. It runs outside the agent session, where no prompt can bypass it.

```bash
uf gate --phase <phase> [flags]
```

| Flag                | Description                                                         |
| ------------------- | ------------------------------------------------------------------- |
| `--phase <string>`  | Phase to check: `specify`, `plan`, `implement`, `review`, or `pr`   |
| `--dir <string>`    | Project root to check (default `.`)                                 |
| `--format <string>` | Output format: `text` or `json` (default `text`)                    |

What each phase checks:

| Phase       | Passes when                                                  |
| ----------- | ------------------------------------------------------------ |
| `specify`   | A spec artifact exists                                       |
| `plan`      | Spec and plan/design artifacts exist                         |
| `implement` | Spec, plan, and tasks exist, and a coverage strategy is set  |
| `review`    | Every task is checked off and a review marker is present     |
| `pr`        | Code review passed and the branch is not `main`              |

Each check locates the change by parsing the branch name: `opsx/<name>` resolves to `openspec/changes/<name>/`, and `NNN-<name>` resolves to `specs/NNN-<name>/`. `quick/<name>` branches carry no spec artifacts, so their checks always fail. In CI, on a detached HEAD, the branch comes from `GITHUB_HEAD_REF` or `GITHUB_REF_NAME`.

Exit codes are `0` when every check passes, `1` when a check fails or the arguments are invalid, and `2` on an internal error. `--format json` adds provenance metadata: schema version, producer, tool version, timestamp, branch, and commit.

## sandbox

Launch, manage, and extract changes from containerized OpenCode development sessions. Supports Podman (local) and DevPod (persistent workspace) backends.

```bash
uf sandbox [command] [flags]
```

### Subcommands

| Subcommand | Description                                     |
| ---------- | ----------------------------------------------- |
| `init`     | Scaffold `.devcontainer/devcontainer.json`      |
| `create`   | Provision a persistent sandbox workspace        |
| `start`    | Launch or resume a sandbox                      |
| `stop`     | Stop a sandbox (preserves persistent state)     |
| `attach`   | Connect to a running sandbox's TUI              |
| `extract`  | Extract changes from the sandbox as git patches |
| `status`   | Show sandbox workspace status                   |
| `destroy`  | Permanently delete a sandbox workspace          |

Key flags available on sandbox subcommands:

| Flag | Description |
|------|-------------|
| `--ide <string>` | IDE for DevPod to open: `none` (default), `vscode`, `openvscode`, `fleet`, `jupyternotebook`, `cursor` |
| `--backend <string>` | Backend: `auto` (default), `podman`, or `devpod` |

See [Sandbox Reference](/docs/reference/sandbox/) for complete flag tables and mount mode details.

## gateway

Start a local reverse proxy that serves the Anthropic Messages API. The gateway auto-detects the cloud provider from environment variables and injects host-side credentials into upstream requests.

**Supported providers:**

- Anthropic (`ANTHROPIC_API_KEY`)
- Vertex AI (`CLAUDE_CODE_USE_VERTEX=1` + `ANTHROPIC_VERTEX_PROJECT_ID`)
- AWS Bedrock (`CLAUDE_CODE_USE_BEDROCK=1`)

```bash
uf gateway [flags]
```

| Flag                  | Description                                                                       |
| --------------------- | --------------------------------------------------------------------------------- |
| `--detach`            | Run gateway in the background                                                     |
| `--port <int>`        | Port to listen on (default `53147`)                                               |
| `--provider <string>` | Provider override: `anthropic`, `vertex`, or `bedrock` (auto-detected if omitted) |

### Subcommands

| Subcommand | Description            |
| ---------- | ---------------------- |
| `status`   | Show gateway status    |
| `stop`     | Stop a running gateway |

## OpenCode Slash Commands

Slash commands are typed within an [OpenCode](https://opencode.ai/) coding session, not in a terminal. They extend the `uf` toolchain with AI-assisted workflows for code review, project briefing, feedback resolution, and PR repair. Each command is invoked by typing its name (e.g., `/uf.review-pr`) in the OpenCode chat. This section covers those standalone commands. The pipeline commands (`/uf.unleash`, `/uf.finale`, and `/uf.run-pipeline-plan`) and the other workflow commands, such as `/uf.review-council` and `/uf.triage-issue`, are documented in [Common Workflows](/docs/getting-started/common-workflows/).

### /uf.agent-brief

Manage the AGENTS.md lifecycle — create, audit, and improve the project briefing that AI coding agents read at session start. Auto-detects mode based on whether AGENTS.md exists.

```text
/uf.agent-brief [create | audit]
```

| Mode | Trigger | Purpose |
|------|---------|---------|
| **Create** | No AGENTS.md exists, or `create` argument | Analyze project structure, dependencies, CI workflows, and conventions to generate a comprehensive AGENTS.md |
| **Audit** | AGENTS.md exists, or `audit` argument | Score the existing file against a quality rubric, identify gaps, and suggest improvements |

**Create mode** analyzes your project's language files (`go.mod`, `package.json`, etc.), CI workflows, linter configurations, and directory structure to generate an AGENTS.md that covers build commands, project structure, code style guidelines, and behavioral constraints.

**Audit mode** evaluates the existing AGENTS.md against a section taxonomy covering essential sections (project overview, build commands, code style, project structure), context-sensitive sections (CI/CD, testing, behavioral constraints), and advanced sections (convention packs, knowledge retrieval). Produces a score from 1 (Missing) to 5 (Excellent).

### /uf.review-pr

Review a pull request on GitHub with CI causality analysis. Auto-detects the open PR for the current branch, or accepts a PR number as an argument.

```text
/uf.review-pr [PR_NUMBER] [--body-only] [--result <path>]
```

| Argument or flag | Required | Description |
|----------|----------|-------------|
| `PR_NUMBER` | No | PR number to review (e.g., `42`). Auto-detected from current branch if omitted |
| `--body-only` | No | Post every finding, advisories included, as a numbered entry in the review body instead of as inline comments |
| `--result <path>` | No | Write what the run posted (or that it posted nothing) to `<path>` as JSON, on every exit |

**What it does**:

1. Resolves the PR (auto-detect or explicit number)
2. Fetches PR metadata, changed files, and CI check results
3. Classifies each failing CI check as **PR-caused** or **pre-existing** (by comparing against the base branch)
4. Runs local tools only for checks CI did not already cover
5. Performs AI review on the scoped diff — alignment, security, and architecture
6. Posts a structured review with severity-classified findings

**CI causality analysis** distinguishes your regressions from pre-existing failures. A check that fails on both the base branch and your PR is pre-existing — not your fault. A check that passes on the base branch but fails on your PR is a regression.

Unlike `/uf.review-council` (which runs locally before pushing), `/uf.review-pr` operates on an existing GitHub PR and incorporates CI results.

**Re-reviews**: before planning reviewers, `/uf.review-pr` calls the `resolve_review_mode` tool. When you already reviewed an earlier commit of the PR and the push since then is small and contained (at most 200 changed lines, no added, removed, renamed, or copied files, no sensitive paths such as workflows and settings under `.github/`, `AGENTS.md`, the constitution, or convention packs, no CRITICAL finding in the earlier review, and no failing check), it runs a **light check** instead of the full council. The light check verifies that the earlier CRITICAL, HIGH, and unlabeled findings are fixed, reads only the new commits, and can approve. If it finds a new CRITICAL or HIGH problem, it hands over to the full council. Any input the tool cannot read decides the full council.

**Stable finding IDs**: each finding keeps the same `UF-<n>` ID across review rounds, so a re-review can say which earlier findings are fixed. With `--body-only`, each body entry gives the severity, `file:line`, the change wanted and how to check it, and carries a hidden marker with its ID, so a re-review after a body-only review still qualifies for the light check.

**Resolving its own threads**: when a re-review (light check or full council) judges an earlier inline finding fixed, or accepts the author's rebuttal, `/uf.review-pr` resolves that thread. It only resolves threads the earlier review's author opened, and only when you are that author; findings still open keep their threads open. The run ends with `Unresolved threads (all): N` for the whole PR, or `unknown` when the thread state can't be fetched, in which case nothing is resolved.

**Headless runs**: `--result <path>` writes the verdict, the review event, whether it posted, the review ID and URL, the head SHA, the mode, the findings, and the IDs it resolved. Use it when another program runs the review and needs the outcome.

See the [Code Review Tutorial](/docs/getting-started/code-review-tutorial/) for a hands-on walkthrough of both commands in practice.

### /uf.address-feedback

Triage and address PR review feedback with a structured four-phase workflow. Fetches all unresolved review comments from GitHub, classifies each item, presents a triage plan, then executes approved changes as a batch. Code changes are limited to CRITICAL and HIGH findings; MEDIUM and LOW findings are filed as issues or answered.

```text
/uf.address-feedback [PR_NUMBER]
```

| Argument | Required | Description |
|----------|----------|-------------|
| `PR_NUMBER` | No | PR number to address feedback for. Auto-detected from current branch if omitted |

**Four-phase workflow**:

| Phase | Name | Purpose |
|-------|------|---------|
| 1 | **Ingest** | Fetch all unresolved review comments, inline suggestions, and requested changes from the PR |
| 2 | **Assess** | Classify each item against project standards (constitution, convention packs, spec requirements) with evidence |
| 3 | **Triage** | Present each item for a decision. CRITICAL, HIGH, and unlabeled items: Accept, Modify, Reject, or Ask. MEDIUM and LOW items: File issue, Reply, or Ask |
| 4 | **Execute** | Commit the accepted changes, run the pre-flight checks as a hard gate (up to 3 attempts), push, file issues, post replies, and resolve the addressed threads |

**Severity scope**: an item's severity comes from the label the reviewer gave it. An item with no label, such as most human comments, counts as HIGH. MEDIUM and LOW items never change code in this run; their File issue and Reply threads are resolved so they do not start another feedback run. Reject and Ask threads stay open.

**Rebuttals the reviewer later approved**: when you rejected or asked about a finding and the same reviewer approved the PR after your reply, `/uf.address-feedback` points this out and asks whether to resolve that thread. The answer defaults to No. An approval from a different reviewer never counts, and neither does one whose commit is no longer in the PR's history after a rebase or force-push; new commits on top don't cancel it. If that can't be checked, the approval is treated as not given. The run ends with the same `Unresolved threads (all): N` count as `/uf.review-pr`, or `unknown` when the thread state can't be fetched.

**One council per cycle**: `/uf.address-feedback` does not run `/uf.review-council` before pushing. The re-review that follows (`/uf.review-pr`) is the cycle's council, or a light check when the push qualifies.

**Learnings**: Dewey learnings the command stores stay untracked on the PR branch. They reach `main` through a separate `chore/dewey-learnings-*` PR.

The command integrates with the review lifecycle: after `/uf.review-pr` or the council-review-action posts findings, use `/uf.address-feedback` to systematically work through the feedback rather than manually addressing comments one by one. See [A Converging Review and Feedback Cycle](/docs/tutorials/converging-review-cycle/) for a full walkthrough.

### /uf.fix-ci

Diagnose and repair failing CI checks on an open PR. Auto-detects the open PR for the current branch, or accepts a PR number as an argument.

```text
/uf.fix-ci [PR_NUMBER]
```

Each failing check gets exactly one cause from its log evidence: a conflict or stale branch (rebase first), a code failure (fix loop), or a flaky or infra failure (rerun offer). Every rebase, fix, push, and rerun waits for your answer to a question. The command rebases rather than merging the base branch in, and pushes with `--force-with-lease` after a rebase. Fixes must pass `/uf.review-council` before they are pushed, and the fix loop stops after 3 attempts without pushing. It ends by waiting for CI and reporting the result, and it never merges, approves, or closes the PR. See [Fix Failing CI](/docs/getting-started/common-workflows/#fix-failing-ci-fix-ci) for the full flow.

### /uf.rebase-pr

Resolve a merge conflict on an open PR by rebasing its head branch onto the base branch.

```text
/uf.rebase-pr <PR_NUMBER>
```

The PR number is required. The command resolves only the conflicted files, stops rather than guessing at an ambiguous conflict, and pushes the PR's own branch with `--force-with-lease`. For fork PRs it matches remotes to the base and head repositories instead of assuming `origin`. It never merges, approves, or closes the PR. See [Resolve a Conflicted PR](/docs/getting-started/common-workflows/#resolve-a-conflicted-pr-rebase-pr).

## See Also

- [Quick Start](/docs/getting-started/quick-start/) -- Install and verify the toolchain
- [Developer Guide](/docs/getting-started/developer/) -- Daily workflow with the `uf` CLI
- [Common Workflows](/docs/getting-started/common-workflows/) -- End-to-end feature, bug fix, and review flows
- [Code Review Tutorial](/docs/getting-started/code-review-tutorial/) -- Step-by-step walkthrough of the review lifecycle
