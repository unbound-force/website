---
title: "vibe-check"
description: "Reference for vibe-check v0.5.0: coupling, cohesion and dependency-cycle metrics for Go, Python and TypeScript, a CI gate for structural regressions, and the /vibe-check agent command."
lead: "Design-quality metrics for Go, Python and TypeScript: analyze a codebase, compare two snapshots, gate pull requests on structural regressions, and read the results as a health report."
date: 2026-12-20T00:00:00+00:00
draft: false
weight: 10
toc: true
---

This page describes **vibe-check v0.5.0**. The [vibe-check README](https://github.com/zero-dot-force/vibe-check#readme) is the full reference; this page covers what each command does and how the pieces fit together.

vibe-check computes Robert C. Martin's package-coupling metrics (afferent coupling Ca, efferent coupling Ce, instability, abstractness, and distance from the main sequence), plus LCOM4 cohesion and circular-dependency detection. It has four commands:

| Command              | What it does                                                                              |
| -------------------- | ----------------------------------------------------------------------------------------- |
| `vibe-check analyze` | Analyzes a project and writes a ModuleGraph JSON snapshot.                                |
| `vibe-check report`  | Renders a snapshot as a markdown health report.                                           |
| `vibe-check diff`    | Compares a base snapshot with a PR snapshot and gives a verdict. With `--gate`, fails CI. |
| `vibe-check init`    | Installs the agents and `/vibe-check` command, and optionally the CI gate workflow.       |

## Install

**Pre-built binaries.** Each [GitHub release](https://github.com/zero-dot-force/vibe-check/releases) has archives for Linux, macOS and Windows on amd64 and arm64, plus a `checksums.txt` file to verify them. The macOS binaries aren't notarized; if Gatekeeper blocks one, run `xattr -d com.apple.quarantine ./vibe-check`.

**With Go:**

```bash
go install github.com/zero-dot-force/vibe-check/cmd/vibe-check@v0.5.0
```

Run `vibe-check --version` to see the version, commit and build date.

## Analyze a project

```bash
vibe-check analyze [path]
```

`analyze` takes one project directory (default `.`), not a package pattern. It detects the language from the project's markers: `go.mod` for Go, `pyproject.toml`, `setup.py` or `setup.cfg` for Python, and `tsconfig.json` for TypeScript. A project with no markers is classified by counting `.py` against `.ts`/`.tsx` files, and a tie means Go.

It writes the snapshot as JSON to stdout, or to a file with `--output` (`-o`).

| Flag                 | Effect                                                                                             |
| -------------------- | -------------------------------------------------------------------------------------------------- |
| `--max-instability`  | Fail if any module's instability is above this value (0.0–1.0).                                    |
| `--max-distance`     | Fail if any module's distance from the main sequence is above this value (0.0–1.0).                |
| `--max-lcom`         | Fail if any module's LCOM4 is above this value (1 or more).                                        |
| `--max-duplication`  | Fail if any module's duplication percentage is above this value (0–100). Go only.                  |
| `--no-circular-deps` | Treat any circular dependency as a violation.                                                      |
| `--no-provenance`    | Leave out the `provenance` object, so the same input gives byte-identical JSON.                    |
| `--store`            | Add the git commit and branch to `provenance.input`, for [tracking drift](#track-drift-over-time). |
| `--timeout`          | Stop the analysis after this long (for example `2m`). There is no timeout by default.              |
| `--output`, `-o`     | Write the JSON to a file instead of stdout.                                                        |

A metric exactly equal to a threshold passes. Exit codes are `0` for success, `1` when a threshold is exceeded (the JSON is still written, so CI keeps the results), and `2` for a tool failure: a bad flag value, an adapter error, a timeout or an interrupt.

For Go, analysis forces `GOTOOLCHAIN=local` for its internal package loading, so it never downloads the toolchain a target module's `go.mod` asks for. LCOM4 skips generated files (those with a `Code generated ... DO NOT EDIT` header), so regenerating bindings doesn't inflate cohesion numbers.

### Python and TypeScript

Python and TypeScript analysis uses the external [ripwire](https://github.com/redhat-et/ripwire) tool, pinned to **ripwire 0.7.0**. vibe-check checks the version and commit of the `ripwire` on your `PATH` before it does any work, and exits `2` with install guidance if ripwire is missing or is any other version. Go analysis never uses ripwire.

Modules are directories, and some metrics are approximations, so every Python or TypeScript snapshot carries warnings that say what to trust, and its `status` is `partial` whenever a warning is present. One of them, `coupling-floor`, names modules that hold files in a language ripwire resolves almost no imports for (Go, Java, Kotlin, C#, PHP, Swift, Dart and others): their Ca and Ce are lower bounds. Duplication isn't computed for these languages. The README lists every [warning and metric source](https://github.com/zero-dot-force/vibe-check#analyzing-python-and-typescript-projects).

### The snapshot

The JSON uses `schemaVersion` `"1.3"`. Each entry in `modules[]` carries `ca`, `ce`, `instability`, `abstractness`, `distance`, `lcom`, `exportedTypes`, `abstractTypes` and `zone`. Detected cycles are in `cycles`. For Go, each module is one package, even though the schema calls it a `module`.

A top-level `provenance` object records the `producer` (`vibe-check`), its `version`, `generatedAt`, and the `input` path and module path. `--no-provenance` leaves it out; it applies to `analyze`, and to `diff --json` and `init --json`.

## Render a health report

`report` turns a snapshot into a markdown report. It never analyzes code, so the same snapshot always gives the same report.

```bash
vibe-check analyze --output graph.json .
vibe-check report graph.json                  # summary
vibe-check report --mode detailed graph.json  # full report
vibe-check report --json graph.json           # the report model as JSON
```

The **summary** report has a header, a one-line legend of the metrics, a status line ("All Clear" or "Needs Attention") and up to five prioritized recommendations:

```text
# 🏗️ Architectural Health Report

**Provenance**: vibe-check 0.5.0 | 2 packages | 800 lines

📖 Instability = ratio of outgoing to total dependencies (0.0=max stable, 1.0=max unstable) | ...

Needs Attention | 2 packages | Avg Instability: 0.50 | Avg Distance: 0.32 | Max LCOM4: 2 | Cycles: 1

## Prioritized Recommendations

1. 🔴 Break cycle between `pkg/alpha`, `pkg/omega` — circular dependencies prevent independent testing
```

The **detailed** report adds the package metrics table, coupling and cohesion summaries, cycle chains, a duplication table, warnings, and a health scorecard that grades five dimensions from A to F: average distance, maximum LCOM4, cycle count, duplication, and instability spread.

Recommendations come from fixed rules. 🔴 entries fire for LCOM4 of 4 or more, distance of 0.5 or more, any cycle, or duplication of 5% or more. 🟡 entries fire for instability of 0.95 or more or 0.05 or less, more than 20 efferent couplings, or a fully concrete package with more than ten exported types. The [metrics guide](https://github.com/zero-dot-force/vibe-check/blob/main/docs/metrics-guide.md) explains each metric.

`report` exits `0` when no 🔴 or 🟡 recommendation fires and `1` when one does, still writing the report. The grades are advice; the enforcement gate is `diff`.

## Compare snapshots

`diff` compares a base snapshot with a PR snapshot:

```bash
vibe-check analyze --output base.json .   # on the base revision
vibe-check analyze --output pr.json .     # on the PR revision
vibe-check diff base.json pr.json
```

It reports per-module changes in Ca, Ce, instability, abstractness, distance and LCOM4, new and resolved cycles, an entropy direction (`improving`, `stable` or `degrading`), and a verdict:

- **`REQUEST_CHANGES`** if any module's instability rises by 0.15 or more, distance by 0.20 or more, or LCOM4 by 2 or more, or if a new cycle appears.
- **`COMMENT`** for smaller changes, and always when either snapshot is partial.
- **`APPROVE`** when nothing got worse.

`--max-instability-delta`, `--max-distance-delta` and `--max-lcom-delta` can tighten those thresholds but never loosen them; a looser value exits `2`.

Output is a table by default, JSON with `--json`, or a byte-stable markdown report with `--markdown`. The two can't be combined. The markdown format is for display and never changes the verdict or the exit code.

By default `diff` exits `0` whenever both snapshots are valid: the verdict is data. With **`--gate`**, a `REQUEST_CHANGES` verdict exits `1`, so CI can fail the pull request.

## Gate pull requests in CI

vibe-check ships a reusable workflow that runs the gate on any repository's pull requests. It installs a released, checksum-verified vibe-check binary, checks out the PR head and base, analyzes both, runs `diff --gate`, and adds the markdown report to the job summary, even when the gate fails. It needs no secrets and only `contents: read`.

The easiest way to add it is `init --ci`, run from the repository root:

```bash
vibe-check init --ci
```

This writes `.github/workflows/vibe-check-structural-gate.yaml`, pinned twice to the release your binary came from: `uses:` carries the release's commit SHA, and `with: version:` carries its tag. `--vibe-version <tag>` pins a different release (v0.3.0 or later). The file is yours: reruns never overwrite it, even with `--force`, so to upgrade, edit the pins or delete the file and run `init --ci` again. The scaffolded workflow filters on `branches: [main]`; edit that if your default branch has another name.

To write the job yourself:

```yaml
jobs:
  structural-gate:
    if: github.event_name == 'pull_request'
    permissions:
      contents: read
    uses: zero-dot-force/vibe-check/.github/workflows/reusable_structural_gate.yml@<commit-sha>
    with:
      version: v0.5.0
```

Its inputs are `version` (default `latest`), `path` (the module directory, default `.`), `timeout` (default `5m`), `go-version-file` (default `go.mod`, and it must select the same module as `path`), and the three tighten-only `max-*-delta` thresholds. All inputs are strings, so quote numbers like `"0.10"`.

Keep the `if: github.event_name == 'pull_request'` guard if your workflow runs on other events: without a pull request, base and head are the same commit and the gate passes without checking anything. The gate only blocks merges once a repository admin marks its check as required. The README covers [pinning, permissions and the trust model](https://github.com/zero-dot-force/vibe-check#ci-integration).

## Install the agents and `/vibe-check`

```bash
vibe-check init [path]
```

`init` writes these files into the project's `.opencode/` directory:

- **`divisor-entropy`**, a [Divisor](/docs/team/the-divisor/) reviewer that runs `analyze` and `diff` on a change and reviews its structural impact.
- **`vibe-check-reporter`**, the agent behind the `/vibe-check` command.
- **`mx-f-architecture-trend`**, which analyzes trends across stored snapshots.
- The **`/vibe-check`** slash command.

Existing files are skipped unless you pass `--force`. `--json` prints a machine-readable result.

If the project uses Unbound Force's review configuration, `init` also registers `divisor-entropy` as a reviewer. It adds an entry with the `review` capability to `.uf/reviewer-capabilities.yaml` and lists the reviewer in each `advisor` mode list of `.uf/review-matrix.yaml`, without touching other lines. Reruns leave existing entries alone and list them as skipped. When a policy file is missing or has an unexpected shape, `init` reports a **notice** (the `notices` array in `--json` output) and doesn't guess. `--force` never changes registration.

### The `/vibe-check` command

```text
/vibe-check [summary|detailed|trending] [directory]
```

`summary` (the default) and `detailed` run `vibe-check report` on a fresh snapshot, so they show the same markdown as the CLI; the agent adds explanations and remediation advice for anything that needs attention. The directory defaults to `.` and must be a directory, not a pattern like `./internal/...`.

## Track drift over time

```bash
vibe-check analyze --store --output graph.json .
```

`--store` adds `commitSHA` and `branch` to the snapshot's `provenance.input`. `/vibe-check trending` uses these snapshots, stored in [Dewey](/docs/projects/dewey/), once per commit:

- With no stored snapshot, it stores the current one as a baseline and shows a detailed report.
- With one, it compares against it and marks each package's instability, distance and LCOM4 as improving, degrading or stable.
- With two or more, `mx-f-architecture-trend` classifies trends over 7, 30 and 90 days, draws sparklines, and warns about sustained degradation and projected threshold crossings.

Trending needs Dewey's MCP tools. Because an agent renders it, its output isn't byte-stable the way `report` and `diff` are.
