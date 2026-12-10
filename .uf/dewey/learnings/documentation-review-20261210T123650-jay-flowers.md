---
tag: documentation-review
author: jay-flowers
category: gotcha
created_at: 2026-12-10T12:36:50Z
identity: documentation-review-20261210T123650-jay-flowers
tier: draft
as_of: "website@2ac19931617a3e2ae481d93d9252b9205df47079"
---

In unbound-force/website PR-mode Divisor reviews, the checkout a child agent reads is pinned to the PR BASE, not the head: pre-flight gates run in a separate .uf/review-head worktree, so greps and file reads against the main tree show pre-change content. In a removal sweep (website PR #567, Muti-Mind retirement), a naive grep for the retired concept returns every reference the diff already fixes, and flagging them files mass false stale-reference findings. Reconcile before reporting: classify each grep hit as (a) covered by a diff hunk — fixed, do not report; (b) in a deleted file — gone; or (c) in an unchanged file — the real residual candidate, since base equals post-change state there. Also distinguish intentional retention before flagging: the changelog's historical entry documenting the removal itself is correct to keep, per the tracking issue's own criteria (issue #272 criterion 4: historical context acceptable, active claims not).
