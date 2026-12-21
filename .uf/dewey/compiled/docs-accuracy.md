---
topic: docs-accuracy
tier: draft
compiled_at: 2026-12-21T06:26:33Z
compiled_by: dewey-distill-auto
synthesis_model: gpt-6.2-sol
sources:
  - docs-accuracy-20261130T001045-jay-flowers
  - docs-accuracy-20261210T194304-jay-flowers
  - docs-accuracy-20261213T163841-jay-flowers
  - docs-accuracy-20261214T185612-jay-flowers
---

# docs-accuracy

## Verify claims against primary sources

Verify toolchain and installation claims against `package-lock.json` for dependencies, CI workflows for how tools are actually installed, and `package.json` scripts for how they are invoked—not against another documentation file that may repeat the same stale claim. [docs-accuracy-20261130T001045-jay-flowers] The website README in PR #461 initially said “Hugo comes in through npm” because `AGENTS.md` said the same thing; the error was tracked in unbound-force/website#464. [docs-accuracy-20261130T001045-jay-flowers]

## Rebuild lists and qualify counts site-wide

When updating a claim about how many tools or categories exist, rebuild the enumeration from the upstream source of truth and count its entries before publishing rather than editing the old list in place. [docs-accuracy-20261210T194304-jay-flowers] When the Dewey pages changed “50 MCP tools across 12 categories” to “55 across 17,” the grouped list still named only 16 categories because it omitted “distill automation.” [docs-accuracy-20261210T194304-jay-flowers]

When a figure needs a scope qualifier, apply it to every mention on the site, including the lead paragraph of the page being corrected and sibling pages such as the team page. [docs-accuracy-20261214T185612-jay-flowers] Dewey has 55 MCP tools in total, but only 48 are available on the default Obsidian backend. [docs-accuracy-20261214T185612-jay-flowers] The automated reference check validates banners and command surfaces, so it won't catch unqualified counts on pages without banners. [docs-accuracy-20261214T185612-jay-flowers]

## Audit the whole example before publishing a correction

When a correction removes an invalid configuration key, compare the entire example against the canonical field list and explicitly name every unsupported key so readers applying the note don't keep copying invalid configuration. [docs-accuracy-20261213T163841-jay-flowers] The Dewey knowledge-stores blog note retired the never-read `settings` block but didn't flag the example's unsupported `description:` key, even though the note's own field inventory omitted it. [docs-accuracy-20261213T163841-jay-flowers] Upstream `StoreConfig` accepts only `name`, `sources`, `path`, `curate_on_index`, and `curation_interval`. [docs-accuracy-20261213T163841-jay-flowers]
