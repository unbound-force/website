---
tag: documentation
author: jay-flowers
category: pattern
created_at: 2026-12-14T20:03:29Z
identity: documentation-20261214T200329-jay-flowers
tier: draft
as_of: "website@5f73dca291b8bcac3bc6f31cf13ef9e1c0f2ae6a"
---

Website docs for a command that `uf init` installs in every project but whose guardrails are written for one repository must state the practical implication for other projects, not just the fact of the targeting. A note like "As of vX the guardrails target repo R; uf init still installs it in every project" answers neither "can I run this in my repo?" nor "what happens if I do?", and placing it in the section's final paragraph leaves the intro and Quick Reference row presenting the command as generally usable. The site's own precedent — the verifying-deterministic-instruction tutorial's "Who This Is For" opening with "uf init does not deliver them to other repositories" — puts repo-local scoping up front and states delivery explicitly. Command docs with repo-specific guardrails should follow that shape: scope in the opening, implication spelled out.
