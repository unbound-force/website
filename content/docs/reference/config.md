---
title: "Configuration"
description: "Every uf configuration file in .uf/: config.yaml with layered loading and 6 sections, the review council's review-matrix.yaml and reviewer-capabilities.yaml, and the delegation model-matrix.yaml, with their gitignored overrides."
lead: "uf reads its configuration from files in .uf/. The uf config command group manages .uf/config.yaml, which controls setup, scaffolding, embedding, sandbox, gateway, and doctor behavior. The review council and delegated commands read their own files, covered in the later sections."
date: 2026-05-02T00:00:00+00:00
draft: false
weight: 20
toc: true
---

> This page reflects `uf` v0.26.0. Run `uf --help` for the latest.

## Overview

The `uf` CLI uses a unified configuration system. All settings live in `.uf/config.yaml` at the repository root. The file is optional — when absent, compiled defaults apply with no error. You never need to create this file manually; `uf config init` generates it with all values commented out so you can see what's available and uncomment what you want to change.

## Commands

### config init

Create or update `.uf/config.yaml`. Generates a fully-commented template showing all available settings with their defaults. Existing files are updated with new sections while preserving your customizations. Since v0.25.0 it also removes the retired `workflow` section. Whenever it changes an existing file, by adding or removing sections, it first saves the previous version as `.uf/config.yaml.bak`.

```bash
uf config init              # current directory
uf config init --dir ./myproject
```

| Flag             | Description                    |
| ---------------- | ------------------------------ |
| `--dir <string>` | Target directory (default `.`) |

### config show

Display the effective configuration after all layers merge. Shows the final resolved values — useful for debugging which layer a setting came from.

```bash
uf config show              # human-readable text
uf config show --format json  # machine-parseable JSON
```

| Flag                | Description                                      |
| ------------------- | ------------------------------------------------ |
| `--dir <string>`    | Target directory (default `.`)                   |
| `--format <string>` | Output format: `text` or `json` (default `text`) |

### config validate

Validate the config file against known field values. Reports invalid keys, unknown sections, and type mismatches. A `workflow:` section left over from releases before v0.25.0 is reported as a warning (a `warnings` array with `--format json`) and doesn't fail validation. The section has done nothing since v0.20.0; `uf config init` removes it from an existing file, keeping a backup in `.uf/config.yaml.bak`.

```bash
uf config validate
uf config validate --format json
```

| Flag                | Description                                      |
| ------------------- | ------------------------------------------------ |
| `--dir <string>`    | Target directory (default `.`)                   |
| `--format <string>` | Output format: `text` or `json` (default `text`) |

## Layered Loading

Configuration is resolved through 5 layers. Each layer overrides the one below it:

```text
CLI flags           ← highest priority (always wins)
Environment vars    ← override config files
Repo config         ← .uf/config.yaml in the project
User config         ← ~/.config/uf/config.yaml (per-user defaults)
Compiled defaults   ← lowest priority (built into the binary)
```

**Repo config** (`.uf/config.yaml`) is for project-specific settings shared across the team via version control. **User config** (`~/.config/uf/config.yaml`) is for personal defaults that apply across all projects — like your preferred package manager or a custom embedding host.

Missing config files are not an error. If neither file exists, compiled defaults apply for all settings.

### Environment Variable Overrides

Every config field can be overridden with an environment variable. The naming convention is `UF_` + section + `_` + field in uppercase:

| Environment Variable       | Config Field            |
| -------------------------- | ----------------------- |
| `UF_SETUP_PACKAGE_MANAGER` | `setup.package_manager` |
| `UF_SCAFFOLD_LANGUAGE`     | `scaffold.language`     |
| `UF_EMBEDDING_MODEL`       | `embedding.model`       |
| `UF_EMBEDDING_DIMENSIONS`  | `embedding.dimensions`  |
| `UF_SANDBOX_RUNTIME`       | `sandbox.runtime`       |
| `UF_SANDBOX_IMAGE`         | `sandbox.image`         |
| `UF_SANDBOX_IDE`           | `sandbox.ide`           |
| `UF_GATEWAY_PORT`          | `gateway.port`          |
| `UF_GATEWAY_PROVIDER`      | `gateway.provider`      |

### Precedence Example

If your user config sets `gateway.port: 8080` and your repo config sets `gateway.port: 9090`, the repo config wins (it's higher priority). If you then run `uf gateway --port 3000`, the CLI flag wins over both.

## Configuration Sections

The config file has 6 sections. Each controls a specific part of the `uf` toolchain:

| Section       | Purpose                                      | Key Settings                                                                                       |
| ------------- | -------------------------------------------- | -------------------------------------------------------------------------------------------------- |
| **setup**     | Controls how `uf setup` installs tools       | `package_manager` (auto, brew, dnf, apt), `skip` (tools to skip)                                   |
| **scaffold**  | Controls what `uf init` deploys              | `language` (auto-detected from go.mod, pyproject.toml, package.json, etc.)                         |
| **embedding** | Embedding model for Dewey semantic search    | `model` (default: granite-embedding:30m), `dimensions` (default: 256)                              |
| **sandbox**   | Controls `uf sandbox` containerized sessions | `runtime` (auto, podman, docker), `image`, `ide` (none, vscode, cursor, etc.), `resources.memory`  |
| **gateway**   | Controls `uf gateway` LLM reverse proxy      | `port` (default: 53147), `provider` (auto, anthropic, vertex, bedrock)                             |
| **doctor**    | Controls `uf doctor` health checks           | `skip` (checks to skip), `tools` (custom tool paths)                                               |

## Common Customizations

### Set the package manager (Fedora/RHEL)

```yaml
setup:
  package_manager: dnf
```

By default, `uf setup` auto-detects your package manager (Homebrew on macOS, apt on Debian/Ubuntu, dnf on Fedora/RHEL). Setting `dnf` explicitly ensures all tools install through dnf where native packages exist, with curl installer fallbacks for tools without dnf packages (Ollama, DevPod). See the [CLI reference](/docs/reference/uf-cli-reference/#install-cascade) for the full install cascade.

### Change the embedding model

```yaml
embedding:
  model: nomic-embed-text
  dimensions: 768
```

The default model (`granite-embedding:30m`) is optimized for low-resource machines. If you have more VRAM or need higher-quality embeddings, switch to a larger model and update dimensions to match.

### Change the gateway port

```yaml
gateway:
  port: 9090
```

The default port (53147) avoids conflicts with common services. Change it if you have a port conflict or prefer a standard port.

### Open an IDE with sandbox sessions

```yaml
sandbox:
  ide: vscode
```

By default, `uf sandbox start` creates the workspace without opening an IDE (`none`). Set `ide` to have DevPod automatically open your preferred editor after workspace creation. Valid values: `none`, `vscode`, `openvscode`, `fleet`, `jupyternotebook`, `cursor`.

### Skip tools during setup

```yaml
setup:
  skip:
    - gaze
```

Skip tools you don't need. This speeds up `uf setup` and avoids installing dependencies for tools you won't use.

## Review Council Configuration {#review-council-configuration}

The [review council](/docs/getting-started/common-workflows/#code-review), the panel of Divisor personas (reviewer agents named `divisor-*`) that `/uf.review-council` dispatches, isn't configured in `.uf/config.yaml`. It reads three files of its own in `.uf/`, each checked against a JSON Schema when it loads, so a bad value stops the review instead of quietly changing who reviews. All three are optional, and a missing file falls back to the built-in defaults.

| File | Purpose | Owner |
| --- | --- | --- |
| `.uf/review-matrix.yaml` | Model profiles, which reviewers run in each mode and on which profile, and limits | Team, tracked |
| `.uf/review-matrix.override.yaml` | Your own model and variant for each profile | You, gitignored |
| `.uf/reviewer-capabilities.yaml` | Whether each Divisor persona reviews, and the change categories it covers | Team, tracked |

### The Review Matrix

`uf init` seeds this starter matrix. Your copy is yours to edit, so a repository's file can differ: uf's own, for example, lists `divisor-gaze-testing` where the seed lists `divisor-testing`.

```yaml
version: 3
profiles:            # model slots; a profile with no model uses the session's model
  lightweight: {}
  standard: {}
  heavy: {}
defaults:            # the profile each mode uses for advisor runs
  code: standard
  spec: standard
  triage: standard
  feedback: standard
always:              # per-agent profile for advisor runs, overriding defaults
  divisor-adversary: heavy
  divisor-sre: lightweight
advisor:             # agents that get a profile-based run in each mode
  code: [divisor-adversary, divisor-architect, divisor-curator, divisor-guard, divisor-sre, divisor-testing]
  # spec, triage and feedback list the same six agents
runs: {}             # explicit runs, per mode and agent, in order
risk_augmentation:
  enabled: true
  agents: [divisor-adversary, divisor-architect]
limits:
  max_personas: 16
  max_runs_per_persona: 3
  max_total_runs: 24
  max_parallel_runs: 4
  per_run_timeout_seconds: 1200
  max_reported_cost_usd: 25
```

The modes are `code`, `spec`, `triage`, and `feedback`. For each reviewer the council picks the runs in this order:

1. **Explicit runs**: if `runs.<mode>.<agent>` exists, its entries are the agent's runs, in order. Each entry names a `profile` or a `model`, with an optional `variant`. An explicit run never falls back to the session's model, so an entry naming a profile with no model makes the review inconclusive.
2. **Advisor run**: if the agent is listed in `advisor.<mode>`, it gets one run on its `always` profile, or the mode's `defaults` profile. If that profile has no model, the run uses the session's model.
3. **Host fallback**: any other reviewer runs once on the session's model. To pin such a reviewer to a profile, add it to the mode's `advisor` list.

For example, this runs the adversary twice in code reviews, once on the `standard` profile with a low variant and once on a named model:

```yaml
runs:
  code:
    divisor-adversary:
      - profile: standard
        variant: low
      - model: provider/model-id
        variant: high
```

`risk_augmentation` adds one extra run on the next profile tier for risky changes (the tiers, in order, are `lightweight`, `standard`, and `heavy`): the adversary for security-sensitive changes, and the architect for diffs over 500 lines. The extra run goes one tier up from the reviewer's profile, and a `heavy` reviewer gets its extra run on `standard`. From uf v0.26.0, the review commands follow `enabled`, so the starter matrix turns augmentation on. Set `enabled: false` to turn it off. Full-panel reviews (`--full`) never add these runs, and the runs count toward `limits`.

In uf v0.25.0 and earlier, the review commands never requested augmentation, so the block has no effect there.

`limits` caps a review: at most 16 personas, 3 runs per persona, and 24 runs in total, with 4 running at once. Each run times out after 1,200 seconds, and reported cost is capped at $25. Optional `per_run_timeout_ceiling_seconds` and `per_run_timeout_tiers` settings give heavier profiles longer timeouts.

### Choosing Your Models

Profiles in the tracked matrix usually carry no model, so the team shares structure but not model choices. Each developer sets models in the gitignored override:

```yaml
# .uf/review-matrix.override.yaml
profiles:
  standard:
    model: provider/model-id
    variant: high
  heavy:
    model: provider/other-model-id
```

Only `profiles.<name>.model` and `profiles.<name>.variant` are allowed. Any other key, such as `defaults` or `runs`, fails validation, so an override can't change which reviewers run. Keys you leave out fall through to the tracked matrix.

### Reviewer Capabilities

`.uf/reviewer-capabilities.yaml` lists every Divisor persona the council may find:

```yaml
version: 1
reviewers:
  - agent: divisor-architect
    capability: review
    scopes: [standard, cli-ux, ci-cd, documentation]
  - agent: divisor-scribe
    capability: content
    scopes: []
```

- `capability: content` personas, such as the Scribe, Herald, and Envoy, never review.
- The adversary and the guard review every change. The curator's rule is built in and ignores its `scopes`: it reviews changes in the `documentation` or `cli-ux` categories, and any change to a README, a CHANGELOG, or a file in `.opencode/agents/` or `.opencode/commands/`.
- Every other reviewer runs only when one of its `scopes` matches the change's categories: `security`, `cli-ux`, `test-quality`, `documentation`, `ci-cd`, `dependencies`, or `standard`. A full-panel review (`/uf.review-council --full`) runs every `capability: review` reviewer, whatever its scopes.

If the council finds a `divisor-*` agent with no entry here, it stops before any reviewer runs, with a message that begins "discovered agent `<agent>` has no reviewer-manifest entry" and tells you to add an entry for it to `.uf/reviewer-capabilities.yaml`.

### What `uf init` Keeps

`.uf/review-matrix.yaml` and `.uf/reviewer-capabilities.yaml` are seeded once on the first `uf init`. Plain re-runs leave them alone, so your entries survive. `uf init --force` resets both to uf's versions and discards your changes. A side effect: when a uf release updates the shipped capability list, a re-run doesn't bring that update into your file.

`.uf/review-matrix.override.yaml` is seeded once as a comment-only stub, by the first `uf init` or by `uf init --overrides`, and never changed afterwards, even by `--force`.

See [Adding a Custom Reviewer](/docs/tutorials/custom-reviewer/) for a walkthrough.

## Delegation Model Matrix {#delegation-model-matrix}

`uf_delegate_command`, the tool `/uf.unleash` and `/uf.run-pipeline-plan` use to run commands in child sessions, picks each child's model from a matrix of capabilities. Here a *capability* is a kind of work, such as spec authoring or code writing, and each one is a profile. It's unrelated to the `capability` field in `.uf/reviewer-capabilities.yaml`. Spec and plan writing can run on a different model than code. It follows the review matrix pattern: a tracked file holds the structure, and a gitignored override holds each developer's models.

| File | Purpose |
| --- | --- |
| `.uf/model-matrix.yaml` | Capability profiles, the `packs` mapping (convention pack to capability), `defaults` by task kind, optional `agents` pins, and `classifier` settings, plus `selection` and `delegation` tuning |
| `.uf/model-matrix.override.yaml` | Your model for each profile, and the classifier's LLM endpoint. Gitignored |

Without a matrix, delegation works as it always has: the child runs on the session's model.

### The Starter Matrix

```yaml
version: 1
profiles:            # 1 to 32 capabilities; a profile with no model uses the session's model
  spec-authoring: {}
  code-writing: {}
  content-writing: {}
  mechanical: {}     # used only when a delegation names it
packs:               # convention pack -> capability
  meta-prompt: spec-authoring
  go: code-writing
  typescript: code-writing
  python: code-writing
  content: content-writing
defaults:            # by task kind
  plan: spec-authoring
  tasks: spec-authoring
  implement: code-writing
agents: {}           # optional per-agent capability pins
classifier: {}
selection:
  footprint_margin_tokens: 24000   # context headroom a child needs beyond its prompt
delegation:
  storm_threshold: 3               # compactions without progress before a child is stopped
```

When it loads, every `packs` key must have a pack file in `.opencode/uf/packs/`, and every `packs`, `defaults`, and `agents` value must name a declared profile. `agents` can't pin `divisor-*` reviewers, which the review matrix governs. The tracked file can't hold the classifier's LLM settings, which belong in the override.

### How a Model Is Chosen

The first match wins:

1. a `model` the delegation names
2. a `profile` the delegation names
3. a `pack` the delegation names, which also tells the child to load that pack before writing
4. an `agents` pin for the delegated agent
5. for `plan` and `tasks`, the `defaults` entry for the task kind
6. for `implement` and unknown task kinds, the classifier, which falls back to the `defaults` entry for the task kind
7. the session's model

A profile or pack that doesn't exist fails the delegation with a message saying how to fix it. A matrix model is also skipped when its usable context window can't hold the delegation's prompt plus a working margin, which defaults to 24,000 tokens and is set by `selection.footprint_margin_tokens` (1,000 to 256,000).

The classifier first asks a hidden `model-matrix-classifier` agent, which reads the feature's spec, plan, tasks, and code and answers with a pack and a confidence. If that fails, it can call an LLM endpoint you configure in the override. The first answer at or above the confidence threshold (default 0.6) naming a pack in the matrix wins. Otherwise the task-kind default applies. A classifier failure never blocks delegation.

`delegation.storm_threshold` (default 3, from 2 to 10) stops a child that compacts its context that many times in a row without making progress. The child fails with a retryable `context_thrash` error and can resume from its last checkpoint. An out-of-range value for either setting falls back to its default with a warning, rather than failing the load.

### Your Models and Credentials

```yaml
# .uf/model-matrix.override.yaml
profiles:
  spec-authoring:
    model: provider/model-id
  code-writing:
    model: provider/other-model-id
    variant: fast
classifier:
  llm:
    endpoint: https://llm.example.com/v1/chat/completions
    model: classifier-model-id
    apiKey: "{env:MY_API_KEY}"
```

Only `profiles.*.model`, `profiles.*.variant`, and `classifier.llm.*` are allowed. Any other key fails validation. The API key must come from an environment variable with `{env:VAR}`. Nothing credential-shaped is tracked.

Every delegation records how its model was chosen (`selection_source`), the pack, the capability, the model, and the classifier's confidence. These appear in its result and its checkpoint data.

### What `uf init` Deploys

`uf init` gives every project it scaffolds a working matrix:

| File | On re-runs |
| --- | --- |
| `.uf/model-matrix.yaml` | Seeded once; your edits survive, and `--force` replaces it |
| `.uf/schemas/model-matrix/` | Refreshed when uf's copy changes |
| `.opencode/uf/packs/meta-prompt.md` | Refreshed when uf's copy changes |
| `.opencode/uf/packs/meta-prompt-custom.md` | Seeded once, never overwritten |
| `.opencode/agents/model-matrix-classifier.md` | Seeded once, then skipped |
| `.uf/model-matrix.override.yaml` | Seeded once as a comment-only stub, never changed, even by `--force` |

The starter matrix names the `meta-prompt` pack, so the deployed `meta-prompt.md` is what makes it valid. Projects scaffolded before uf deployed that pack have a matrix that fails to load, and every delegation fails with `MATRIX_INVALID`. Re-running `uf init` fixes them. `uf init --divisor` skips the matrix and its schemas, since Divisor-only projects don't delegate, but still deploys the meta-prompt packs.

## See Also

- [Common Workflows](/docs/getting-started/common-workflows/) -- Slash commands and end-to-end workflows
- [Quick Start](/docs/getting-started/quick-start/) -- Install and verify the toolchain
- [Developer Guide](/docs/getting-started/developer/) -- Daily workflow with the `uf` CLI
