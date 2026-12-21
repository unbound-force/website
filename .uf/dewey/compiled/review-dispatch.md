---
topic: review-dispatch
tier: draft
compiled_at: 2026-12-21T06:29:22Z
compiled_by: dewey-distill-auto
synthesis_model: gpt-6.2-sol
sources:
  - review-dispatch-20261208T143317-jay-flowers
  - review-dispatch-20261210T191106-jay-flowers
  - review-dispatch-20261211T192437-jay-flowers
  - review-dispatch-20261219T205336-jay-flowers
---

# review-dispatch

## Preserve deferred findings

When GitHub dismisses a review after new commits are pushed, its findings and replies leave the visible review record, so a deferral recorded only in a reply can resurface as an unaddressed finding on re-review. [review-dispatch-20261208T143317-jay-flowers] File a tracking issue before replying to a finding you intend to defer, then include the issue number and “Not changed in this PR” in the reply. [review-dispatch-20261208T143317-jay-flowers]

## Reconstruct PR head from the dispatch diff

In `unbound-force/website` PR-mode reviews, pre-flight gates run in a temporary detached worktree under `.uf/review-head/`, which is released before reviewers are dispatched. [review-dispatch-20261210T191106-jay-flowers] The main working tree remains at the PR base, so reading a changed file there shows its old content, not the proposed change. [review-dispatch-20261210T191106-jay-flowers] Once `.uf/review-head/` is gone, treat the diff in the dispatch prompt as authoritative for PR head: read the base files for context and mentally apply the diff. [review-dispatch-20261210T191106-jay-flowers]

## Gather evidence without delegating

Dispatched Divisor reviewers run at subagent depth 1, so the `Task` tool fails with “Subagent depth limit reached (1)” even when a tool footer suggests delegating to an explore agent. [review-dispatch-20261211T192437-jay-flowers] Use direct, read-only evidence gathering instead: bounded `Read` calls, targeted `Grep` patterns, and `db_query` with `substr()` and `instr()` to inspect windows of persisted tool output. [review-dispatch-20261211T192437-jay-flowers]

## Keep council dispatch documentation in sync

The adversary and the guard review every change, other review personas join when a change touches their area, and the content personas (envoy, herald, and scribe) never join the panel. [review-dispatch-20261219T205336-jay-flowers] When panel membership rules change, update all five pages together: `content/docs/reference/council-review-action.md`, the reviewer capabilities section of `content/docs/reference/config.md`, `content/docs/getting-started/code-review-tutorial.md`, `content/docs/getting-started/common-workflows.md`, and `content/docs/getting-started/council-review-action-tutorial.md`. [review-dispatch-20261219T205336-jay-flowers]
