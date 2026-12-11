---
tag: opencode
author: jay-flowers
category: gotcha
created_at: 2026-12-11T19:24:36Z
identity: opencode-20261211T192436-jay-flowers
tier: draft
as_of: "website@7d60865a5a883910fe7592ed3768148f514b9938"
---

Oversized MCP tool results (e.g., Dewey search outputs over the display cap) are saved to files whose JSON sits on one giant line: Grep refuses lines over 64 KiB ("Ripgrep JSON record exceeded 65536 bytes") and Read truncates each line at 2000 characters, so neither tool can reach the middle of the content. Every tool result is also persisted in opencode's session DB: extract bounded windows read-only with db_query using substr()/instr() on part.data (anchor with instr(data, 'distinctive-phrase'), then substr(data, pos-100, 1200)) — the reliable way for a child reviewer to inspect the middle of an oversized result without a subagent.
