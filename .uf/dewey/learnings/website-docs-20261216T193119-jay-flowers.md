---
tag: website-docs
author: jay-flowers
category: pattern
created_at: 2026-12-16T19:31:19Z
identity: website-docs-20261216T193119-jay-flowers
tier: draft
as_of: "website@53cdd447af083de2810a87d0761518a844d0b1a9"
---

Website documentation claims about uf behavior verify well against Dewey-indexed upstream artifacts: openspec/changes/<change>/ requirements, design docs, and the uf CHANGELOG pin the exact seeded-file semantics. Examples confirmed this way: reviewer-capabilities-init-survival (issue #884) reclassified .uf/reviewer-capabilities.yaml to project-owned (seeded once, survives plain re-init, reset only by --force) and landed before v0.22.0; RD-FR-004 pins risk-augmentation adjacency (lightweight→standard, standard→heavy, heavy→standard; adversary for security-sensitive changes, architect above 500 lines); RD-FR-009 adds per_run_timeout_ceiling_seconds and per_run_timeout_tiers with a 1800s schema ceiling; the seeded per_run_timeout_seconds: 1200 is the D11-authorized value while 600 is the omit-key default; matrix mode keys are spec/triage/feedback/code (a matrix "specs" key is invalid — command mode "specs" normalizes to matrix "spec"). Reviewing website docs against these artifacts is faster and more reliable than spot-checking binaries.
