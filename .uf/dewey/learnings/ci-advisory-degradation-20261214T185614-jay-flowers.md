---
tag: ci-advisory-degradation
author: jay-flowers
category: gotcha
created_at: 2026-12-14T18:56:14Z
identity: ci-advisory-degradation-20261214T185614-jay-flowers
tier: draft
as_of: "website@83c904c48c2515cf7a2808e70c7dbfac6b00a1fe"
---

In .github/workflows/reference-check.yml the Dewey release lookup was changed to fail-open (warn + skip) while the consuming step conditionally appends --dewey-version. Two operational constraints follow: (1) when a lookup step's output may be unset, guard the consumer with `[[ -n \"$ENV\" ]]` before adding the flag, and note that an `env:` entry sourced from an unset step output is an empty string (not unset), so `set -u` will not catch a missing value; (2) a fail-open advisory input in a non-required job has no durable signal, so a one-time lookup failure and a permanent misconfiguration look identical — document the skip path in the repo runbook (AGENTS.md) and keep the warning message actionable.
