---
title: "Knowledge Retrieval with Dewey"
slug: "knowledge"
description: "Set up Dewey for semantic knowledge retrieval — install, configure content sources, and give your AI agents cross-repo context."
lead: "Give your AI agents the context they need. Install Dewey, configure your knowledge sources, and enable semantic search across your entire organization."
date: 2026-03-25T00:00:00+00:00
draft: false
weight: 80
toc: true
---

## Why Semantic Memory?

AI agents perform best when given concrete context — real file paths, real decisions, real patterns from prior work. Unbound Force delivers context through three tiers: static documentation (AGENTS.md), versioned rules ([convention packs](/docs/getting-started/developer/#convention-packs)), and dynamic semantic memory. Dewey is the third tier — a searchable knowledge layer that provides agents with cross-repo context, prior learnings, and architectural decisions before they start work. In harness engineering terms, Dewey is a feedforward control: it shapes agent behavior by providing context before action, rather than correcting output after.

## What Dewey Does

Dewey is a semantic knowledge layer that gives AI agents rich, cross-repository context. It combines a structured knowledge graph (page traversal, tag queries, wikilink navigation) with vector-based semantic search — so agents can find conceptually related content even when different terminology is used. A search for "authentication timeout" finds an issue titled "login session expiry" because Dewey understands meaning, not just keywords.

Dewey runs as an MCP (Model Context Protocol) server alongside your AI coding environment. It indexes your local repository, pulls issues and PRs from GitHub, crawls toolstack documentation from the web, and makes all of it searchable through a unified interface. The result: every hero in the swarm makes better decisions because they have better context.

Dewey is a hard fork of graphthulhu, preserving all existing knowledge graph capabilities and adding persistent storage, semantic search, and pluggable content sources. If you were using graphthulhu, Dewey is a drop-in replacement — existing agent configurations work without prompt changes.

## Installation

Install Dewey and its embedding model:

```bash
# Install Dewey
brew install --cask unbound-force/tap/dewey

# Install Ollama (local model runtime) and pull the embedding model
brew install --cask ollama
ollama pull granite-embedding:30m
```

On Linux (Fedora, RHEL, CentOS), download the `.rpm` package from the [Releases page](https://github.com/unbound-force/dewey/releases) and install with `dnf`:

```bash
sudo dnf install ./dewey_<version>_linux_amd64.rpm
```

RPM packages are available for both `amd64` and `arm64` architectures. The binary installs to `/usr/bin/dewey`.

The `granite-embedding:30m` model is IBM's Granite Embedding — a 63 MB model licensed under Apache 2.0 with full training data transparency. It runs locally via Ollama; no data leaves your machine.

> **Note**: macOS Homebrew cask install issues that affected v3.1.0 and v3.2.0 (SHA-256 mismatch errors) have been fixed. If you previously encountered install failures, retry with the latest version.

Pulling the embedding model is recommended but not strictly required to start using Dewey. If the model is not available, Dewey continues in keyword-only mode — structured graph queries, tag lookups, and keyword search all work. Semantic search becomes available once the model is pulled. See [Graceful Degradation](#graceful-degradation) for details.

### RPM (Fedora, RHEL, CentOS)

RPM packages are published with every Dewey release on GitHub, available for both `amd64` and `arm64` architectures. Download the package for your platform from the [latest release](https://github.com/unbound-force/dewey/releases/latest) and install:

```bash
sudo dnf install ./dewey_<version>_linux_amd64.rpm
```

The RPM installs the `dewey` binary to `/usr/bin/dewey`.

### Install from Source

If pre-built packages are not available for your platform, install from source:

```bash
go install github.com/unbound-force/dewey/v3@latest
```

### Embedding Model Alignment

The Unbound Force swarm and Dewey are aligned on the same embedding model (IBM Granite `granite-embedding:30m`). To ensure consistency for processes spawned outside of `uf setup` (e.g., `dewey serve`, manual `replicator init`), add these environment variables to your shell profile (`~/.zshrc` or `~/.bashrc`):

```bash
export OLLAMA_MODEL=granite-embedding:30m
export OLLAMA_EMBED_DIM=256
export DEWEY_CHUNK_MAX_CHARS=12288
```

| Variable                   | Default                 | Description                                                                                                                                                                 |
| -------------------------- | ----------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `OLLAMA_MODEL`             | `granite-embedding:30m` | Embedding model name passed to Ollama                                                                                                                                       |
| `OLLAMA_EMBED_DIM`         | `256`                   | Embedding vector dimension                                                                                                                                                  |
| `DEWEY_CHUNK_MAX_CHARS`    | `12288`                 | Maximum chunk size (in characters) for embedding. Overrides the `embedding.max_chunk_chars` config value when set.                                                          |
| `DEWEY_EMBEDDING_ENDPOINT` | —                       | Overrides the Ollama endpoint for embedding requests. Takes highest precedence (see [Endpoint Resolution](#endpoint-resolution) below).                                     |
| `DEWEY_SYNTHESIS_ENDPOINT` | —                       | Overrides the Ollama endpoint for synthesis (compilation, curation) requests. Fallback chain: `DEWEY_SYNTHESIS_ENDPOINT` → `OLLAMA_HOST` → `http://localhost:11434`.        |
| `DEWEY_AUTHOR`             | —                       | Author tag for learning identities (e.g., `alice`). Used in CI or shared environments to attribute learnings to a specific author.                                          |
| `OLLAMA_HOST`              | —                       | Standard Ollama environment variable. Dewey reads this as a fallback when `DEWEY_EMBEDDING_ENDPOINT` is not set and no `embedding.endpoint` is configured in `config.yaml`. |

> **Synthesis vs. embedding precedence**: Synthesis endpoint resolution uses an inverted precedence compared to embedding. For synthesis, `config.yaml` settings take highest priority over environment variables (`config.yaml` > `DEWEY_SYNTHESIS_ENDPOINT` > `OLLAMA_HOST` > default). For embedding, environment variables take highest priority (`DEWEY_EMBEDDING_ENDPOINT` > `config.yaml` > `OLLAMA_HOST` > default). This means setting `DEWEY_SYNTHESIS_ENDPOINT` has no effect if `synthesis.endpoint` is set in `config.yaml`.

`uf setup` sets `OLLAMA_MODEL` and `OLLAMA_EMBED_DIM` automatically during installation. The shell profile entries ensure they persist across terminal sessions. Without them, child processes may use different embedding models, causing inconsistent search results between the swarm and Dewey.

Two distill grouping values are tied to the chosen model as well: `distill.similarity_threshold` and `distill.tie_margin` in `config.yaml` control how the unattended distill assigns learnings to compiled articles, and both must be recalibrated whenever `embedding.model` changes. See [Distill Grouping Calibration](/docs/tutorials/dewey-provider-configuration/#distill-grouping-calibration) for defaults, valid ranges, and resolution order.

### Endpoint Resolution

Dewey resolves the Ollama endpoint using a 4-tier precedence chain. The first value found wins:

1. **`DEWEY_EMBEDDING_ENDPOINT`** environment variable — highest precedence, intended for CI or custom deployment overrides
2. **`embedding.endpoint`** in `config.yaml` — per-vault configuration, then global configuration
3. **`OLLAMA_HOST`** environment variable — standard Ollama variable, shared with other tools in the Ollama ecosystem
4. **`http://localhost:11434`** — default fallback when nothing else is configured

Values without a scheme (e.g., `192.168.1.50:11434`) are automatically normalized with `http://`.

Most users do not need to set any of these — Dewey connects to `localhost:11434` by default, which is where Ollama listens. Set `OLLAMA_HOST` if you run Ollama on a remote machine or non-standard port, and `DEWEY_EMBEDDING_ENDPOINT` only if Dewey needs a different endpoint than other Ollama clients.

### Provider Configuration

Dewey supports pluggable providers for both embedding and synthesis operations. Configure providers in your vault's `config.yaml` (`.uf/dewey/config.yaml`):

**Ollama (default — local, privacy-preserving)**:

```yaml
embedding:
  provider: ollama
  model: granite-embedding:30m
  endpoint: http://localhost:11434

synthesis:
  provider: ollama
  model: granite3.2:2b
  endpoint: http://localhost:11434
```

**Vertex AI (cloud — Google Cloud Platform)**:

```yaml
embedding:
  provider: vertex
  project: my-gcp-project
  region: us-east5
  model: text-embedding-005

synthesis:
  provider: vertex
  project: my-gcp-project
  region: us-east5
  model: gemini-2.0-flash
```

Vertex AI requires `gcloud` authentication. Run `gcloud auth application-default login` before using Vertex AI providers.

The `region` field accepts either a specific GCP region (e.g., `us-east5`) or `global`. When set to `global`, Dewey uses the `aiplatform.googleapis.com` endpoint without a region prefix, routing requests to the nearest available region.

**OpenAI-compatible gateway (OpenRouter, LiteLLM, vLLM, and similar)**:

Here "gateway" means any server that speaks the OpenAI API. It is unrelated to [`uf gateway`](/docs/reference/gateway/), the credential-isolating proxy for coding agents.

```yaml
embedding:
  provider: openai-compatible
  endpoint: https://gateway.example/v1
  model: text-embedding-3-small

synthesis:
  provider: openai-compatible
  endpoint: https://gateway.example/v1
  model: openai/gpt-4o-mini
  timeout: 300s # optional, default 300s
  max_tokens: 16000 # optional, default 16000
```

`endpoint` is the API base URL; Dewey calls `{endpoint}/embeddings`, `{endpoint}/chat/completions`, and `{endpoint}/models`. The `model` is sent exactly as written. There is no Ollama fallback: `OLLAMA_HOST` and the localhost default don't apply, so a missing endpoint is a configuration error. Embedding takes `DEWEY_EMBEDDING_ENDPOINT` over `config.yaml`; synthesis takes `config.yaml` over `DEWEY_SYNTHESIS_ENDPOINT`.

Credentials come from environment variables, with one exception for synthesis:

| Capability | Key, in order of precedence                                                                                                |
| ---------- | -------------------------------------------------------------------------------------------------------------------------- |
| Embedding  | `DEWEY_EMBEDDING_API_KEY`, then `DEWEY_API_KEY`, then `OPENROUTER_API_KEY` (only when the host is exactly `openrouter.ai`) |
| Synthesis  | `DEWEY_SYNTHESIS_API_KEY`, then `synthesis.api_key` in `config.yaml`                                                       |

An embedding `api_key` in `config.yaml` is ignored, with a warning. Embedding needs no key for an unauthenticated self-hosted gateway; synthesis requires one. Because the per-vault `config.yaml` can be committed, keep keys in the environment or the global config. Configuring a gateway sends learning and source content to it, so keep Ollama or Vertex AI if content must not leave your network.

The same `config.yaml` also accepts a `distill:` section for the distill pipeline. Two of its fields, `similarity_threshold` and `tie_margin`, depend on the configured embedding model; see [Distill Grouping Calibration](/docs/tutorials/dewey-provider-configuration/#distill-grouping-calibration). All six fields are listed in [Distilling Knowledge with Dewey](/docs/getting-started/knowledge-distill/#configuration).

### Global Configuration

Dewey supports a global configuration file at `~/.config/dewey/config.yaml`. Per-vault configs (`.uf/dewey/config.yaml`) override global settings, allowing you to set organization-wide defaults while customizing individual projects. The `distill:` grouping fields resolve through both files the same way, per field: a per-vault value wins over the global file, and an invalid value falls back to the default rather than continuing to the global file. See [Distill Grouping Calibration](/docs/tutorials/dewey-provider-configuration/#distill-grouping-calibration) for details.

## Initialize Your Repository

Initialize Dewey in your repository:

```bash
# Create .uf/dewey/ directory with default configuration
dewey init

# Edit the source configuration
# (see Source Configuration below for examples)
$EDITOR .uf/dewey/sources.yaml

# Build the initial index (local files + any configured sources)
dewey index

# Verify everything is working
dewey status
```

The `dewey status` command reports index health: page count, block count, embedding count and coverage, the embedding model, which Dewey built the index, trust-tier derivation, and source status. A healthy output shows all configured sources indexed with recent timestamps.

- **`Model:`** is the configured embedding model (from `DEWEY_EMBEDDING_MODEL`, then the per-vault config, then the global config).
- **`Indexed by:`** names the Dewey version that built the index and its index format, or `not recorded` for an index built before Dewey tracked it.
- **`Reindex:`** appears only when a rebuild is recommended, with the reason, for example `index format 0, this Dewey writes 1`. An index whose stored format is older than the running binary's, or missing, gets the recommendation. `dewey status` only reports it; run [`dewey reindex`](#dewey-reindex) yourself.
- **`Trust Tiers`** shows the default-branch ref and how many `compiled/`/`knowledge/` files match it (see [Trust Tiers](#trust-tiers)).

`dewey status --json` returns the same data with the keys `path`, `pages`, `blocks`, `embeddings`, `embeddingModel`, `embeddingAvailable`, `embeddingCoverage`, `deweyVersion`, `indexFormat`, `reindexRecommended`, `reindexReasons` (always an array), `sources`, and `trust`. `embeddingAvailable` is a live probe of the embedding provider; it never starts Ollama for you.

After initialization, Dewey persists its indexes to `.uf/dewey/graph.db` (SQLite). Subsequent sessions load from the persistent index and only re-process changed files — startup is near-instant after the first index.

### Scaffolded Commands and Agents

When `.opencode/` already exists, `dewey init` also writes Dewey's OpenCode files:

- **Nine slash commands** in `.opencode/commands/`: `dewey-store`, `dewey-index`, `dewey-reindex`, `dewey-compile`, `dewey-curate`, `dewey-lint`, `dewey-publish`, `dewey-distill`, and `dewey-distill-auto`.
- **Two agents** in `.opencode/agents/`: `curator`, which runs `/dewey-distill`, and `distiller`, which runs `/dewey-distill-auto`. Both are least-privilege; see [Distilling Knowledge with Dewey](/docs/getting-started/knowledge-distill/).

These files are **tool-owned**, so re-running `dewey init` keeps them current without overwriting your edits. Each file ends with a marker line, `<!-- dewey:scaffold <version> sha256:<hex> -->`, whose digest covers the content Dewey wrote. On re-init:

| File state                                                                                                                | What `dewey init` does                             | Logged              |
| ------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------- | ------------------- |
| Missing                                                                                                                   | Creates it                                         | `scaffolded`        |
| Marker digest matches the file (unedited)                                                                                 | Refreshes it to the current version, if it changed | `updated`           |
| Edited: digest mismatch, malformed marker, marker-less content that differs from the current version, or a symlinked path | Leaves it byte-for-byte                            | `skip (customized)` |
| Created by another `dewey init` running at the same time                                                                  | Leaves it                                          | `skip (concurrent)` |

Files scaffolded before markers existed look the same as user edits once they drift, so they are preserved. To bring one current, delete it and run `dewey init` again; from then on it is marker-managed. The configuration files in `.uf/dewey/`, `.opencode/dcp.jsonc`, and the `.gitignore` entries stay write-once: `dewey init` creates them but never rewrites them. A scaffold that can't be written, for example in a read-only checkout, makes `dewey init` fail with the path, and a failed update leaves the original file intact.

## What `uf init` Creates

If you used `uf setup` or `uf init` to scaffold your project, Dewey's source configuration was generated automatically. Understanding what was created helps you extend it effectively.

`uf init` runs three steps for Dewey initialization:

1. `dewey init` — creates the `.uf/dewey/` directory with a bare default config (single disk source pointing to `.`)
2. `generateDeweySources()` — overwrites `sources.yaml` with an auto-detected multi-repo config
3. `dewey index --no-embeddings` — indexes all configured sources without generating embeddings, for faster initialization. To generate embeddings for semantic search after init, run `dewey index` separately (see [`--no-embeddings`](#global-cli-flags) in the CLI flags table)

The auto-detection scans your workspace and generates sources based on what it finds:

- **Sibling repo detection**: Scans `../` for directories containing `.git/` — each becomes a separate disk source with fine-grained provenance
- **Org-level workspace**: Adds `../` as a disk source to capture org-level files (design papers, shared documentation)
- **GitHub org extraction**: Reads your `git remote get-url origin` to determine the GitHub org, then creates a GitHub API source for issues, PRs, and READMEs across the detected repos

Here is an example of what `uf init` generates for a project with two sibling repos:

```yaml
# Auto-generated by uf init. Customize as needed.
# This file is user-owned — uf init will not
# overwrite it after initial creation.

sources:
  # Per-repo disk sources (fine-grained provenance)
  - id: disk-local
    type: disk
    name: my-project
    config:
      path: "."

  - id: disk-shared-lib
    type: disk
    name: shared-lib
    config:
      path: "../shared-lib"

  - id: disk-api-service
    type: disk
    name: api-service
    config:
      path: "../api-service"

  # Org-level files (design papers, plans)
  - id: disk-org
    type: disk
    name: org-workspace
    config:
      path: "../"

  # GitHub API (issues, PRs, READMEs)
  - id: github-org
    type: github
    name: my-org
    config:
      org: my-org
      repos:
        - my-project
        - shared-lib
        - api-service
    refresh_interval: daily
```

If you have no sibling repos, the config contains only the current repo's disk source and the GitHub API source (if a GitHub remote exists). If no GitHub remote is detected, the GitHub source is omitted. The auto-detection degrades gracefully — you always get a valid, working config.

### Ownership After Creation

`sources.yaml` is **user-owned** after initial creation. When `uf init` runs again (e.g., after a version update), it checks whether you have customized the file by counting `- id:` entries. If more than one entry exists (meaning the auto-detection already ran or you edited it), `uf init` skips regeneration entirely. Your customizations are never overwritten.

If you ran `dewey init` directly (without `uf init`), you have the bare default — a single disk source pointing to `.`. You can either run `uf init` to get the auto-detected config, or manually add sources using the reference below.

## Configure Content Sources

Dewey indexes content from four pluggable source types. Configure them in `.uf/dewey/sources.yaml`:

### Local Disk

The foundational source — indexes Markdown files in your repository. This is enabled by default after `dewey init`.

Dewey automatically respects `.gitignore` at the source root — no configuration needed. Directories like `node_modules/`, `vendor/`, and other `.gitignore`-excluded paths are skipped during indexing. Hidden directories used by tools (`.git/`, `.obsidian/`, `.uf/dewey/`) are always skipped regardless of `.gitignore`. Dewey-specific directories (`.opencode/`, `.specify/`) are indexed normally unless excluded by `.gitignore`.

You can add additional ignore patterns and control recursion depth via `sources.yaml`:

```yaml
sources:
  - id: disk-local
    type: disk
    name: my-project
    config:
      path: "."
      ignore:
        - "*.generated.go"
        - "testdata/"
      recursive: true
```

| Field       | Type       | Default | Description                                                 |
| ----------- | ---------- | ------- | ----------------------------------------------------------- |
| `ignore`    | `[]string` | `[]`    | Additional ignore patterns (union-merged with `.gitignore`) |
| `recursive` | `bool`     | `true`  | When `false`, restricts indexing to top-level files only    |

The `ignore` patterns use the same syntax as `.gitignore` — directory names, globs, negation, and comments are all supported.

Local files are watched for changes in real time. When you save a file, Dewey re-indexes only the changed content.

### GitHub API

Fetches issues, pull requests, READMEs, and documentation from whitelisted repositories in your GitHub organization:

```yaml
sources:
  - id: github-unbound-force
    type: github
    name: unbound-force
    config:
      org: unbound-force
      repos:
        - gaze
        - website
        - homebrew-tap
    refresh_interval: daily
```

Authentication uses your existing `gh` CLI credentials.

### Web Crawl

Fetches and indexes documentation from toolstack websites so agents can reference current API docs for your dependencies:

```yaml
sources:
  - id: web-go-stdlib
    type: web
    name: go-stdlib
    config:
      urls:
        - https://pkg.go.dev/std
      depth: 2
    refresh_interval: weekly

  - id: web-cobra-docs
    type: web
    name: cobra-docs
    config:
      urls:
        - https://cobra.dev/
      depth: 1
    refresh_interval: weekly
```

Web crawls respect `robots.txt`, impose a configurable delay between requests, and cache content locally in `.uf/dewey/cache/`. Content is only re-fetched when the refresh interval expires.

Complex documentation sites such as pkg.go.dev are fully supported by the web crawler.

### Code

Indexes Go source files using AST parsing to extract function signatures, CLI commands, MCP tool registrations, and package documentation. This gives agents access to the actual API surface of Go projects without relying on external documentation.

```yaml
sources:
  - id: code-my-project
    type: code
    name: my-project-api
    config:
      path: "../my-go-project"
```

| Field  | Type     | Default | Description                          |
| ------ | -------- | ------- | ------------------------------------ |
| `path` | `string` | —       | Path to the Go module root directory |

Code sources are re-indexed when `dewey index` is run. Only Go files are parsed; non-Go files in the directory are ignored.

### Updating Sources

External sources (GitHub, web) are updated explicitly — not on every session start:

```bash
# Update all sources
dewey index

# Update a specific source by ID
dewey index --source github-unbound-force
dewey index --source web-go-stdlib
```

This separates the "fetch external content" operation (which may take seconds to minutes) from the "start serving queries" operation (which is near-instant from the persistent index).

The index pipeline is optimized for large vaults: embeddings are generated in batches (batch size 32) rather than per-block, and content sources are fetched concurrently. These optimizations mean indexing time scales sub-linearly with vault size.

## Extending Your Sources

`uf init` gives you disk and GitHub sources automatically, but **web sources must be added manually** because they are project-specific. This is the single most impactful customization you can make — it gives your AI agents access to current API documentation for the frameworks and libraries your project depends on.

Without web sources, agents generate code from training data that may be months old. A Go agent might use `sort.Slice` when `slices.SortFunc` is the current idiom. A React agent might generate class components when function components with hooks are the standard. Adding web sources for your toolstack means agents reference the current docs, not a training snapshot.

### Go Project Template

For a Go project, add sources for the standard library and your key frameworks:

```yaml
# Go standard library reference
- id: web-go-stdlib
  type: web
  name: go-stdlib
  config:
    urls:
      - https://pkg.go.dev/std
    depth: 2
  refresh_interval: weekly

# CLI framework
- id: web-cobra
  type: web
  name: cobra-cli-framework
  config:
    urls:
      - https://cobra.dev/
    depth: 1
  refresh_interval: weekly

# ORM / database
- id: web-gorm
  type: web
  name: gorm-orm
  config:
    urls:
      - https://gorm.io/docs/
    depth: 2
  refresh_interval: weekly
```

### TypeScript / JavaScript Project Template

For a TypeScript or JavaScript project:

```yaml
# TypeScript handbook
- id: web-typescript
  type: web
  name: typescript-handbook
  config:
    urls:
      - https://www.typescriptlang.org/docs/handbook/
    depth: 2
  refresh_interval: weekly

# React documentation
- id: web-react
  type: web
  name: react-docs
  config:
    urls:
      - https://react.dev/reference/
    depth: 2
  refresh_interval: weekly

# Next.js documentation
- id: web-nextjs
  type: web
  name: nextjs-docs
  config:
    urls:
      - https://nextjs.org/docs/
    depth: 2
  refresh_interval: weekly
```

### Choosing URLs and Settings

- **Use stable documentation roots**, not specific page URLs. `https://pkg.go.dev/std` is stable; `https://go.dev/doc/effective_go` may move.
- **Set `depth` based on doc structure**: `depth: 1` for single-page docs sites, `depth: 2` for multi-level documentation trees. Higher values crawl more pages but take longer to index.
- **Use `refresh_interval: weekly`** as a default — most documentation sites don't change daily.
- **Check `dewey doctor`** if you see fetch errors — the URL may have changed or the site may block crawlers.

After adding web sources, run `dewey index` to fetch and index the new content. Subsequent indexes only re-fetch when the refresh interval expires.

## Content Sanitization

When indexing content from untrusted sources, Dewey applies a 4-layer sanitization pipeline to protect your knowledge base:

| Layer                             | What It Checks                                                                                                                              | Severity                 |
| --------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------ |
| **Injection Pattern Scanning**    | 10 regex patterns detecting prompt injection, system prompt overrides, and role manipulation                                                | Critical / High / Medium |
| **Content Hash Drift**            | Detects unexpected changes in previously indexed content                                                                                    | Info                     |
| **Markdown Structure Validation** | Flags invisible Unicode characters, embedded data URIs, invalid heading depth, and suspicious HTML (`<script>`, `<iframe>`, event handlers) | Low / Medium / High      |
| **Size Anomaly Detection**        | Flags documents that deviate by more than 3 standard deviations from the source's mean size (needs at least 5 documents in the source)      | Medium                   |

The 10 injection patterns split into 4 critical, 3 high, and 3 medium.

Configure sanitization per source in `sources.yaml`. Both keys go **inside the source's `config:` block**; Dewey ignores them anywhere else:

```yaml
sources:
  - id: web-external-docs
    type: web
    name: external-docs
    config:
      urls:
        - https://external-docs.example.com/
      sanitize_mode: strict # warn | strict | off
      trust_tier: untrusted # authored (default) | curated | validated | draft | untrusted
```

- **`sanitize_mode: strict`** — rejects documents with critical or high severity findings
- **`sanitize_mode: warn`** — logs findings but indexes the content (default for `web` and `github` sources)
- **`sanitize_mode: off`** — skips sanitization entirely (default for `disk` and `code` sources)

> **Security warning**: Setting `sanitize_mode: off` disables all content scanning. Only use this for fully trusted sources where you control the content. Incorrect `trust_tier` assignment (e.g., marking untrusted content as `authored`) lets unvalidated content pass `tier: authored` or `tier: validated` filters, so agents treat it as trusted.

Sanitization findings are surfaced by `dewey doctor` and `dewey lint`, making it easy to audit your content pipeline.

## OpenCode Integration

Dewey integrates with OpenCode as an MCP server. Add this to your `opencode.json`:

```json
{
  "mcp": {
    "dewey": {
      "type": "local",
      "command": ["dewey", "serve", "--vault", "."],
      "enabled": true
    }
  }
}
```

If you use `uf init` to scaffold your project, this configuration is generated automatically — you do not need to add it manually.

Once configured, all hero agents can use Dewey's MCP tools for knowledge retrieval. The tools include structured queries (`search`, `find_by_tag`, `query_properties`, `get_page`, `traverse`, `find_connections`) and semantic queries (`dewey_semantic_search`, `dewey_similar`, `dewey_semantic_search_filtered`).

## Diagnostic and Maintenance Commands

### `dewey doctor`

Run `dewey doctor` to check the health of your Dewey installation. It reports on these diagnostic sections:

| Section                  | What It Checks                                                                                                                                                                                                                                                                                                                         |
| ------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Environment**          | Vault path, dewey binary location                                                                                                                                                                                                                                                                                                      |
| **Workspace**            | `.uf/dewey/` directory, config files, `sources.yaml`                                                                                                                                                                                                                                                                                   |
| **Database**             | `graph.db` health, page/block/embedding counts                                                                                                                                                                                                                                                                                         |
| **Sources in Database**  | Per-source page counts                                                                                                                                                                                                                                                                                                                 |
| **Content Sanitization** | Per-source sanitization findings, flagging any critical ones                                                                                                                                                                                                                                                                           |
| **Trust Tiers**          | Whether the default-branch ref resolves, and how many `compiled/`/`knowledge/` files match it (see [Trust Tiers](#trust-tiers))                                                                                                                                                                                                        |
| **Embedding Layer**      | Depends on the provider: Ollama is probed for availability and model status; Vertex AI is checked for configuration completeness (project, region, model) with no network call; an [OpenAI-compatible gateway](#provider-configuration) is checked for configuration, readiness, and credentials. Also shows the distill configuration |
| **Synthesis Layer**      | Provider, model, and credential presence. Only Ollama is probed; Vertex AI and OpenAI-compatible gateways are checked for configuration completeness                                                                                                                                                                                   |
| **MCP Server**           | Lock file, `opencode.json` configuration                                                                                                                                                                                                                                                                                               |

A summary box at the end counts passed, warning, and failed checks.

```bash
dewey doctor
```

When `granite-embedding:30m` is configured, `dewey doctor` displays an informational advisory suggesting an upgrade to the Granite Embedding R2 model. This is not a warning or error — Dewey functions normally with the current model. A future Dewey release will update the default embedding model to Granite Embedding R2 once it is available on Ollama.

The Embedding Layer section also reports the [distill configuration](/docs/getting-started/knowledge-distill/#configuration) in two lines, each value followed by its source (the `config.yaml` path it came from, or `default`): `distill grouping` shows `similarity_threshold`, `tie_margin`, `min_theme_size`, and `max_new_per_theme`, and `distill merge` shows `merge` and `audit_sample`. A note follows to recalibrate the threshold and margin when `embedding.model` changes. A configured value outside its valid range surfaces as a WARN line naming the file, and the run falls back to the default.

### `dewey reindex`

Deletes `graph.db` (with its WAL/SHM files and the lock file) and re-indexes from scratch. Use it when the index is corrupted, or when [`dewey status`](#initialize-your-repository) recommends a reindex after a Dewey upgrade. Stop `dewey serve` first.

```bash
dewey reindex [--no-embeddings]
```

The index is rebuilt, but your knowledge isn't lost: after indexing the configured sources, `reindex` re-ingests the learnings in `.uf/dewey/learnings/` and re-indexes the configured knowledge stores from their files, the same pass `dewey serve` runs at startup. So `dewey status`, `dewey search`, and CI jobs see every learning and curated page before any server starts. If that restore step fails, `reindex` warns rather than failing, and the next `dewey serve` recovers the pages. For incremental updates, use `dewey index` instead.

### Global CLI Flags

These flags are available on all Dewey commands:

| Flag              | Short | Description                                                               |
| ----------------- | ----- | ------------------------------------------------------------------------- |
| `--verbose`       | `-v`  | Enable debug logging                                                      |
| `--log-file PATH` |       | Write logs to file (auto-logging to `.uf/dewey/dewey.log` also available) |
| `--no-embeddings` |       | Skip embedding generation (useful for quick indexing without Ollama)      |
| `--vault PATH`    |       | Specify vault directory (default: current directory)                      |

## Graceful Degradation

Dewey is an enhancement, not a requirement. Per the Unbound Force constitution's Composability First principle, every hero functions without Dewey — they just have less context to work with.

| Tier           | What's Available                                          | What You Get                                                                                                         |
| -------------- | --------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------- |
| **Full Dewey** | Semantic search + structured graph + external sources     | Rich cross-repo context, conceptual similarity search, toolstack documentation, GitHub issue discovery               |
| **Graph-only** | Structured graph queries (no Ollama / no embedding model) | Keyword search, tag queries, wikilink traversal, property queries — equivalent to graphthulhu                        |
| **No Dewey**   | Direct file reads and CLI queries                         | Heroes read local files directly. Functional but with narrower context — no cross-repo awareness, no semantic search |

All heroes check for Dewey's availability at runtime. If Dewey is not configured or not running, they fall back gracefully — reduced context quality, but fully functional. You can adopt Dewey incrementally: start with local disk indexing, add GitHub sources when you want cross-repo context, add web crawl when you want toolstack docs.

### Embedding Model Not Pulled

If Ollama is running but the configured embedding model has not been pulled, Dewey does not exit with a fatal error. Instead, it logs a warning and continues in **keyword-only mode** — structured graph queries, tag lookups, wikilink traversal, and keyword search all work normally. Only semantic (vector-based) search is unavailable until the model is pulled.

This means you can run `dewey serve` or `dewey index` immediately after installing Dewey, even before pulling the embedding model. Dewey is fully functional for structured queries; semantic search becomes available once you run `ollama pull granite-embedding:30m`.

## Curated Knowledge Stores

The `dewey curate` command extracts structured knowledge from indexed sources into named stores. Configure stores in `.uf/dewey/knowledge-stores.yaml`:

```yaml
stores:
  - name: team-decisions
    sources: # source IDs from sources.yaml
      - disk-local
      - github-myorg
    curation_interval: 10m # background curation cadence (default 10m)
    curate_on_index: false # also curate after each index run (default false)
    # path: .uf/dewey/knowledge/team-decisions  # default output directory
```

| Field               | Required | Default                                   |
| ------------------- | -------- | ----------------------------------------- |
| `name`              | Yes      | —                                         |
| `sources`           | No       | none (a store with no sources is skipped) |
| `path`              | No       | `.uf/dewey/knowledge/<name>`              |
| `curate_on_index`   | No       | `false`                                   |
| `curation_interval` | No       | `10m`                                     |

Run `dewey curate` to process all configured stores, or `dewey curate --store team-decisions` to curate one. `--force` re-curates everything, ignoring checkpoints. Curation uses the `synthesis:` provider from `config.yaml`. Each curated item carries a confidence score (`high`, `medium`, `low`, or `flagged`) and quality flags (`missing_rationale`, `implied_assumption`, `incongruent`, `unsupported_claim`), and traces back to its source documents. Curated articles receive the `curated` trust tier. For a step-by-step setup, see [Setting Up Dewey Knowledge Stores](/docs/tutorials/dewey-knowledge-stores/).

Background curation runs automatically during `dewey serve`, keeping curated articles current as new learnings and indexed content arrive. You can also trigger curation manually or from CI pipelines.

When using Vertex AI as the synthesis provider, note that curation of large vaults may take several minutes — Vertex AI supports up to 16000 max output tokens per request with a 300-second timeout for large prompt processing.

## Knowledge Lifecycle

Dewey provides three commands that manage the quality and evolution of stored knowledge over time. To run them as one reviewed pipeline, interactively or on a schedule, see [Distilling Knowledge with Dewey](/docs/getting-started/knowledge-distill/).

### `dewey compile`

Clusters stored learnings by topic and synthesizes them into current-state articles using an LLM. Raw learnings are treated as an append-only event log — they are never deleted. Compiled articles are materialized views, rebuilt from the underlying learnings whenever new information arrives.

Articles cite their source learnings claim by claim. Contradictions are never settled by recency: the article presents both positions with their citations, and supersession is always explicit, either declared when a learning is stored or proposed for a human to confirm. The compile result lists `proposed_supersessions` (pairs with a rationale), `dropped_proposals` (ones naming unknown learnings, never applied), and per-article citation `coverage`. Confirm a proposed pair with the `supersede_learning` tool; unconfirmed proposals show up again on the next lint.

```bash
# Compile all learnings into articles
dewey compile

# Recompile only the articles affected by specific learnings
dewey compile -i authentication-20260502T143022-alice
```

### `dewey lint`

Scans the knowledge base for quality issues: stale decisions, uncompiled learnings, embedding gaps, contradictions between sources, knowledge store quality, citation coverage, and anchor drift. Mechanical issues (like missing embeddings) can be fixed automatically with the `--fix` flag; semantic issues require compilation or human judgment.

**Anchor checks** catch learnings that went stale because the code moved, not because time passed. For a learning pinned with `as_of` to the vault's own repository, lint checks each `<repo>:<path>` evidence locator against local git:

- `anchor_missing`: the path doesn't exist at the `as_of` commit, or that commit isn't in the repository.
- `anchor_drift`: the path changed, or was removed, between the `as_of` commit and `HEAD`.

`--fix` marks drifted learnings `validity: stale-unverified`, in the store and in the markdown file. It never changes tiers, and a learning superseded in the meantime stays `superseded`. Every result reports `anchor_checks` as `checked`, `skipped`, or `failed`, with a reason, so a skipped pass is never mistaken for a clean one. The checks are skipped outside a git repository and don't cover `<repo>#<n>` locators, other repositories, or learnings already `superseded` or `historical`. The 30-day stale-decision check still runs alongside.

**Citation coverage** checks compiled articles both ways: citations naming learnings missing from the article's `sources` (`unresolved`), and sources the article never cites (`uncited`). `--fix` never touches these; recompile the article or correct its citations.

```bash
# Check for quality issues
dewey lint

# Auto-fix mechanical issues
dewey lint --fix
```

### `dewey promote`

Marks a compiled article or curated page as `validated` by writing `tier: validated` into the page file's frontmatter **on the current branch**. The file diff, carried by a pull request, is what a human reviews: the promotion only takes effect once that pull request merges to the default branch.

```bash
# Promote a compiled article, then open a PR with the change
dewey promote compiled/authentication
```

Only pages under `compiled/` or `knowledge/` can be promoted. Learnings are never promotable; they stay `draft`. A batch that fails for any page changes no files, and a bare name that matches more than one page lists the candidates instead of picking one. While `dewey serve` holds the database lock, use the `dewey_promote` MCP tool instead.

## Trust Tiers

Dewey classifies all indexed content into five trust tiers, so agents can filter by how much to trust it.

| Tier          | Meaning                             | How Content Gets This Tier                                                                                  |
| ------------- | ----------------------------------- | ----------------------------------------------------------------------------------------------------------- |
| **Authored**  | Human-written content               | Disk, GitHub, web, and code sources (the default)                                                           |
| **Curated**   | Machine-extracted, quality-flagged  | Pages produced by `dewey curate` from configured knowledge stores                                           |
| **Validated** | Machine-generated, human-approved   | A promotion that has **merged**: the file says `tier: validated` and matches the default branch             |
| **Draft**     | Machine-generated, not yet reviewed | Learnings from `store_learning`, articles from `dewey compile`, and any `validated` claim that isn't proven |
| **Untrusted** | External or unverified content      | Sources configured with `trust_tier: untrusted` (inside `config:` in `sources.yaml`)                        |

**Git is the source of record.** Each teammate runs their own Dewey server with its own database, so the tier can't live in the database. Dewey re-derives it from git every time it indexes:

- **Validated requires a merged vouch.** A page under `compiled/` or `knowledge/` is `validated` only when its frontmatter says `tier: validated` _and_ the file matches the same file on the default branch. A local edit, an unmerged branch, or a stale fetch reads as `draft`, whatever the frontmatter claims.
- **Lowering works from anywhere.** A `tier: draft` declaration, or a `validity` of `stale-unverified`, `superseded`, or `historical`, lowers trust from any file or branch.
- **Learnings stay `draft`.** Files under `learning/` are always `draft`.
- **No git, no ref, no `validated`.** If the vault isn't a git repository or the default-branch ref can't be resolved, every `validated` claim reads as `draft` until you `git fetch` and run `dewey index`.
- **Recompiling demotes.** `dewey compile` writes regenerated articles as `draft`, so a changed article needs a new reviewed promotion. `store_compiled` refuses to overwrite a `validated` article.

The comparison ref is `origin/main` unless you set `default_branch_ref` (in the vault's `.uf/dewey/config.yaml` or the global config), `DEWEY_DEFAULT_BRANCH_REF`, or the git config key `dewey.defaultBranchRef`; the first one set wins. Comparison is offline: it uses your locally fetched ref. `dewey status` reports the resolved ref and how many files match it, and `dewey doctor` checks it. Upgrading from an older Dewey rewrites nothing: the next `dewey index` re-derives every compiled and curated page from git.

The `dewey_semantic_search_filtered` tool accepts a `tier` parameter, allowing agents to restrict searches to validated or authored content when reliability matters.

## Storing and Retrieving Learnings

Agents store learnings in Dewey using the `store_learning` MCP tool. Each learning is a natural language paragraph tagged for retrieval and classification.

Stored pages are readable right away, not just through semantic search. The read tools (`get_page`, `get_block`, `list_pages`, `search`, `find_by_tag`) see one live view of your vault files plus the learnings and compiled articles in Dewey's store, including pages stored this session with no restart. A vault file wins over a store page with the same name, and `reload` keeps store pages. Read store pages by their canonical names (`learning/<identity>`, `compiled/<tag>`) or by the bare name: `get_page` tries the exact name, then `compiled/<name>`, then `learning/<name>`. Other name-based reads (`get_links`, `traverse`, `get_whiteboard`, `bulk_update_properties`, `journal_range`) resolve names the same way; `similar` and `find_connections` still need the canonical name.

### Parameters

| Parameter     | Type       | Required | Description                                                                                                                            |
| ------------- | ---------- | -------- | -------------------------------------------------------------------------------------------------------------------------------------- |
| `information` | `string`   | Yes      | The learning text — a natural language paragraph describing the insight                                                                |
| `tag`         | `string`   | Yes      | A topic tag for grouping and retrieval (e.g., `authentication`, `gotcha`)                                                              |
| `category`    | `string`   | No       | Classification: `decision`, `pattern`, `gotcha`, `context`, or `reference`                                                             |
| `evidence`    | `string[]` | No       | Locators backing the learning: `<repo>:<path>`, `<repo>#<n>`, `learning/<identity>`, `session:<id>` (max 50, each max 512 characters)  |
| `validity`    | `string`   | No       | `current`, `stale-unverified`, `superseded`, or `historical`. Leave it out when unknown                                                |
| `supersedes`  | `string`   | No       | Identity of an existing learning this one replaces                                                                                     |
| `as_of`       | `string`   | No       | Pin to the code the learning was observed in, as `owner/repo@<sha>` or `repo@<sha>` (7-64 hex SHA). Defaults to the vault's git `HEAD` |

### Temporal Validity

Learnings record what code they were true against, so agents can tell a current fact from a stale one. These fields are stored in the learning's properties and markdown frontmatter and returned by every read tool:

- **`as_of`** is set automatically to `<repo>@<sha>`, the vault's repository and `HEAD` commit at storage time (uncommitted changes aren't represented). It's omitted when the vault isn't a git repository. A caller can pass its own `as_of` to pin the learning to the source it was observed in; a malformed value stores nothing. [Anchor checks](#dewey-lint) only run for pins to the vault's own repository.
- **`validity`** says whether the learning still holds. It is separate from the [trust tier](#trust-tiers): the tier says who vouched for a learning, validity says whether it is still true.
- **`supersedes` / `superseded_by`** link a learning to the one it replaces, both ways. Storing a learning with `supersedes` marks the target `superseded_by` the new one and `validity: superseded`. The target is never deleted, its tier doesn't change, and a learning can be superseded only once. To link two existing learnings after the fact, use the `supersede_learning` tool.

If two calls try to supersede the same learning at once, exactly one wins. The loser keeps its own learning and its `supersedes` claim, and its result carries a `supersedes_warning` naming the winning successor.

### Response

The tool returns a `{tag}-{YYYYMMDDTHHMMSS}-{author}` identity string (e.g., `gotcha-20260502T143022-alice`), which uniquely identifies the stored learning for future reference. The author component comes from the `DEWEY_AUTHOR` environment variable, then `git config user.name`, then `anonymous`. It is lowercased, special characters are stripped, spaces become hyphens, and it is cut to 64 characters.

> **Migration note**: Prior to v3.2.0, learning identities used a sequential format (`{tag}-{sequence}`, e.g., `gotcha-003`). Existing learnings in the old format are automatically re-ingested on startup — no manual migration is required. The old `tags` parameter is still accepted for backward compatibility.

### Search Result Metadata

When retrieving learnings via `dewey_semantic_search` or `dewey_semantic_search_filtered`, results include additional metadata fields:

| Field        | Description                                                                |
| ------------ | -------------------------------------------------------------------------- |
| `created_at` | Timestamp when the learning was stored                                     |
| `category`   | The learning's classification (if provided at storage)                     |
| `tier`       | The trust tier of the content (authored/curated/validated/draft/untrusted) |
| `validity`   | The learning's validity, when it has one                                   |
| `as_of`      | The commit the learning was pinned to, when it has one                     |

By default, `dewey_semantic_search` and `dewey_semantic_search_filtered` rank `superseded` results lower (similarity ×0.6) and `stale-unverified` results a little lower (×0.85). The similarity they report stays the raw value. Pass `ignore_validity: true` to rank by raw similarity alone. `dewey_semantic_search_filtered` also takes a `validity` filter; pages without a validity are excluded when it's set. `dewey_similar` returns `validity` and `as_of` but doesn't re-rank by them.

Use the `tier` parameter on `dewey_semantic_search_filtered` to filter results by trust level — for example, restricting to `authored` or `validated` content when making critical decisions.

## Publishing Knowledge Artifacts

`graph.db` can be rebuilt from your files, but the knowledge directories can't: `.uf/dewey/learnings/`, `compiled/`, and `knowledge/` hold the only copy of what agents learned. Keep runtime state (`graph.db` and its sidecars, `dewey.log`, `dewey.lock`, `cache/`) out of git, but don't ignore the knowledge directories. Publish them instead.

Knowledge tends to get stranded: in a working tree, a stash, or an unpushed commit. `dewey artifacts` (or the `/dewey-publish` command, which wraps it) collects it into a pull request behind a human approval gate:

```bash
# Find stranded artifacts: working tree, stashes, unpushed commits
dewey artifacts plan [--json]

# Publish an approved plan to a chore branch
dewey artifacts sync --plan FILE --approve [--approved-by ID] [--resolutions FILE]
```

- **`plan`** sweeps the working tree, git stashes, and unpushed commits without changing anything, drops identical copies, screens for credential-like content, and reports whether `.gitignore` needs a fix. It writes the plan to a private temp file and prints its path; `--json` also prints the plan.
- **`sync`** refuses to run without `--approve`. It writes the approved artifacts in a separate worktree on a `chore/dewey-artifacts-…` branch, commits them grouped by tag, and renders a PR body. `--approved-by` records the approver (default: `git config user.name`), and `--resolutions` picks between conflicting variants of the same artifact. Your own working tree is never touched; remove the worktree with `git worktree remove` once the PR is open.

When the plan finds `.uf/dewey/` ignored wholesale, `sync` also commits a narrow `.gitignore` fix that keeps runtime state ignored but lets the knowledge directories be committed. The credential screen catches common key formats and private keys before anything leaves your machine, but it's a heuristic: secret scanning on the PR is the second line of defence.

## Troubleshooting

Common issues and how to resolve them:

| Issue                  | Symptoms                                                                      | Resolution                                                                                                                                  |
| ---------------------- | ----------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------- |
| MCP server timeout     | OpenCode shows connection timeout                                             | Check `.gitignore` for large directories being indexed; run `dewey reindex`                                                                 |
| Ollama not running     | `dewey doctor` shows embedding layer ✗                                        | Run `ollama serve` or install Ollama (`brew install --cask ollama`)                                                                         |
| Model not pulled       | Semantic search returns no results; log shows "embedding model not available" | Run `ollama pull granite-embedding:30m`. Dewey continues in keyword-only mode until the model is available.                                 |
| Lock file conflicts    | "Another dewey instance is running"                                           | Only one `dewey serve` per vault; check for stale `.uf/dewey/dewey.lock`                                                                    |
| Low embedding coverage | Semantic search returns few results                                           | Run `dewey index` to generate embeddings for new content                                                                                    |
| Slow startup           | First `dewey serve` takes minutes                                             | Normal for large repos on first index; subsequent startups are near-instant. Check `.gitignore` to exclude `node_modules/`, `vendor/`, etc. |

If `dewey doctor` shows failures, start by addressing the ✗ items — each diagnostic section includes enough context to identify the root cause.

## Next Steps

- Read the [Dewey tool page](/docs/team/dewey/) for architecture details, query capabilities, and how each hero uses Dewey
- See [Common Workflows](/docs/getting-started/common-workflows/) for how Dewey provides context during the feature workflow
- Explore the role-specific guides to see how [developers](/docs/getting-started/developer/) and [testers](/docs/getting-started/tester/) each use Dewey
