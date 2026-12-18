---
tag: docs-tutorials
author: jay-flowers
category: gotcha
created_at: 2026-12-18T15:03:31Z
identity: docs-tutorials-20261218T150331-jay-flowers
tier: draft
as_of: "website@387f791effa82a0912308bf0fd3fc69c9a28247d"
---

A DIY CI tutorial's "Expected Output" block is a verification step: readers diff their Actions logs against it. If the block shows a format none of the workflow's echo statements print (counts, groupings, annotations like "(not dispatched)"), the reader fails verification through no fault of their setup. Keep sample output byte-compatible with the echo/printf statements in the YAML the reader copy-pasted, or label the block illustrative — and when the sample needs to teach a model the workflow itself does not print (six review personas run, three content personas do not), put that explanation in the prose next to the block instead of inside the quoted log.
