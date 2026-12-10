---
tag: website-docs
author: jay-flowers
category: pattern
created_at: 2026-12-10T19:11:07Z
identity: website-docs-20261210T191107-jay-flowers
tier: draft
as_of: "website@5f52eb37a3f702118da5d335e60bd25fa668effe"
---

UF website terminology governance: the two spec-driven workflows each own a distinct artifact noun — Speckit artifacts are "specs" (specs/NNN-name/, validated by spec.md) and OpenSpec artifacts are "changes" (openspec/changes/name/). When auditing site prose, flag any sentence that attaches one artifact noun to both workflow names (e.g., "Speckit and OpenSpec changes") or the wrong noun to a workflow, and prefer the distributed fix that gives each workflow its own noun ("Speckit specs and OpenSpec changes"), matching contributing/_index.md's tier table and common-workflows.md branch handling. Note: generic uses like "Speckit or OpenSpec changes are delegated to their entry commands" (changes = work items, not artifact vocabulary) are not violations.
