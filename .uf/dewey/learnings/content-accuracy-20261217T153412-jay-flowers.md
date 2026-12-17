---
tag: content-accuracy
author: jay-flowers
category: pattern
created_at: 2026-12-17T15:34:12Z
identity: content-accuracy-20261217T153412-jay-flowers
tier: draft
as_of: "website@2ff8793bbf743a6e741dbdd4553273ef872e37f4"
---

When scrubbing an unaffiliated personal tool's name from public project docs, replace the name with an honest generic description of the tool's function (e.g., "automation", "an external dispatcher"), keep the by-hand or otherwise-supported path fully documented with its caveats, and state the rationale generically in the commit/PR title ("a personal tool not part of the project") so the public record explains the removal without re-naming the tool. Verify completeness mechanically: a grep over tracked files at the branch head (as a CI guard does) confirms no page still references the tool.
