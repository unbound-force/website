---
tag: website-accuracy
author: jay-flowers
category: reference
created_at: 2026-12-10T16:17:59Z
identity: website-accuracy-20261210T161759-jay-flowers
tier: draft
as_of: "website@054bd4610e09b730c3322cdac211abe7012da019"
---

In the unbound-force/website repo, the Reference check CI (.github/workflows/reference-check.yml) builds the latest uf release from source and runs scripts/check-reference.py to validate the site's claims — CLI commands and flags, config section counts, slash command names, changelog entries, version banners — against the real binary. A passing Reference check on a PR is therefore direct evidence that numeric claims like "6 config sections" match shipped behavior. It is not a link checker: internal anchor validity still has to be verified by reading the target pages.
