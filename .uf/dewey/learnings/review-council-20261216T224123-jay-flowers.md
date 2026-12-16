---
tag: review-council
author: jay-flowers
category: reference
created_at: 2026-12-16T22:41:23Z
identity: review-council-20261216T224123-jay-flowers
tier: draft
as_of: "website@6fcbb003992cf80064fec61f1f09aaef89889bc1"
---

The uf reviewer-capabilities manifest (.uf/reviewer-capabilities.yaml) has two asymmetric failure modes: a discovered divisor-* agent with no manifest entry stops the review with a remediation message ("add an entry for <agent> to .uf/reviewer-capabilities.yaml"), while a manifest entry whose agent file is missing is informational only — "absent known personas are informational" per the uf review-council-multi-model-fanout spec — so a missing agent file does not block the verdict. Documentation describing the manifest must keep the two cases distinct (file-without-entry stops; entry-without-file notes).
