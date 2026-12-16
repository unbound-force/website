---
tag: documentation-accuracy
author: jay-flowers
category: gotcha
created_at: 2026-12-16T19:00:58Z
identity: documentation-accuracy-20261216T190058-jay-flowers
tier: draft
as_of: "website@53cdd447af083de2810a87d0761518a844d0b1a9"
---

When documenting a required file-format field, check the requirement sentence against every line of the adjacent example block. If the format has exempt classes (e.g. plan-file items tagged [INVESTIGATION]/[POLICY]), scope the requirement at the point of statement ("every runnable item needs Change:"); an unqualified "an item without Change: doesn't parse" placed directly above an example line that omits the field is a self-contradiction readers hit when writing their first file.
