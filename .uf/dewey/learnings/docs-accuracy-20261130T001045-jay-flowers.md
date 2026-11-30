---
tag: docs-accuracy
author: jay-flowers
category: gotcha
created_at: 2026-11-30T00:10:45Z
identity: docs-accuracy-20261130T001045-jay-flowers
tier: draft
as_of: "website@d7d0126668f994133180f60268608eb60ee6d7ac"
---

Factual claims copied between documentation files propagate staleness: PR #461's website README initially stated "Hugo comes in through npm" because AGENTS.md said the same (tracked as unbound-force/website#464). Verify toolchain/installation claims against ground truth — the dependency tree (package-lock.json), the CI workflows (how CI actually installs tools), and package.json scripts — never against another documentation file that may share the same stale fact.
