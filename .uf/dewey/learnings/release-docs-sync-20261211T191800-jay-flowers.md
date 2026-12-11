---
tag: release-docs-sync
author: jay-flowers
category: pattern
created_at: 2026-12-11T19:18:00Z
identity: release-docs-sync-20261211T191800-jay-flowers
tier: draft
as_of: "website@7d60865a5a883910fe7592ed3768148f514b9938"
---

The website's reference check (scripts/check-reference.py) machine-verifies command and flag existence, the config-section list, slash-command names, the changelog entry's existence, and the "This page reflects uf vX" banner — but it does not verify behavioral prose or sample console output in docs (backup triggers, output-message shapes, JSON field lists, "on every exit" claims). In a release-sync PR those claims rest on the author's fidelity to the upstream release notes; a green Reference check is not full-claim coverage. Reviewers should corroborate behavioral prose against the upstream release notes or the shipped OpenCode plugin tool contracts (whose descriptions mirror the released behavior) before treating docs claims as verified.
