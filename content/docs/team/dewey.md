---
title: "Dewey"
description: "Dewey is the semantic knowledge layer for the Unbound Force swarm — structured graph traversal plus vector-based semantic search for AI agent context."
lead: "The semantic knowledge layer that gives every hero cross-repository context."
date: 2026-03-25T00:00:00+00:00
draft: false
weight: 70
toc: true
---

## What Dewey Does

Dewey is a per-repository MCP server that provides AI agent personas with unified knowledge retrieval. It combines two complementary search modes into a single service:

- **Structured queries** — keyword search, tag lookup, wikilink traversal, and property queries against a knowledge graph built from your repository's Markdown files
- **Semantic queries** — vector-based similarity search that finds conceptually related content even when different terminology is used

Together, these modes let agents start with a vague concept ("authentication timeout issues") and progressively refine their understanding through structured navigation — discovering related specifications, past decisions, and connected documentation they did not know to ask for.

Dewey runs locally as an MCP server alongside your AI coding environment. It persists its indexes to a SQLite database (`.uf/dewey/graph.db`), so subsequent sessions load near-instantly from the persistent index instead of rebuilding from scratch. No data leaves your machine — the embedding model runs locally via Ollama.

### The graphthulhu Relationship

Dewey is a hard fork of graphthulhu, an Obsidian-compatible MCP knowledge graph server created by Max Skridlevsky. Dewey preserves every MCP tool that graphthulhu exposes and adds:

- **Persistent storage** — indexes survive across sessions instead of rebuilding from scratch
- **Semantic search** — vector embeddings via locally-run Ollama models
- **Pluggable content sources** — GitHub API, web crawl, and local disk (graphthulhu only indexes local Markdown)
- **Incremental updates** — only changed files are re-indexed, not the entire corpus

Existing agent configurations that use graphthulhu can migrate to Dewey by changing the MCP server name in their configuration. No agent prompt changes are required for existing functionality.

## Query Capabilities

Dewey exposes 55 MCP tools across 17 categories; 48 of them work with the default Obsidian backend, and the other 7 need Logseq. For knowledge retrieval, agents primarily use 9 query tools across two search modes.

### Structured Queries

Inherited from graphthulhu, these tools provide precise, deterministic retrieval:

| Tool               | What It Does                                                                                                                                                                                                                         |
| ------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `search`           | Full-text keyword search across all indexed content. Hyphenated and snake_case terms also match by component (`KB-REVIEW-ADJUD` finds `KB REVIEW ADJUD 01`), after exact matches. Optional `source_id` / `has_tag` scope the results |
| `find_by_tag`      | Find pages by tag values with child tag hierarchy support. Optional `source_id` keeps one source's pages                                                                                                                             |
| `query_properties` | Structured queries against YAML frontmatter properties (eq, contains, gt, lt)                                                                                                                                                        |
| `get_page`         | Retrieve the full block tree of a specific document. A bare name also finds `compiled/<name>` and `learning/<name>`                                                                                                                  |
| `traverse`         | Follow wikilinks to discover relationships between documents via BFS path-finding                                                                                                                                                    |
| `find_connections` | Discover direct links, shortest paths, and shared connections between pages                                                                                                                                                          |

The `source_id` and `has_tag` scopes have the same meaning as in `dewey_semantic_search_filtered`. They need Dewey's persistent store; without one, the tool returns an error rather than unscoped results.

### Semantic Queries

New in Dewey, these tools use vector embeddings for conceptual similarity:

| Tool                             | What It Does                                                                                                                                                                                   |
| -------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `dewey_semantic_search`          | Find documents semantically similar to a natural language query. Superseded and stale-unverified learnings rank lower unless `ignore_validity: true`; optional `source_id` / `has_tag` filters |
| `dewey_similar`                  | Given a document ID, find the most similar documents in the index; optional `source_id` / `has_tag` scope the results                                                                          |
| `dewey_semantic_search_filtered` | Semantic search filtered by source, properties, tier, or validity, with the same validity ranking                                                                                              |

### Knowledge Management

New in Dewey v3.0.0, these tools manage the knowledge lifecycle:

| Tool                | What It Does                                                                                                                      |
| ------------------- | --------------------------------------------------------------------------------------------------------------------------------- |
| `compile`           | Cluster stored learnings by topic and synthesize them into current-state articles via LLM                                         |
| `curate`            | Extract structured knowledge items from indexed sources into configured knowledge stores                                          |
| `lint`              | Detect quality issues: stale decisions, uncompiled learnings, embedding gaps, contradictions, citation coverage, and anchor drift |
| `promote`           | Mark a compiled or curated page `validated` via a frontmatter edit that counts once its PR merges                                 |
| `store_compiled`    | Persist a compiled article synthesized by an agent, with provenance tracking and embeddings                                       |
| `verify_candidates` | Check the promotion queue's evidence against git before a human decides; read-only                                                |

### Learning

These tools manage individual learnings and the index:

| Tool                 | What It Does                                                                                                  |
| -------------------- | ------------------------------------------------------------------------------------------------------------- |
| `store_learning`     | Store a learning with a required tag and optional category, evidence, validity, `supersedes`, and `as_of` pin |
| `supersede_learning` | Record a confirmed supersession between two existing learnings, in both directions                            |

### Combined Queries

The most powerful retrieval pattern combines both modes:

1. **Semantic search** to discover broadly relevant content: "authentication timeout issues"
2. **Property filter** to narrow by source: `source = "github"` AND `repo = "gaze"`
3. **Graph traversal** to explore relationships: follow wikilinks from the discovered documents to find connected specifications

This pattern enables agents to start with a vague concept and progressively refine their understanding through structured navigation.

## Content Sources

Dewey indexes content from four pluggable source types. Each source implements a common interface, so adding new source types (Confluence, Notion, S3) is a matter of implementing the interface — not modifying core indexing logic.

### Local Disk

The foundational source, inherited from graphthulhu. Indexes all Markdown files in the repository, including hidden directories (`.opencode/`, `.specify/`). Files are watched for changes in real time via fsnotify — when you save a file, Dewey re-indexes only the changed content using SHA-256 content hashing for change detection.

### GitHub API

Fetches issues, pull requests, READMEs, and documentation directories from whitelisted repositories in your GitHub organization. This provides cross-repository context that is impossible with a single-repo knowledge graph. Authentication uses the `gh` CLI's existing credentials.

### Web Crawl

Fetches and indexes documentation from toolstack websites — Go standard library docs, framework documentation, tool references. Crawls respect `robots.txt`, impose configurable rate limiting, and cache content locally. HTML is converted to Markdown for consistent indexing.

### Code

Go AST parsing extracts function signatures, CLI commands, MCP tool registrations, and package documentation directly from Go source files. This gives agents access to the actual API surface of Go projects without relying on external documentation. Code sources are configured in `sources.yaml` with the type `code` and a path to the Go module root.

See the [getting-started guide](/docs/getting-started/knowledge/#configure-content-sources) for YAML configuration examples for each source type.

## Embedding Model

Dewey uses [IBM Granite Embedding](https://www.ibm.com/granite/docs/models/embedding/) for vector embeddings — a 63 MB model that runs locally via Ollama.

| Attribute           | Value                                                       |
| ------------------- | ----------------------------------------------------------- |
| **Developer**       | IBM Research                                                |
| **License**         | Apache 2.0                                                  |
| **Training data**   | Permissibly licensed public datasets with full transparency |
| **Model size**      | 30M parameters (63 MB)                                      |
| **Context window**  | 512 tokens                                                  |
| **Load time**       | 1-2 seconds on Apple Silicon                                |
| **Embedding speed** | ~10-50 ms per chunk                                         |

Enterprise licensing provenance matters. Granite's training data is fully disclosed and permissibly licensed — there are no questions about whether the model was trained on proprietary or restricted content. This is a deliberate choice for organizations where licensing provenance is a compliance requirement.

The embedding model is configurable. Dewey supports pluggable providers — **Ollama** for local execution, **Vertex AI** for cloud-hosted inference, and any **OpenAI-compatible gateway**. While Granite via Ollama is the recommended default, teams can swap to any compatible embedding model. See the [provider configuration guide](/docs/getting-started/knowledge/#provider-configuration) for setup details.

To configure the default Ollama provider, edit `.uf/dewey/config.yaml`:

```yaml
embedding:
  provider: ollama
  model: granite-embedding:30m
  max_chunk_chars: 12288 # Maximum chunk size for embedding (default: 12288)
  # Alternative: granite-embedding:278m for multilingual content
```

The `max_chunk_chars` field controls the maximum number of characters per chunk when generating embeddings. The default value of 12288 is suitable for most use cases. This value can also be overridden via the `DEWEY_CHUNK_MAX_CHARS` environment variable.

A future Dewey release will update the default embedding model to IBM Granite Embedding R2, which offers improved retrieval accuracy. The current `granite-embedding:30m` model remains fully supported and functional. When R2 becomes available on Ollama, `dewey doctor` will display an informational advisory suggesting the upgrade.

Whenever the embedding model changes, recalibrate the distill grouping values too: `distill.similarity_threshold` and `distill.tie_margin` in `config.yaml` are calibrated to how the model spreads cosine similarities. See [Distill Grouping Calibration](/docs/tutorials/dewey-provider-configuration/#distill-grouping-calibration) in the provider configuration guide for defaults, valid ranges, and resolution order.

## How Heroes Use Dewey

Every hero in the swarm benefits from Dewey, but in different ways. Dewey is always optional — all heroes function without it, falling back to direct file reads and CLI queries.

| Hero                                             | Role             | How They Use Dewey                                                                             |
| ------------------------------------------------ | ---------------- | ---------------------------------------------------------------------------------------------- |
| [Cobalt-Crush](/docs/getting-started/developer/) | Developer        | Toolstack API documentation, implementation patterns from other repos, related spec artifacts  |
| [Gaze](/docs/getting-started/tester/)            | Tester           | Quality patterns across repos, CRAP score baselines, known failure modes for similar code      |
| [The Divisor](/docs/team/the-divisor/)           | Reviewer Council | Convention pack context enriched with framework docs, recurring review findings across the org |

## Next Steps

- Follow the [Dewey getting-started guide](/docs/getting-started/knowledge/) for installation and configuration
- Browse the [Dewey project page](/docs/projects/dewey/) for version history and key features
- See [Common Workflows](/docs/getting-started/common-workflows/) for how Dewey provides context during the feature workflow
