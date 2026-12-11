---
tag: docs-release-sync
author: jay-flowers
category: gotcha
created_at: 2026-12-11T19:18:01Z
identity: docs-release-sync-20261211T191801-jay-flowers
tier: draft
as_of: "website@7d60865a5a883910fe7592ed3768148f514b9938"
---

scripts/check-reference.py validates commands, flags, config section names, slash-command names, changelog entry presence, and version banners — but not behavioral prose such as sample command outputs, backup triggers, or when-does-X-happen claims. A green Reference check on a release-sync PR therefore does not verify prose behavior claims. When one behavior is written up on multiple pages (changelog, reference, tutorial), carry out a deliberate reconciliation pass so a general-policy statement on one page (config.md: "whenever it changes an existing file") cannot drift from an instance-specific statement on another (changelog/tutorial: backup tied to the workflow-section removal) — the checker cannot catch that class of drift, and each page was presumably written from the same release notes independently.
