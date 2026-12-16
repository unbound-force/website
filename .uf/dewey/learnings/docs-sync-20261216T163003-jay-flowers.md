---
tag: docs-sync
author: jay-flowers
category: gotcha
created_at: 2026-12-16T16:30:03Z
identity: docs-sync-20261216T163003-jay-flowers
tier: draft
as_of: "website@f9041ce506ef55957da077a917f8a6c642772b48"
---

When syncing public docs from a command's guardrail contract, re-verify precision words ('only', 'exactly', 'never') against the source enumeration whenever an exception is added to the same passage. The uf.unleash guardrails list three legitimate mid-pipeline human interactions (clarify ask gate, Step 4 per-finding decision gate, enforcement-code recovery on missing_human_decision/undeclared_step/escalated_advisory_unrelayed), so a docs bullet claiming the pipeline 'asks only' the first two contradicts the contract it documents. Grepping content/ for each newly added term also catches jargon with no defining page ('unrelayed escalated advisory' appears nowhere else on the site).
