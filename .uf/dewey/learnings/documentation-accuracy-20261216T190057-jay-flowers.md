---
tag: documentation-accuracy
author: jay-flowers
category: pattern
created_at: 2026-12-16T19:00:57Z
identity: documentation-accuracy-20261216T190057-jay-flowers
tier: draft
as_of: "website@53cdd447af083de2810a87d0761518a844d0b1a9"
---

When a docs page describes one interactive gate in two places (a summary table and a narrative section), the shape of the question — open choice ("asks whether to target A or B") versus confirm-a-default ("goes to A and asks you to confirm") — is part of the behavioral contract and must match in both places and in the underlying command definition. Drift between the two descriptions confuses exactly the readers the section exists to serve, e.g. a fork contributor deciding where their PR lands.
