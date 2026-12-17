---
title: "The Team"
description: "Meet the Unbound Force heroes — three AI agent personas that form a superhero-themed software engineering swarm."
lead: "Meet the three hero personas and the infrastructure that powers the swarm."
date: 2026-02-23T00:00:00+00:00
draft: false
weight: 10
toc: true
---

![The Unbound Force — A.G.I. Development Squad](/images/team/the-unbound-force.jpeg)

## Meet the Heroes

Unbound Force is a superhero-themed AI agent swarm where each persona represents the pinnacle archetype of their role. These are not just instruction files — they can include LSP servers, MCP servers, tooling, tasks, commands, plugins, and other technologies that enable each hero to do their job.

### [Cobalt-Crush](/docs/team/cobalt-crush/) — Developer

_The Engineering Core and Adaptive Implementation Engine._ Cobalt-Crush translates requirements into robust, scalable software. They operate within a tight feedback loop with Gaze and The Divisor, turning abstract requirements into concrete, high-quality code with minimal overhead.

### [Gaze](/docs/team/gaze-tester/) — Tester

_The Quality Sentinel and Predictive Validation Engine._ Gaze protects the product's integrity through proactive, continuous validation. They go beyond reactive testing to predictive analysis, ensuring quality is built in rather than inspected on.

### [The Divisor](/docs/team/the-divisor/) — PR Reviewer Council

_The Architectural Conscience and Code Integrity Guardian._ The Divisor operates as a council of canonical sub-personas — six review personas (The Guard, The Architect, The Adversary, The Operator (SRE), The Tester, and The Curator) providing comprehensive, multi-faceted validation of every code submission, and three content-creation personas (The Scribe, The Herald, and The Envoy) that support documentation and communications but never join the review panel.

### Retired: Muti-Mind — Product Owner

Muti-Mind, the Vision Keeper, was retired in uf v0.20.0 along with the `mutimind` CLI ([unbound-force/unbound-force#565](https://github.com/unbound-force/unbound-force/issues/565)). Requirements intake now belongs to [intake-kit](https://github.com/unbound-force/intake-kit), a CUE-validated PRD authoring and review system described on the [Vision](/docs/vision/#what-unbound-force-is) page. Backlog tracking happens in GitHub issues, in [Speckit](https://github.com/github/spec-kit) specs, and in [OpenSpec](/docs/getting-started/common-workflows/#bug-fix-tactical) changes.

### Retired: Mx F — Manager

Mx F, the Flow Facilitator, was retired in uf v0.20.0 along with the `mxf` CLI ([unbound-force/unbound-force#566](https://github.com/unbound-force/unbound-force/issues/566)). Its metrics work belongs to the infrastructure layer that [FullSend](/docs/roadmap/#fullsend-byoa-integration) provides, and its coaching and pipeline integration were never built.

## Infrastructure

Beyond the three hero personas, the swarm relies on infrastructure tools that provide shared capabilities to all heroes.

### [Dewey](/docs/team/dewey/) — Semantic Knowledge Layer

Dewey is the knowledge backbone of the swarm — a per-repository MCP server that combines structured knowledge graph traversal with vector-based semantic search. It indexes local Markdown files, GitHub issues and PRs from across the organization, and toolstack documentation from the web. Every hero uses Dewey for context retrieval, and every hero functions without it — Dewey is an enhancement, not a dependency.
