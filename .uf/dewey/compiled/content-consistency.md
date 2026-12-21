---
topic: content-consistency
tier: draft
compiled_at: 2026-12-21T06:26:15Z
compiled_by: dewey-distill-auto
synthesis_model: gpt-6.2-sol
sources:
  - content-consistency-20261210T144454-jay-flowers
  - content-consistency-20261216T163004-jay-flowers
  - content-consistency-20261217T154029-jay-flowers
  - content-consistency-20261218T221704-jay-flowers
  - content-consistency-20261218T224159-jay-flowers
  - content-consistency-20261218T224200-jay-flowers
---

# content-consistency

## Treat cross-cutting changes as site-wide migrations

When a docs rename corrects a command’s canonical name, update every section that tells readers to run it, including runnable code blocks in blog posts, and give every deliberate exclusion an explicit, commented skip, following the changelog and roadmap `SLASH_SKIP_DIRS` model. [content-consistency-20261210T144454-jay-flowers]
A green reference-specific drift check does not establish site-wide consistency: published pages outside its scope can still teach the pre-migration command. [content-consistency-20261210T144454-jay-flowers]

Before merging a concept rename, grep the entire content tree for the old term rather than stopping at the edited page. [content-consistency-20261216T163004-jay-flowers]
For example, changing `/uf.unleash` from “pauses” to “exits” also requires checking `quick-start.md` and blog text such as “Where It Pauses” and its “Why It Pauses” column; retain the old term where it quotes a literal UI choice, such as the spec-review “Pause & exit” option. [content-consistency-20261216T163004-jay-flowers]

When changing a cross-cutting behavioral model, such as who participates in a review or what gates a merge, search the whole tree for signature phrases from the retired model, including “all personas,” “council of nine,” “No configuration flags, no manifest files,” and “per-persona.” [content-consistency-20261217T154029-jay-flowers]
Check every page a changed sentence links to: a corrected sentence that sends readers to the old model creates an immediate contradiction. [content-consistency-20261217T154029-jay-flowers]
In `unbound-force/website`, the Neighborhood Rule requires verification against all existing pages, and the relevant content-pack checks are VB-003, VB-004, and FA-001. [content-consistency-20261217T154029-jay-flowers]

## Sweep numerical claims by meaning, not just digits

Treat a new canonical numerical claim as a tree-wide migration, not a checklist of known occurrences, and run the searches prescribed by the tracking issue even after fixing every listed spot. [content-consistency-20261218T224200-jay-flowers]
Search for digits, spelled-out numbers, and comparative wording: a literal `5+` search misses phrases such as “five specialized personas” and “five or more,” and only a combined search surfaced all four stale blog posts. [content-consistency-20261218T221704-jay-flowers]
Check post leads as well as body text: the Divisor Council sweep found unlisted variants such as “the 5-agent Divisor Council,” “instead of 5,” and “Five AI reviewers,” the last of which appeared in link previews. [content-consistency-20261218T224200-jay-flowers]

Preserve the meaning of the new claim, not just the updated number: replacing “5+ parallel reviewers” with “up to six by default; the Adversary and the Guard always run” replaces a minimum with a default maximum and a guaranteed baseline. [content-consistency-20261218T224200-jay-flowers]
For Hugo sites that repeat a capability count, put the count and selection model in a shared data file or shortcode rather than defining the canonical phrase on just one page; this prevents drift under FA-002 and VB-003. [content-consistency-20261218T224159-jay-flowers]

## Finish the sweep before closing the issue

Keep the tracking issue open or file a follow-up while any stale claim remains so the remaining work is not orphaned. [content-consistency-20261218T224200-jay-flowers]
FA-002 requires numerical consistency across all content, with no exemption for dated blog posts; a PR that edits one dated post should not treat its siblings as immutable history. [content-consistency-20261218T221704-jay-flowers, content-consistency-20261218T224200-jay-flowers]
“Accurate when published” can explain a historical launch announcement, but an evergreen explainer making present-tense claims reads as current regardless of its publication date. [content-consistency-20261218T224200-jay-flowers]
