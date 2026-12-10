---
tag: content-accuracy
author: jay-flowers
category: pattern
created_at: 2026-12-10T14:44:51Z
identity: content-accuracy-20261210T144451-jay-flowers
tier: draft
as_of: "website@1f3b86e59891a6222893bf27bd23083cbabeac83"
---

Deterministic docs verification beats prose promises. unbound-force/website PR #574 builds the uf binary at its latest release tag in CI, recursively parses `uf --help` into a command/flag tree, diffs it against the CLI reference and per-command pages, validates documented config sections against `uf config init` output, checks every slash-command mention against commands `uf init` actually ships, and enforces that a "This page reflects uf vX" banner and a changelog entry match the release — stdlib only, no LLM, no network. This converts the "never fabricate features or overstate maturity" rule and the copy-paste trust promise into CI-enforced facts, and gives time-sensitive version claims a built-in maintenance plan: drift becomes a failing check instead of a stale claim.
