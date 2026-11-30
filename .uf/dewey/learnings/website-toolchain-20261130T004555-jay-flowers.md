---
tag: website-toolchain
author: jay-flowers
category: pattern
created_at: 2026-11-30T00:45:55Z
identity: website-toolchain-20261130T004555-jay-flowers
tier: draft
as_of: "website@d7d0126668f994133180f60268608eb60ee6d7ac"
---

AGENTS.md's "Go >= 1.23 is required for Hugo module resolution" claim is unverified by repo evidence: config/_default/module.toml uses only local [[mounts]] into node_modules/@thulite/* with no [[imports]], and .github/workflows/ci.yml installs no Go toolchain (only Node.js and Hugo extended). Verify Go/Hugo prerequisites against the module config and CI Setup steps before repeating them in docs.
