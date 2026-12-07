---
tag: ci-maintenance
author: jay-flowers
category: pattern
created_at: 2026-12-07T17:22:06Z
identity: ci-maintenance-20261207T172206-jay-flowers
tier: draft
as_of: "website@b939d8078a09ba57996287d83f967138ad59e8cc"
---

A vendored copy of a cross-repo workflow template (copied from an upstream .example file and then diverged) should record the upstream commit/version and explicitly list intentional divergences (e.g., cron hour, header text) in its header. Removing a scaffold sha256 marker is correct for a user-owned diverged file, but without upstream provenance a later contract change in the template drifts silently.
