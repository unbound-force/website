---
tag: documentation
author: jay-flowers
category: gotcha
created_at: 2026-12-18T22:17:06Z
identity: documentation-20261218T221706-jay-flowers
tier: draft
as_of: "website@a58823fcd005033c907426574bf798e5be6e4626"
---

A tutorial's Expected Output block must be derived from the exact commands the tutorial itself ships, not from remembered tool behavior. The council-review-action tutorial previously showed a stylized multi-line discovery report ("Discovered 9 Divisor personas: review: ... content: ... (not dispatched)"), but the workflow step the tutorial provides (ls .opencode/agents/divisor-*.md | sed | tr '\n' ',' followed by echo "Discovered personas: $personas") can only ever print one flat comma-separated line. A reader who runs the steps and compares output sees a mismatch and loses trust in the whole tutorial. When documenting workflow output, trace or run the doc's own commands and paste the real output verbatim.
