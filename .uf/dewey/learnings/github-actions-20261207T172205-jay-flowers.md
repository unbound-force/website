---
tag: github-actions
author: jay-flowers
category: gotcha
created_at: 2026-12-07T17:22:05Z
identity: github-actions-20261207T172205-jay-flowers
tier: draft
as_of: "website@b939d8078a09ba57996287d83f967138ad59e8cc"
---

GitHub Actions automatically disables `schedule`-triggered workflows after 60 days of repository inactivity, silently stopping unattended automations. Weekly/monthly triggers should document this lifecycle behavior and rely on `workflow_dispatch` (or a keepalive) as the recovery lever.
