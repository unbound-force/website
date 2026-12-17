---
title: "Replicator"
description: "Multi-agent coordination for AI coding agents — 53 MCP tools for work tracking, orchestration, and semantic memory."
lead: "Multi-agent coordination for AI coding agents."
date: 2026-04-06T00:00:00+00:00
draft: false
weight: 40
toc: true
---

## What Replicator Does

AI coding agents are powerful individually, but coordinating multiple agents on the same codebase requires structure — work tracking, file reservations, parallel orchestration, and shared memory. Replicator provides all of this as a single Go binary with zero runtime dependencies.

Replicator exposes 53 MCP tools over stdio JSON-RPC. AI agents (OpenCode, Claude Code, or any MCP-compatible client) connect to Replicator and gain access to work item tracking, inter-agent messaging, parallel task orchestration with git worktrees, and semantic memory via Dewey integration.

## Installation

### Homebrew (macOS)

```bash
brew install unbound-force/tap/replicator
```

### Go Install

```bash
go install github.com/unbound-force/replicator/cmd/replicator@latest
```

Requires Go 1.26.11 or later, the version Replicator's `go.mod` sets as of v0.8.0. Homebrew and the release binaries don't need Go.

### Binary Download

Download from [GitHub Releases](https://github.com/unbound-force/replicator/releases). Available for macOS (arm64), Linux (amd64, arm64).

### Build from Source

```bash
git clone https://github.com/unbound-force/replicator.git
cd replicator
make build
```

Requires Go 1.26.11 or later and `make`. The binary is placed at `bin/replicator`. Verify with `bin/replicator version`.

## MCP Tools (53)

Replicator exposes 53 tools via the [MCP protocol](https://modelcontextprotocol.io/) across four categories:

| Category       | Tools | Purpose                                                                 |
| -------------- | ----- | ----------------------------------------------------------------------- |
| **Hive**       | 11    | Work item tracking: create, query, update, close, epics, sessions, sync |
| **Swarm Mail** | 10    | Agent messaging: send, inbox, ack, file reservations                    |
| **Swarm**      | 24    | Orchestration: decompose, spawn, worktrees, progress, review, insights  |
| **Memory**     | 8     | Dewey proxy: store/find learnings, deprecated tool stubs                |

## CLI Commands

Replicator provides 9 subcommands for setup, monitoring, and diagnostics:

```bash
# Per-repo setup (creates .uf/replicator/ and syncs the agent kit into .opencode/)
replicator init

# Per-machine setup (creates ~/.config/swarm-tools/ + SQLite DB)
replicator setup

# Start MCP server (AI agents connect via stdio)
replicator serve

# List work items
replicator cells

# Check environment health
replicator doctor

# Activity summary
replicator stats

# Run preset analytics queries
replicator query cells_by_status

# Generate tool reference docs
replicator docs

# Version info
replicator version
```

## Per-Repo Setup (`replicator init`) {#per-repo-setup}

`replicator init` prepares a repository for Replicator. It creates `.uf/replicator/cells.json`, the repository's work-item state, and scaffolds the agent kit into `.opencode/`:

| Path                  | Contents                                                                                    |
| --------------------- | ------------------------------------------------------------------------------------------- |
| `.opencode/agents/`   | `coordinator.md`, `worker.md`, and `background-worker.md`                                   |
| `.opencode/commands/` | The `forge`, `forge-status`, `handoff`, `inbox`, and `org` commands                         |
| `.opencode/skills/`   | Six skills, including `forge-coordination` and `replicator-cli`, each in its own `SKILL.md` |
| `.opencode/dcp.jsonc` | Context-pruning configuration with protect-tag support                                      |

The directories are plural: `.opencode/commands/` and `.opencode/skills/`. Early releases wrote `.opencode/command/` and `.opencode/skill/`, and `init` doesn't move or remove those directories, so delete them and update any references to the singular paths. Every scaffolded skill carries both `name:` and `description:` frontmatter, which OpenCode needs to register a skill. Skills from early releases lacked `name:` and failed with "Skill not found"; re-running `replicator init` writes fixed copies to `.opencode/skills/`.

### Re-running `init`

`init` is safe to run again. The agent kit files are managed mirrors of the content built into the `replicator` binary, so each run syncs them:

- missing files are created;
- files identical to the built-in content are skipped;
- files that differ are updated to the built-in content, which discards local edits.

If you've customized kit files on purpose, run `replicator init --skip-existing`. It keeps every existing file and only creates missing ones. `--force` is deprecated: it's still accepted, but it does nothing, because syncing is now the default.

`cells.json` is only ever created when missing, and `dcp.jsonc` is created when missing or updated only when it lacks protect-tag support. Syncing uses the content of the installed binary, so upgrade Replicator to pick up newer kit files.

## Connecting an AI Agent

Add Replicator to your `opencode.json`:

```json
{
  "mcp": {
    "replicator": {
      "type": "stdio",
      "command": "replicator",
      "args": ["serve"]
    }
  }
}
```

For Claude Code, add to `mcp_servers` in your config:

```json
{
  "mcp_servers": {
    "replicator": {
      "command": "replicator",
      "args": ["serve"]
    }
  }
}
```

## Architecture

Replicator is a single Go binary (~15MB) with <50ms startup time. It uses SQLite (WAL mode) for persistent storage and communicates with AI agents via stdio JSON-RPC.

```text
AI Agent (OpenCode, Claude)
  └── stdin/stdout → MCP Server (stdio JSON-RPC)
                       └── Tool Registry (53 tools)
                             └── Domain Logic (hive, swarm, mail)
                                   ├── SQLite (WAL mode)
                                   ├── HTTP proxy → Dewey (semantic memory)
                                   └── os/exec → Git (worktrees)
```

## Heritage

Go rewrite of cyborg-swarm, originally forked from [swarm-tools](https://github.com/joelhooks/swarm-tools) by [Joel Hooks](https://github.com/joelhooks).

## Links

- [GitHub Repository](https://github.com/unbound-force/replicator)
- [License: MIT](https://github.com/unbound-force/replicator/blob/main/LICENSE)
