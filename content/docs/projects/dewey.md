---
title: "Dewey"
description: "Semantic knowledge retrieval for AI agents — structured graph traversal plus vector-based semantic search across local files, GitHub, and web documentation."
lead: "Semantic knowledge retrieval for AI agents."
date: 2026-03-26T00:00:00+00:00
draft: false
weight: 30
toc: true
---

## What Dewey Does

AI agents make better decisions when they have better context. Dewey is an MCP server that gives agents unified access to your organization's knowledge — local Markdown files, GitHub issues and PRs, and web documentation — through both structured graph queries and vector-based semantic search.

A search for "authentication timeout" finds an issue titled "login session expiry" because Dewey understands meaning, not just keywords. Agents start with a vague concept and refine their understanding through structured navigation, discovering related specifications, past decisions, and connected documentation they did not know to ask for.

Dewey is a hard fork of graphthulhu, building on its knowledge graph foundation and adding persistent storage, semantic search, and pluggable content sources. Dewey now provides 55 MCP tools across 17 categories; 48 of them work with the default Obsidian backend.

## Installation

```bash
# macOS (Homebrew)
brew install --cask unbound-force/tap/dewey

# Install Ollama and pull the embedding model
brew install --cask ollama
ollama pull granite-embedding:30m
```

On Linux (Fedora, RHEL, CentOS), download the `.rpm` package from the [Releases page](https://github.com/unbound-force/dewey/releases) and install with `dnf`:

```bash
sudo dnf install ./dewey_<version>_linux_amd64.rpm
```

RPM packages are available for both `amd64` and `arm64` architectures. The binary installs to `/usr/bin/dewey`.
Or install from source:

```bash
go install github.com/unbound-force/dewey/v3@latest
```

## Key Features

### 55 MCP Tools Across 17 Categories

Dewey exposes 55 MCP tools, in 17 categories. Dewey reads one of two backends: an Obsidian vault, which it reads as Markdown files on disk and uses by default, or a running Logseq app, through Logseq's HTTP API (`dewey serve --backend logseq`). Seven tools are Logseq-only: 3 flashcard tools, 2 whiteboard tools, `query_datalog`, and `get_references`. That leaves 48 for the default Obsidian backend. The categories: navigation, search, analysis, writing, decisions, journals, flashcards, whiteboards, semantic search, indexing, learning, compile, lint, promote, curate, verifying promotion candidates (`verify_candidates`), and distill automation. Agents use these tools through the standard MCP protocol — no custom integrations required.

### Semantic Search

Vector-based similarity search using IBM Granite embeddings (30M parameters, 63 MB, Apache 2.0). Finds conceptually related content even when different terminology is used. Runs locally via Ollama — no data leaves your machine. The maximum chunk size for embedding is configurable via the `DEWEY_CHUNK_MAX_CHARS` environment variable or the `embedding.max_chunk_chars` config field (default: 12288 characters). A future Dewey release will update the default embedding model to Granite Embedding R2 for improved retrieval accuracy.

### Four Content Source Types

- **Local disk** — indexes all Markdown files in your repository with real-time file watching
- **GitHub API** — fetches issues, PRs, READMEs, and documentation from whitelisted repositories
- **Web crawl** — indexes documentation from toolstack websites with robots.txt compliance and local caching
- **Code** — Go AST parsing to extract function signatures, CLI commands, MCP tool registrations, and package documentation from Go source files

### Pluggable Embedding and Synthesis Providers

Dewey supports multiple AI providers for both embedding and synthesis operations. Choose between Ollama (local, privacy-preserving), Vertex AI (cloud, Google Cloud Platform), and any OpenAI-compatible gateway such as OpenRouter, LiteLLM, or vLLM, depending on your requirements. Provider configuration is per-vault in `config.yaml`, with a global configuration fallback at `~/.config/dewey/config.yaml`. See the [getting-started guide](/docs/getting-started/knowledge/) for setup instructions.

### Persistent SQLite Index

Indexes persist to `.uf/dewey/graph.db` across sessions. Subsequent startups load from the persistent index and only re-process changed files — startup is near-instant after the first index.

### Content Sanitization

When indexing content from untrusted sources, Dewey applies a 4-layer sanitization pipeline: injection pattern scanning, content hash drift detection, Markdown structure validation, and size anomaly detection. Each content source can be configured with a `sanitize_mode` (warn, strict, or off) and `trust_tier` in `sources.yaml`. Findings are surfaced by `dewey doctor` and `dewey lint`.

### Graceful Degradation

Dewey is an enhancement, not a requirement. Every hero in the swarm functions without Dewey, falling back to direct file reads. Semantic search requires Ollama; structured graph queries work without it.

### Curated Knowledge Stores

The `dewey curate` command extracts structured knowledge from indexed sources into named knowledge stores. Configure knowledge stores in `.uf/dewey/knowledge-stores.yaml` to name which indexed sources to curate, and Dewey writes the results at the `curated` trust tier. Background curation runs automatically during `dewey serve`, keeping curated articles current as new content arrives.

### Knowledge Lifecycle

Dewey does not just store knowledge — it actively curates it. Three commands manage the lifecycle of stored learnings:

- **Compile** (`dewey compile`) — clusters stored learnings by topic and synthesizes them into current-state articles using an LLM. Raw learnings are an append-only event log; compiled articles are materialized views rebuilt from those learnings whenever new information arrives.
- **Lint** (`dewey lint`) — scans the knowledge base for quality issues: stale decisions, uncompiled learnings, embedding gaps, and contradictions between sources. Some issues are mechanically fixable; others require compilation or human judgment.
- **Promote** (`dewey promote`) — marks a compiled article or curated page `validated` by editing its frontmatter on the current branch. The change counts only after its pull request merges to the default branch, so a human reviews every promotion. Learnings are never promotable. See [Trust Tiers](/docs/getting-started/knowledge/#trust-tiers).

This lifecycle means Dewey's knowledge base improves over time. Each session adds raw learnings; compilation distills them into coherent articles; linting catches quality issues before they propagate; and promotion marks reviewed content so agents can filter for it.

Two commands run this lifecycle as a pipeline. `/dewey-distill` walks through lint, compile, curate, verify, and promote interactively, stopping for a human to choose the scope and the pages to promote. `/dewey-distill-auto` runs unattended from any scheduler: it groups uncited learnings into themes and opens a rolling review PR per theme, which a human merges by default. See [Distilling Knowledge with Dewey](/docs/getting-started/knowledge-distill/).

## Workflow Impact

Dewey's semantic context lets [`/uf.unleash`](/docs/getting-started/common-workflows/#autonomous-pipeline-unleash) resolve most clarification questions on its own. During the clarify step, it searches Dewey for each open question about the specification -- past specifications, GitHub issues from across the organization, and toolstack documentation -- and asks you only the questions Dewey cannot answer. Without Dewey, every clarification question comes to you.

At the end of a run, `/uf.unleash` stores what it learned in Dewey, so later runs start with that context.

## Architecture

Dewey runs as an MCP server alongside your AI coding environment. It combines:

- **Knowledge graph** — in-memory graph built from Markdown files with wikilink, tag, and property relationships
- **SQLite persistence** — pages, blocks, links, and embeddings stored in `.uf/dewey/graph.db`
- **Pluggable embedding providers** — IBM Granite model generates vector embeddings for semantic similarity search. Dewey supports Ollama (local, privacy-preserving), Vertex AI (cloud), and OpenAI-compatible gateways as embedding and synthesis providers
- **Pluggable sources** — content source interface supports disk, GitHub, web crawl, and code with configurable refresh intervals

## Learn More

- [Getting Started Guide](/docs/getting-started/knowledge/) — install, configure sources, and integrate with OpenCode
- [Dewey Team Page](/docs/team/dewey/) — query capabilities, embedding model details, and how each hero uses Dewey
- [GitHub Repository](https://github.com/unbound-force/dewey) — source code, issues, and releases
