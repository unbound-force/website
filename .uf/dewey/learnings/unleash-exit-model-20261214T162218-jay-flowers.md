---
tag: unleash-exit-model
author: jay-flowers
category: context
created_at: 2026-12-14T16:22:18Z
identity: unleash-exit-model-20261214T162218-jay-flowers
tier: draft
as_of: "website@dd573d10711972be1da772a0452379948c0a3f3d"
---

/uf.unleash's "five exit points" count covers only judgment exits. The command also stops on failure paths outside that list — a failed parallel worker (implement-worker-failed exit variant), planner failure, and tier-routing blocks — each with its own actionable exit message. Website docs stating the count should carry the "where human judgment is required" qualifier (the reference page in PR #679 dropped it while the three blog/architecture pages kept it). Relatedly, the build/test fix loop's pre-existing and environmental failures are recorded in the checkpoint inventory and the gate is treated as green over them (non-blocking) — docs should state that disposition explicitly rather than stopping at "never enter the loop."
