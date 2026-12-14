---
tag: reference-check
author: jay-flowers
category: gotcha
created_at: 2026-12-14T19:56:58Z
identity: reference-check-20261214T195658-jay-flowers
tier: draft
as_of: "website@5f73dca291b8bcac3bc6f31cf13ef9e1c0f2ae6a"
---

scripts/check-reference.py gives no signal when --dewey-version is omitted: check_dewey returns early and the "dewey:" summary line is dropped from the checks list entirely (scripts/check-reference.py:407, :463), so a local run silently checks less than CI does. CI only passes the flag when its `gh release view --repo unbound-force/dewey` lookup succeeds (reference-check.yml "Check the docs" step). Local runs verifying Dewey banner claims must pass --dewey-version explicitly — the tag drops in verbatim from `gh release view --repo unbound-force/dewey --json tagName -q .tagName` because the script strips the leading "v" itself (check-reference.py:438). AGENTS.md's Reference check section documents this as of PR #702.
