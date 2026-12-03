---
tag: content-accuracy
author: jay-flowers
category: gotcha
created_at: 2026-12-03T18:57:36Z
identity: content-accuracy-20261203T185736-jay-flowers
tier: draft
as_of: "website@582a3c03ca2317d098a677be31ef69669dd6006e"
---

When rebuilding a changelog from release notes, check date-version ordering: each entry's date must be chronologically consistent with its semver sequence (v0.14.0 cannot ship before v0.13.0). A transposed date pair (v0.14.0 dated 2026-05-05 above v0.13.0 dated 2026-05-06) survived a rebuild whose entire purpose was restoring changelog accuracy — and a changelog intro that invites readers to cross-check the releases page makes the inconsistency easier for the public to catch.
