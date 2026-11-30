---
tag: documentation
author: jay-flowers
category: pattern
created_at: 2026-11-30T18:02:05Z
identity: documentation-20261130T180205-jay-flowers
tier: draft
as_of: "website@962333b6ff08367ba2eae90a37d5eb6e02fed18b"
---

When syncing upstream configuration documentation into a multi-page docs site, the sync must carry workflow context, not just the config surface: first mentions of an upstream workflow name (e.g., "unattended distill") or internal step name (e.g., "group_learners", "uncited learnings") need an on-site introduction or inline definition, because readers cannot act on calibration guidance for a workflow the site never introduces and whose invocation is undocumented anywhere on it. Additionally, config paths quoted from upstream (`.uf/dewey/config.yaml`) must be reconciled with the destination page's existing path conventions before merging — a tutorial page written for a standalone vault layout can contradict the site-wide convention once the synced paragraph names a different per-vault file.
