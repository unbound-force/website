---
title: "Gaze"
description: "Test quality analysis via side effect detection — Contract Coverage, Over-Specification, and GazeCRAP. Go-native with multi-language support."
lead: "Test quality analysis via side effect detection — Go-native, with multi-language support via external analyzers."
date: 2026-02-23T00:00:00+00:00
draft: false
weight: 20
toc: true
---

> This page reflects Gaze v2.9.0. Run `gaze --help` for the latest.

## What Gaze Does

Line coverage tells you which lines ran. It does not tell you whether your tests actually verified anything meaningful.

A function can have 90% line coverage and tests that assert on nothing contractually important — logging calls, goroutine lifecycle, internal stdout writes — while leaving the return values, error paths, and state mutations completely unverified. That function is dangerous to change, and traditional coverage metrics will not warn you.

Gaze fixes this by working from first principles:

1. **Detect** every observable side effect a function produces — return values, error returns, mutations, I/O, channel sends, and more.
2. **Classify** each effect as _contractual_ (part of the function's public obligation), _incidental_ (an implementation detail), or _ambiguous_.
3. **Measure** whether your tests actually assert on the contractual effects — and flag the ones they do not.

For Go projects, Gaze requires no annotations, no test framework changes, and no restructuring of your code. It analyzes your existing packages as-is. Other languages are supported through [external analyzers](#external-analyzers).

## Key Metrics

### Contract Coverage

The percentage of a function's contractual side effects that at least one test assertion verifies.

```text
ContractCoverage% = (contractual effects asserted on / total contractual effects) x 100
```

A function with 90% line coverage but 20% contract coverage has tests that run code without checking correctness. Gaze surfaces the specific effects that have no assertion — the exact gaps you need to close.

| Range         | Status  |
| ------------- | ------- |
| 80% or higher | Good    |
| 50-79%        | Warning |
| Below 50%     | Bad     |

### Over-Specification Score

The count and ratio of test assertions that target _incidental_ effects — implementation details that are not part of the function's contract.

```text
OverSpec.Ratio = incidental assertions / total mapped assertions
```

Tests that assert on log output, goroutine lifecycle, or internal stdout will break during refactoring even when the function's actual contract is preserved. Gaze identifies each over-specified assertion and explains why it is fragile.

| Count       | Status  |
| ----------- | ------- |
| 0           | Good    |
| 1-3         | Warning |
| More than 3 | Bad     |

### GazeCRAP

A composite risk score that replaces line coverage with contract coverage in the CRAP (Change Risk Anti-Patterns) formula.

```text
CRAP(m)     = complexity^2 x (1 - lineCoverage/100)^3 + complexity
GazeCRAP(m) = complexity^2 x (1 - contractCoverage)^3 + complexity
```

Functions are placed in a quadrant based on both scores:

|               | Low GazeCRAP       | High GazeCRAP             |
| ------------- | ------------------ | ------------------------- |
| **Low CRAP**  | Safe               | Simple but underspecified |
| **High CRAP** | Complex but tested | **Dangerous**             |

The **Dangerous** quadrant — complex functions whose tests do not verify their contracts — is the highest-priority target for remediation.

**GazeCRAP-CC** is the same formula with cognitive complexity (a SonarSource-style, AST-based measure of how hard a function is to read) in place of cyclomatic complexity. It appears in JSON output as `gaze_crap_cc` per function, and `--max-cognitive-complexity` fails a run when any function's cognitive complexity exceeds N. Go projects get cognitive complexity from Gaze's built-in AST analysis; external analyzers supply it through the optional `cognitive_complexity` protocol method — without that method, GazeCRAP-CC is not computed for that language.

### How Coverage Is Matched

To find a function's line coverage, `gaze crap` looks it up in the coverage data in this order, using each step only when exactly one coverage entry matches:

1. File path, start line, and function name
2. File path and start line
3. File name, start line, and function name
4. File name and start line

If nothing matches, the function gets 0% coverage. That can raise its CRAP score, but it never hides risk. The name check matters for TypeScript and JavaScript code that puts several functions on one line, such as `rows.filter(...).map(...)` callbacks: each one now gets its own coverage. gofmt-formatted Go is unaffected.

## Using Gaze

Gaze integrates with [OpenCode](https://opencode.ai) through the `/gaze` slash command. This is the primary way to use Gaze for test quality analysis.

### Setup

First, install the Gaze binary:

```bash
brew install unbound-force/tap/gaze
```

Or via Go:

```bash
go install github.com/unbound-force/gaze/v2/cmd/gaze@latest
```

Gaze v2 ships as the Go module `github.com/unbound-force/gaze/v2`. Since v2.9.0, installing or building it from source needs Go 1.27.5 or later (v2.8.0 and earlier needed Go 1.25). With `GOTOOLCHAIN=auto`, Go's default, an older `go` downloads and switches to the required toolchain on its own; with `GOTOOLCHAIN=local` pinned below 1.27.5, the install fails. The Homebrew cask installs a prebuilt binary and isn't affected.

The v2 module path is required; the module path without the v2 suffix installs the old v1 line. `@latest` never selects a prerelease; install one by its tag.

Then scaffold the OpenCode integration in your project:

```bash
gaze init
```

This creates 9 files in `.opencode/` that wire up the `/gaze` command, a quality reporting agent, a review persona, and AI-assisted test generation:

| Path                    | Files                                                                   |
| ----------------------- | ----------------------------------------------------------------------- |
| `.opencode/agents/`     | `gaze-reporter.md`, `gaze-test-generator.md`, `divisor-gaze-testing.md` |
| `.opencode/commands/`   | `gaze.md`, `gaze-fix.md`, `speckit.testreview.md`                       |
| `.opencode/references/` | `doc-scoring-model.md`, `example-report.md`                             |
| `.opencode/`            | `dcp.jsonc`                                                             |

Notable scaffolded files:

- **`divisor-gaze-testing.md`** — The test-quality persona for [The Divisor's](/docs/team/the-divisor/) review council. It evaluates test architecture, coverage strategy, assertion depth, and test isolation, and grounds its findings in Gaze's CRAP scores and contract coverage when they are available.
- **`speckit.testreview.md`** — A read-only spec testability analysis command (`/speckit.testreview`). Evaluates whether a spec's requirements are testable before implementation begins — checking that acceptance criteria are specific enough to write tests from.
- **`dcp.jsonc`** — Configuration for [Dynamic Context Pruning](https://github.com/Opencode-DCP/opencode-dynamic-context-pruning) that turns on `compress.protectTags`. The scaffolded commands wrap their guardrails, checklists and mandatory gates in `<protect>` tags, and this setting keeps those sections when DCP compresses the context instead of pruning them.

**Gaze owns all nine files.** Running `gaze init` again rewrites any file whose content has changed and reports it as `updated:`, so you never need `--force` to pick up a new version, and local edits to these files are overwritten. To keep a customized `/gaze` command, save it as `.opencode/commands/gaze-local.md`: OpenCode runs it as a command of the same name, and Gaze never writes that path, even with `--force`. There is no such escape hatch for the three agents: a customized persona has to be reapplied after each `gaze init`, or saved under a different file name as an agent of your own.

**Review council registration.** In a project that already has a `.uf/` directory, `gaze init` also registers `divisor-gaze-testing` in `.uf/reviewer-capabilities.yaml` and swaps it in for the generic `divisor-testing` advisor in the `code`, `spec`, `triage`, and `feedback` lists of `.uf/review-matrix.yaml`. The merge keeps comments and is safe to repeat. Without `.uf/`, Gaze prints a notice and creates no `.uf` files. It also removes a legacy `.opencode/agents/reviewer-testing.md` that it scaffolded itself. That file is not one of the nine, so a hand-edited copy is left alone.

### The `/gaze` Command

Inside OpenCode, use `/gaze` to get AI-assisted quality reports:

```text
/gaze                           # Full report for entire module
/gaze crap ./internal/store     # CRAP scores only
/gaze quality ./pkg/api         # Contract Coverage metrics only
```

### CLI Usage

Gaze can also be run directly from the command line:

```bash
gaze report ./... --ai=opencode                           # Report with an AI summary
gaze report ./... --format=markdown                       # Deterministic report, no AI
gaze report ./... --format=markdown --sections=crap,quality
gaze crap ./... --format=html > crap.html                 # Self-contained HTML
```

`gaze report` has four output formats:

| Format           | AI adapter | What you get                                                                                                                 |
| ---------------- | ---------- | ---------------------------------------------------------------------------------------------------------------------------- |
| `text` (default) | Required   | Gaze renders the report; the AI adapter writes only the summary and recommendations.                                         |
| `markdown`       | Not used   | The same report with no AI text. Identical data always produces an identical report, so it needs no secret to run in CI.     |
| `json`           | Not used   | The raw analysis payload.                                                                                                    |
| `html`           | Not used   | A self-contained page with inline CSS and no scripts, fonts or network requests. It also renders with JavaScript turned off. |

`--ai` takes `claude`, `gemini`, `ollama` (which also needs `--model`), or `opencode`. In text mode the AI's answer is checked: the summary must be 1–1,200 characters with 1–5 recommendations of at most 400 characters each, and an answer that fails the check fails the run. `--sections` (default `crap,quality,classification,health`) picks which analyses run and appear: `crap` gives the CRAP and GazeCRAP scores, `quality` the contract coverage and over-specification results, `classification` the counts of contractual, ambiguous and incidental side effects, and `health` the graded scorecard and recommendations shown under [Overall Health Assessment](#overall-health-assessment), which runs the CRAP, quality and documentation scans it grades even when their own sections are left out.

`--format=html` also works on `gaze analyze`, `gaze quality`, and `gaze crap`. The `crap` page includes the baseline comparison when a baseline is loaded, and any metric that wasn't computed shows as "unavailable" rather than 0.

### CLI Flags

| Flag                         | Commands                               | Description                                                                                                                                                                                                                                                                                                             |
| ---------------------------- | -------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `--include-unexported`       | `analyze`, `quality`                   | Include unexported functions in the analysis. Auto-detected per-package for `package main` (see note below).                                                                                                                                                                                                            |
| `--format`                   | `analyze`, `quality`, `crap`, `report` | `text` (default), `json` or `html`; `report` also takes `markdown`. See [CLI Usage](#cli-usage).                                                                                                                                                                                                                        |
| `--sections`                 | `report`                               | Which analyses to run and render: any of `crap`, `quality`, `classification`, `health` (default: all four).                                                                                                                                                                                                             |
| `--ai-mapper <backend>`      | `quality`, `crap`                      | AI fallback for assertion mapping: `claude`, `gemini`, `ollama` or `opencode`. Unmapped assertions are sent to the AI for semantic matching. `--ai-mapper-model` names the model and is required for `ollama`.                                                                                                          |
| `--max-gaze-crapload`        | `crap`, `report`                       | Fail if more than N functions exceed the GazeCRAP threshold. Similar to `--max-crapload` but uses contract coverage instead of line coverage.                                                                                                                                                                           |
| `--max-cognitive-complexity` | `analyze`, `crap`                      | Fail if any function's cognitive complexity exceeds N (0, the default, means no limit).                                                                                                                                                                                                                                 |
| `--gate-on-change <ref>`     | `crap`                                 | Check only the functions changed since a git ref (`origin/main`, `HEAD~3`) or in the index (`staged`) against `--crap-threshold` (default 15), plus GazeCRAP when contract coverage is available. Exits 1 on a violation, apart from other gates. Needs `git` on PATH; not available with `--analyzer` or `--language`. |
| `--baseline-root <dir>`      | `crap`                                 | The module root an old baseline was generated under. See [Stale baseline](/docs/tutorials/gaze-crap-baseline-ci/#paths-from-another-checkout).                                                                                                                                                                          |
| `--coverprofile`             | `crap`, `report`                       | Pass a pre-generated `go test -coverprofile` to skip Gaze's internal test run. See the [Tester guide](/docs/getting-started/tester/) for the `report` CI pattern and the [CRAP-baseline CI tutorial](/docs/tutorials/gaze-crap-baseline-ci/) for `crap`.                                                                |
| `--analyzer <binary>`        | `crap`, `quality`, `report`, `docscan` | Specify an external analyzer binary implementing the JSON-RPC 2.0 protocol. See [External Analyzers](#external-analyzers).                                                                                                                                                                                              |
| `--language <lang>`          | `crap`, `quality`, `report`, `docscan` | Analyze with the external analyzer for this language (e.g., `python`), found through `.gaze.yaml` or `PATH`. `--language` alone is enough to switch to an external analyzer.                                                                                                                                            |
| `--test-short`               | `crap`, `report`, `self-check`         | Pass `-short` to `go test` during Gaze's internal coverage run. By default, Gaze now runs the full test suite.                                                                                                                                                                                                          |

**`--include-unexported` auto-detection**: When analyzing multiple packages, each package is checked individually for `package main`. CLI entry points are included automatically without needing this flag.

Gaze's own [CLI reference](https://github.com/unbound-force/gaze/tree/main/docs/reference/cli) lists every flag for every command.

### Gaze in CI

`gaze init --ci` adds a starter workflow, `.github/workflows/gaze-ai-report.yml`, alongside the `.opencode/` files. It has two jobs: one runs your tests and uploads coverage, and the other calls Gaze's reusable `reusable_gaze_ai_report.yml` workflow to write the report. The caller it writes depends on the project marker at the repository root:

- **Go** (`go.mod`): `setup-go` with the version from the `go` directive (falling back to 1.27 with a warning), then `go test -coverprofile`.
- **Node** (`package.json`): Node 24 with the TypeScript analyzer. The test step matches your runner: `npm test -- --coverage` for vitest or jest, `bun test --coverage --coverage-reporter=lcov` when the project uses Bun, or `node --test --experimental-test-coverage` with an lcov reporter for `node:test`. Coverage is staged under `$RUNNER_TEMP` before upload, because `actions/upload-artifact` skips dot-prefixed paths. If your workflow came from v2.7.0, regenerate it with `gaze init --ci --force`.
- **Python** (`pyproject.toml`): Python 3.12 with `pytest --cov` and the Python analyzer.

With no marker, Gaze skips the CI workflow with a warning and still writes the `.opencode/` files.

The workflow is yours: later `gaze init --ci` runs leave it alone, and only `--force` regenerates it. Its thresholds (`max-crapload`, `max-gaze-crapload`, `min-contract-coverage`) start commented out, so it only reports until you choose values. The `uses:` reference is pinned to the release tag of the Gaze that wrote it; `--gaze-version` sets a different tag. Gaze refuses a pin below v2.3.0 for Go or v2.7.0 for Node and Python (the first releases whose reusable workflow has the inputs that caller passes), or a development build, before writing anything. In practice, pin v2.7.1 or later for every language: on earlier tags, a threshold input you leave unset arrives as `0` and is enforced, so the first run can fail. If your policy pins reusable workflows by commit, as the Unbound Force repos do, replace the tag with its 40-character commit SHA; the generated workflow says so in a comment.

The reusable workflow takes the coverage artifact and an optional `opencode-config` secret holding your full opencode configuration. For other languages, it also takes `analyzer`, `language`, `packages`, `setup`, `node-version` and `python-version`. A threshold input left at its default of `-1` is report-only; `0` is a live threshold. If you'd rather not use an AI secret at all, run `gaze report --format=markdown` in your own workflow instead.

The reusable workflow installs Gaze by compiling the release you pin, so from v2.9.0 that install needs Go 1.27.5. Its `go-version` input now defaults to `1.27`; a lower value still works under `GOTOOLCHAIN=auto`, which forwards to 1.27.5, but fails if the runner pins `GOTOOLCHAIN=local`.

When Gaze shows an AI adapter's error output, it replaces the values of environment variables whose names contain `KEY`, `TOKEN`, `SECRET` or `CONFIG_CONTENT` with `[REDACTED:<VAR>]`, along with any other inherited value of 32 bytes or more. GitHub masks a secret in logs only where its exact value appears, so it masks the whole `opencode-config` value but not the API key inside it when the key shows up by itself. Also store the bare API key as its own secret (for example `OPENCODE_API_KEY`) so the key is masked too.

Gaze's [CI integration guide](https://github.com/unbound-force/gaze/blob/main/docs/guides/ci-integration.md) covers the workflow inputs and examples in full.

### External Analyzers

Gaze supports languages beyond Go through the external analyzer protocol. Any tool that implements the [JSON-RPC 2.0 analyzer protocol](https://github.com/unbound-force/gaze/blob/main/docs/protocol.md) can provide side effect data to Gaze, enabling the same Contract Coverage and CRAP metrics for non-Go codebases.

Gaze discovers external analyzers through a three-tier mechanism:

1. **CLI flag** — `--analyzer <binary>` on `gaze crap`, `gaze quality`, `gaze report`, or `gaze docscan`
2. **Configuration** — the `analyzers` section in `.gaze.yaml` maps language names to analyzer binaries
3. **PATH convention** — binaries named `gaze-analyzer-<lang>` (e.g., `gaze-analyzer-python`) are discovered automatically

`--language <lang>` on its own also switches to an external analyzer, found through `.gaze.yaml` or `PATH` with the working directory as the module root (for example `gaze report --language python ./src`). If none is found, Gaze stops with `no analyzer found for language "<lang>"`. Gaze also supports a streaming mode for large codebases; see [the protocol documentation](https://github.com/unbound-force/gaze/blob/main/docs/protocol.md) for details. The protocol is at version 1.3.0.

With an external analyzer:

- **Quality** comes from the analyzer's optional `test_mapping` method. If the analyzer doesn't provide it, the report says quality analysis is unavailable rather than inventing numbers.
- **Test functions are left out of CRAP scoring**, using the test files the analyzer reports. A test function with no target effects is marked `no_contract_expected` with a `reason` in its `contract_coverage`, and is left out of the average contract coverage.
- **Each coverage gap names its owner.** One test can map to several functions, so text and HTML gap lines are prefixed with the function that owns the gap (for example `[(*Store).Save]`), and JSON carries the owners in `gap_targets`, index-parallel to `gaps`. Output is byte-identical across runs on the same input.
- **`gaze docscan`** adds an `api_coverage` object (documented and undocumented symbols, stale references, code block issues) next to its `documents` list. This needs the analyzer's optional `doc_coverage` method.

**Documentation annotations.** For effects an external analyzer reports as ambiguous, your docs can say which are contractual. Write `<!-- gaze:contractual ContainerMutation -->` in a Markdown file, or a `> [!gaze-contract]` callout listing ``> - `TypeName` — contractual|incidental``. For per-function precision, add a sidecar at `.uf/gaze/contracts.yaml` with `version: 1` and a list of `contracts` (package, function, side effect type, label). The sidecar wins over annotations, and root-level docs win over nested ones. This is opt-in and applies only to external analyzers. Gaze's [doc annotations guide](https://github.com/unbound-force/gaze/blob/main/docs/guides/doc-annotations.md) has the full grammar.

Two analyzers from [Zero Dot Force](/docs/zero-dot-force/), Unbound Force's junior hero team, implement this protocol today:

- **[reading-stone](https://github.com/zero-dot-force/reading-stone)** — TypeScript analyzer, on npm as `reading-stone`
- **[snake-eyes](https://github.com/zero-dot-force/snake-eyes)** — Python analyzer, on PyPI as `snake-eyes-analyzer`

### The `/gaze fix` Command

The `/gaze fix` command provides AI-assisted test generation to close coverage gaps. It reads quality data — contract coverage gaps and fix strategy labels — and generates Go test functions using the `gaze-test-generator` agent.

```text
/gaze fix                       # Fix coverage gaps for the module
```

The command is scaffolded by `gaze init` (as `.opencode/commands/gaze-fix.md`) and works alongside the `/gaze` report command. Use `/gaze` to identify gaps, then `/gaze fix` to generate tests that close them.

### Fix Strategy Labels

Each function in a Gaze report carries a remediation label that tells you _how_ to improve it. These labels appear in both text and JSON output:

| Label                | Meaning                                             |
| -------------------- | --------------------------------------------------- |
| `add_tests`          | Function has no tests — write tests                 |
| `add_assertions`     | Tests exist but don't assert on contractual effects |
| `decompose`          | Function is too complex — split it                  |
| `decompose_and_test` | Both too complex and undertested                    |

The `/gaze fix` command uses these labels to determine the appropriate test generation strategy for each function.

## Sample Output

Here is what a full Gaze report looks like on a real Go project — [gcal-organizer](https://github.com/jflowers/gcal-organizer). This sample was generated with an earlier version of Gaze; current output may include additional metrics and formatting improvements.

### Overall Health Assessment

| Dimension         | Grade | Details                                        |
| ----------------- | ----- | ---------------------------------------------- |
| CRAPload          | 🔴 D  | 40/137 functions (29.2%) above threshold       |
| GazeCRAPload      | 🟢 A- | 5/17 analyzed functions above threshold        |
| Avg Line Coverage | 🔴 D  | 26.2% — 101 of 137 functions have 0% coverage  |
| Contract Coverage | 🟡 C  | 52.9% avg across 17 quality-analyzed functions |
| Complexity        | 🟢 B+ | Average 4.9, but 40 functions exceed threshold |

### Top 5 Worst CRAP Scores

| Function                         |  CRAP | Complexity | Coverage | File                                   |
| -------------------------------- | ----: | ---------: | -------: | -------------------------------------- |
| (\*Service).CreateDecisionsTab   | 650.0 |         25 |     0.0% | internal/docs/service.go:460           |
| runBrowserScript                 | 342.0 |         18 |     0.0% | cmd/gcal-organizer/assign_tasks.go:237 |
| loadDotEnv                       | 240.0 |         15 |     0.0% | cmd/gcal-organizer/main.go:382         |
| (\*Service).ListMeetingDocuments | 210.0 |         14 |     0.0% | internal/drive/service.go:113          |
| (\*Organizer).printSummary       | 156.0 |         12 |     0.0% | internal/organizer/organizer.go:227    |

For a section-by-section walkthrough of the full report — including GazeCRAP quadrants, quality analysis, classification, and prioritized recommendations — see [Gaze in Practice](/blog/gaze-in-practice/).

## Architecture

Gaze is structured as a set of focused packages:

| Package    | Purpose                                                           |
| ---------- | ----------------------------------------------------------------- |
| `analysis` | Side effect detection engine — the core analysis orchestrator     |
| `taxonomy` | Side effect type system with stable IDs and tier classification   |
| `classify` | Contractual classification engine                                 |
| `config`   | Configuration file handling (`.gaze.yaml`)                        |
| `loader`   | Go package loading wrapper                                        |
| `report`   | JSON and text output formatters                                   |
| `crap`     | CRAP score computation and reporting                              |
| `quality`  | Test quality assessment — contract coverage and assertion mapping |
| `docscan`  | Documentation file scanner for enhanced classification            |
| `aireport` | AI CLI adapter integration for `gaze report` AI pipeline          |
| `scaffold` | OpenCode file scaffolding for `/gaze` command setup               |
| `protocol` | JSON-RPC 2.0 external analyzer protocol implementation            |
| `provider` | Analyzer provider abstraction and discovery logic                 |
| `adapter`  | Language-specific adapter wiring for external analyzers           |
| `cliutil`  | Shared CLI utilities and flag handling                            |

The analysis engine detects side effects across three implemented tiers (P0, P1, P2), covering the most common and impactful effect types — from return values and error returns through mutations, I/O, channel operations, and more.

### Universal Side Effect Types

With the external analyzer protocol, Gaze's taxonomy has expanded to dozens of types including 10 universal types that apply across languages:

- **P0**: `ErrorSignal` — language-agnostic error signaling (exceptions, error returns, panics)
- **P1**: `GeneratorYield`, `ContainerMutation`, `StreamOutput` — iterator/generator effects, collection mutations, stream writes
- **P2**: `AsyncGeneratorYield`, `MetaprogrammingMutation`, `DescriptorEffect`, `ResourceManagement`, `ImportSideEffect`, `MonkeyPatch` — async generators, metaprogramming, descriptors, resource lifecycle, import effects, runtime patching

Each side effect can carry a `Detail` metadata field (`map[string]any`) for language-specific context that external analyzers can populate.

For the complete type reference, see the [protocol documentation](https://github.com/unbound-force/gaze/blob/main/docs/protocol.md).

### Analysis Engine Details

These details are primarily relevant for understanding Gaze's output and accuracy characteristics:

- **SSA degradation diagnostics.** When SSA (Static Single Assignment) construction fails for a package (e.g., due to upstream toolchain issues), Gaze degrades gracefully instead of failing. Contract coverage is unavailable for that package, and its other metrics come from AST-only analysis with reduced accuracy. Since v2.9.0, each degraded package comes with its cause:
  - stderr prints `warning: SSA degraded for <package>: <cause>, contract coverage unavailable`, and the text, markdown and HTML reports list each one as `<package>: <cause>`.
  - JSON adds `ssa_degraded_details`, a list of `{"package", "cause"}` entries in the same order as the existing `ssa_degraded_packages`. It appears in the `summary` of `gaze crap --format=json` and in the CRAP and quality summaries of `gaze report --format=json`. Each cause is the error's first line, with control characters removed, module paths made relative and length capped at 200 characters.
  - When every analyzed package degraded, JSON also sets `ssa_all_degraded: true`, and each report format opens with a notice that contract coverage and GazeCRAP are unavailable because of a tooling limitation, not a coverage gap.
  - Both fields are left out when nothing degraded, so a healthy run's JSON doesn't change. External analyzer runs never set them.
- **Every package degraded?** The usual cause is a `go` on `PATH` older than your module's `go` directive. Gaze asks that binary for the standard library directly, bypassing `GOTOOLCHAIN` forwarding, so the standard library is type-checked at the older version and SSA fails everywhere. Put the toolchain that matches your `go` directive first on `PATH`, and unset any stale `GOROOT`; the cause in each warning names the mismatch.
- **AST mutation fallback.** When SSA analysis fails, Gaze falls back to AST-based mutation detection for side effect identification. This is transparent to users but may affect accuracy for complex data flow patterns. The degradation is surfaced via the SSA diagnostics above.
- **`no_test_coverage` classification.** Contract coverage distinguishes between functions that have side effects but no test coverage (`no_test_coverage`) and functions that have no detectable effects. This separation ensures the fix strategy labels recommend "write tests" rather than "add assertions" for completely untested functions.
- **Constructor naming signal.** Functions with `New` or `NewXxx` naming prefixes receive a classification signal that biases toward constructor patterns, improving contractual classification accuracy for factory functions.
- **Reduced GoDoc signal.** GoDoc keywords contribute a reduced signal (+5) to non-matching effect types, preventing documentation-derived classification from overwhelming mechanical signals.
- **Container unwrap mapping.** Assertion mapping handles field access and transformation chains (e.g., JSON unmarshal followed by field access followed by type assertion) at confidence 55, improving mapping accuracy for assertions that verify deeply nested return values.

## Current Limitations

Gaze is actively developed. The current scope has known boundaries:

- **Direct function body only.** Gaze analyzes the immediate function body. Transitive side effects (effects produced by called functions) are not supported yet.
- **P3-P4 side effects not yet detected (Go analysis).** P0 through P2 are fully implemented — covering return values, error returns, mutations, I/O, channel operations, file system operations, database writes, goroutine spawns, panics, and context cancellation. P3-P4 side effects (stdout/stderr, environment mutations, mutex operations, reflection, unsafe) are not yet detected in Go analysis. External analyzers define their own detection scope.
- **Assertion mapping accuracy is ~84.7%** (83/98 mapped assertions, ratchet floor 84.0%). The target is 90%. Accuracy is primarily limited by helper function assertions and testify field-access patterns (tracked as [GitHub Issue #6](https://github.com/unbound-force/gaze/issues/6)).
- **No CGo or unsafe analysis.** Functions using `cgo` or `unsafe.Pointer` are not analyzed for their specific side effects.
- **No transitive multi-module analysis.** All four commands (`analyze`, `quality`, `crap`, `report`) accept multiple package patterns including `./...` wildcards, but analysis is scoped to the current module. Cross-module dependency analysis is not supported yet.

## Migration Notes

### Upgrading to Gaze v2

- **Module path.** Install from `github.com/unbound-force/gaze/v2/cmd/gaze`. Homebrew is unchanged.
- **`gaze docscan` output** is now an object, `{"documents": [...], "api_coverage": ...}`, instead of a bare array. `api_coverage` is `null` unless `--analyzer` or `--language` is set.
- **Protocol version 1.3.0** adds the optional `cognitive_complexity`, `doc_coverage`, and `exclude` methods. Analyzers that don't implement them still work.
- **Scaffolded files.** `gaze init` now writes `.opencode/commands/` (not `command/`), replaces `reviewer-testing.md` with `divisor-gaze-testing.md`, and adds `dcp.jsonc`. See [Setup](#setup).
- **Old baselines** saved with absolute paths (v1.9.x and earlier) are reconciled automatically when the checkout hasn't moved; see [Stale baseline](/docs/tutorials/gaze-crap-baseline-ci/#paths-from-another-checkout).

### Upgrading to Gaze v1.7.0

The following breaking changes in v1.7.0 may affect older workflows.

#### JSON Output Changes

- The `go_version` field in all JSON output has been renamed to `language_version`. Update any scripts or CI pipelines that parse this field.
- A new `language` field has been added to JSON output (e.g., `"language": "go"`).
- Language-neutral `SideEffectType` aliases have been added (e.g., `AsyncTaskSpawn`, `AsyncMessageSend`, `BarrierOp`, `PanicRecovery`, `FFICall`). These are equivalent to existing Go-specific types but use language-agnostic names. See the [protocol documentation](https://github.com/unbound-force/gaze/blob/main/docs/protocol.md) for the full list.

#### Protocol Version Bump

- The external analyzer protocol version has been bumped to **v1.1.0**. Existing analyzers implementing v1.0.0 remain compatible; the bump reflects new optional fields (`language`, `Detail` metadata) that v1.0.0 analyzers can safely ignore.

#### Coverage Behavior Change

- Gaze no longer passes `-short` to `go test` during internal coverage runs. Coverage now reflects the full test suite by default.
- Use `--test-short` to restore the previous behavior if your test suite has expensive integration tests you want to skip during coverage collection.
- The `GAZE_COVERAGE_RUN=1` environment variable is set during Gaze's internal test runs, allowing tests to detect when they are running under Gaze coverage.
- **CRAP scores may change after upgrade.** Because coverage now includes the full test suite, functions that were previously measured with `-short` coverage will have different coverage numbers — and therefore different CRAP and GazeCRAP scores.

## Learn More

- [GitHub Repository](https://github.com/unbound-force/gaze) — source code, issues, and releases
- [Why Contract Coverage?](/blog/why-contract-coverage/) — a deeper look at why line coverage is not enough and how contract coverage changes the way you think about test quality
