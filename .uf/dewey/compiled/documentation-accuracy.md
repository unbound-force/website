---
topic: documentation-accuracy
tier: draft
compiled_at: 2026-12-21T06:27:08Z
compiled_by: dewey-distill-auto
synthesis_model: gpt-6.2-sol
sources:
  - documentation-accuracy-20261210T144455-jay-flowers
  - documentation-accuracy-20261210T194310-jay-flowers
  - documentation-accuracy-20261216T162439-jay-flowers
  - documentation-accuracy-20261216T190057-jay-flowers
  - documentation-accuracy-20261216T190058-jay-flowers
  - documentation-accuracy-20261218T150333-jay-flowers
  - documentation-accuracy-20261218T150334-jay-flowers
---

# documentation-accuracy

## Paths and file formats

Bind each placeholder to one meaning across parallel path mappings: `opsx/<name>` resolves to `openspec/changes/<name>/`, while `NNN-<name>` resolves to `specs/NNN-<name>/`, not `specs/<name>/`. [documentation-accuracy-20261210T144455-jay-flowers] Check the mapping against the live directory tree before publishing; `AGENTS.md` and `specs/013-binary-rename/` both confirm that the numeric prefix is retained. [documentation-accuracy-20261210T144455-jay-flowers]

State file-format requirements with their exceptions, and check the wording against every line of the adjacent example. [documentation-accuracy-20261216T190058-jay-flowers] For example, say “every runnable item needs `Change:`” rather than saying any item without it fails to parse, because `[INVESTIGATION]` and `[POLICY]` items are exempt. [documentation-accuracy-20261216T190058-jay-flowers]

## Counts and cross-page consistency

Treat published counts as verifiable claims: if a page says “X tools across Y categories,” either enumerate exactly Y categories in a way readers can count or explicitly frame the categories shown as representative. [documentation-accuracy-20261210T194310-jay-flowers] After a version bump changes a count, recount the enumeration as well as updating the headline, and search the full site for the old number, including documentation pages, dated blog posts, and landing-page blurbs. [documentation-accuracy-20261210T194310-jay-flowers]

## Interactive behavior and expected output

Check repeated descriptions of an interactive prompt against the underlying command definition: a summary table and a narrative section must agree on whether the command offers a choice or asks the user to confirm a default. [documentation-accuracy-20261216T190057-jay-flowers] That distinction matters to a fork contributor trying to determine where their PR will land. [documentation-accuracy-20261216T190057-jay-flowers]

Treat a tutorial’s “Expected Output” block as a way for readers to verify what the copy-paste snippets actually print. [documentation-accuracy-20261218T150333-jay-flowers] A discovery pipeline built from `ls | sed | tr` cannot report counts, groupings, or manifest classifications it never reads or computes. [documentation-accuracy-20261218T150333-jay-flowers] If a documentation correction changes the expected log, update the snippet to emit the new format, keep the actual output and explain the distinction in prose, or label the block as illustrative. [documentation-accuracy-20261218T150333-jay-flowers]

## Toolchain floors and CI examples

When an installable tool raises its minimum toolchain version, sweep sibling tutorials, quickstarts, and blog CI recipes for copy-paste examples that still pin the old version, including hard-coded `setup-go` `go-version` values. [documentation-accuracy-20261216T162439-jay-flowers] Those examples may silently rely on `GOTOOLCHAIN=auto` to select a newer toolchain or fail under `GOTOOLCHAIN=local`, and reference checks rarely cover blog content. [documentation-accuracy-20261216T162439-jay-flowers]

Before publishing a version-specific claim about a GitHub Action, cross-check it against the organization’s documented recipes and sibling workflows. [documentation-accuracy-20261218T150334-jay-flowers] For a claim that `actions/setup-go` v6 and later set `GOTOOLCHAIN=local` for the whole job, the relevant checks are the meta repo’s `osv-transitive-scan` recipe documenting that v7 pins `local`, sibling workflows using v6.4.0 and v7.0.0, and a v5.5.0 example with no override that remains correct only if v5 does not pin `local`. [documentation-accuracy-20261218T150334-jay-flowers] Resolve any contradiction before publishing; reference checks will not catch this kind of behavioral error in a copy-paste CI recipe. [documentation-accuracy-20261218T150334-jay-flowers]
