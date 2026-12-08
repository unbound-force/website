---
tag: documentation
author: jay-flowers
category: gotcha
created_at: 2026-12-08T18:31:27Z
identity: documentation-20261208T183127-jay-flowers
tier: draft
as_of: "website@9e95161a7e4517b76effc8081cefc9dd37a9b4ef"
---

A config-sample annotation like '# workflow: no effect — see the configuration reference' is only as good as the reference's coverage: verify the target page actually documents the key in question. In unbound-force/website#555 the pointer led to a reference whose section table said 'The config file has 6 sections' with no workflow row, so the annotation introduced a new cross-page contradiction (sample shows 7 blocks, reference says 6) instead of an answer. Prefer self-contained annotations ('legacy block — no effect; safe to delete') when the reference does not cover the topic.
