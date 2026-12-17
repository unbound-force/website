---
tag: ci-cd
author: jay-flowers
category: gotcha
created_at: 2026-12-17T15:34:14Z
identity: ci-cd-20261217T153414-jay-flowers
tier: draft
as_of: "website@2ff8793bbf743a6e741dbdd4553273ef872e37f4"
---

A newly added GitHub Actions guard workflow enforces nothing until its check is registered as a required status check. Cross-workflow `needs` is impossible, so a standalone guard cannot be folded into an existing required-check aggregation job that lives in another workflow file — the registration must happen either in branch-protection config (e.g., safe-settings/repos/<repo>.yml required checks) or by moving the guard job into the same workflow file as the aggregator. Auto-merge waits only on required checks, so a failing-but-optional guard is silently bypassed on automated lanes (e.g., machine-generated learnings PRs where reviewers never see file contents). When adding a guard workflow, ship the required-check registration in the same change, or document the staged rollout explicitly in the workflow header.
