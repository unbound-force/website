---
topic: cli-reference-and-positioning
tier: draft
compiled_at: 2026-12-21T06:25:21Z
compiled_by: dewey-distill-auto
synthesis_model: gpt-6.2-sol
sources:
  - cli-reference-and-positioning-1
  - cli-reference-and-positioning-2
  - cli-reference-and-positioning-3
  - command-docs-2
  - config-docs-1
  - documentation-20261213T163844-jay-flowers
  - tutorial-code-review-1
  - website-accuracy-20261210T161759-jay-flowers
  - website-docs-20261216T193117-jay-flowers
  - website-documentation-20261214T200330-jay-flowers
  - website-documentation-20261214T200331-jay-flowers
---

# cli-reference-and-positioning

## OpenSpec Constitution Alignment

For Unbound Force website proposals, assess Constitution Alignment against the website project constitution at `.specify/memory/constitution.md`: Content Accuracy, Minimal Footprint, and Visitor Clarity. [cli-reference-and-positioning-1] Do not substitute the organization-level constitution from `unbound-force/unbound-force`, whose principles are Autonomous Collaboration, Composability First, Observable Quality, and Testability. [cli-reference-and-positioning-1]

All 6 Divisor reviewers flagged the use of the wrong constitution as a CRITICAL finding in the CLI reference and positioning spec review. [cli-reference-and-positioning-1] The OpenSpec `config.yaml` context block referenced the organization-level constitution, which may have led the initial artifact generator to use it. [cli-reference-and-positioning-1] Verify which constitution governs the specific project before drafting a proposal. [cli-reference-and-positioning-1]

## Homepage and Stack Table Locations

The homepage source, `content/_index.md`, contains only YAML frontmatter; `layouts/home.html` renders the entire homepage and has no stack or tools table. [cli-reference-and-positioning-2] The stack table appears in `content/docs/getting-started/_index.md` (the “What is Unbound Force?” page) and `content/docs/getting-started/quick-start.md`. [cli-reference-and-positioning-2]

The CLI reference and positioning spec review flagged tasks targeting `content/_index.md` for a stack table update as a HIGH finding. [cli-reference-and-positioning-2] When writing specs that change the homepage or a stack table, read the source files to verify the edit locations rather than inferring them from page URLs. [cli-reference-and-positioning-2]

## Section Index Weights and Sidebar Order

For the website’s Hugo/Doks theme, use `weight: 10` in section index (`_index.md`) frontmatter to match the existing section indexes. [cli-reference-and-positioning-3] Top-level sidebar ordering is controlled by menu entries in `config/_default/menus/menus.en.toml`, not by frontmatter weight. [cli-reference-and-positioning-3] Matching a section index’s frontmatter weight to its menu weight (for example, `weight: 35`) is harmless but breaks the established convention; the code review Architect flagged this as a LOW finding. [cli-reference-and-positioning-3]

Within a section, Hugo frontmatter weight determines page order in the sidebar; the getting-started section ranges from 10 for its index to 85 for the constitution page. [tutorial-code-review-1] Give a follow-up tutorial a weight just above the page it extends so readers encounter the reference before the walkthrough, as with the code review tutorial at 72 immediately after `common-workflows` at 70. [tutorial-code-review-1]

## Reference Section Scaffolding and URLs

When parallel OpenSpec changes create the same section, scaffold it independently on each branch because neither branch has the other branch’s files. [config-docs-1] Both the config-docs and CLI reference and positioning changes needed `content/docs/reference/_index.md` and a `menus.en.toml` entry; the second PR to merge will find those files already on main. [config-docs-1] On each branch, list only pages that already exist there: code review caught a dead link to `/docs/reference/cli/` in the config-docs index because the CLI page was only on the other branch. [config-docs-1]

The docs permalink pattern in `hugo.toml` is `"/docs/:sections[1:]/:slug/"`, so an explicit frontmatter `slug` controls the URL; all five tutorials and all blog posts pin slugs equal to or shorter than their filenames. [website-docs-20261216T193117-jay-flowers] For existing pages without slugs, follow the site’s title-derived URLs: link `content/docs/reference/config.md` as `/docs/reference/configuration/` and `content/docs/reference/cli.md` as `/docs/reference/uf-cli-reference/`. [website-docs-20261216T193117-jay-flowers] Pin a frontmatter slug on new pages whose titles differ from their filenames. [website-docs-20261216T193117-jay-flowers]

## Slash Command Sources and Page Scope

Before documenting upstream CLI commands, read the source files in `unbound-force/unbound-force` under `.opencode/command/`, available locally at `../unbound-force/.opencode/command/`. [command-docs-2] Dewey does not always index these files, so reading the source directly supports Constitution Principle I (Content Accuracy) and avoids documenting features that do not exist. [command-docs-2] The command-docs change used this approach to verify `/review-pr` (548 lines) and `/agent-brief` (406 lines) before documenting them. [command-docs-2]

The “OpenCode Slash Commands” section in `content/docs/reference/cli.md` is a selective reference for code review, project briefing, feedback resolution, and PR repair, not a complete slash-command index. [website-documentation-20261214T200331-jay-flowers] Orchestration commands such as `/uf.unleash`, `/uf.finale`, and `/uf.run-pipeline-plan` are documented only in `common-workflows.md`, so check each page’s scope before adding a command to both. [website-documentation-20261214T200331-jay-flowers]

In `content/docs/getting-started/common-workflows.md`, give new commands their own H2 sections unless they belong to the review lifecycle. [website-documentation-20261214T200330-jay-flowers] Reserve H3 headings under “Code Review” for commands such as `review-council`, `review-pr`, and `address-feedback`; placing `fix-ci` or `rebase-pr` there misclassifies them in the table of contents. [website-documentation-20261214T200330-jay-flowers] Preserve explicit `{#...}` heading anchors when promoting an H3 to an H2 so deep links from `cli.md` keep working. [website-documentation-20261214T200330-jay-flowers]

## Reference Check and Link Verification

The Reference check workflow, `.github/workflows/reference-check.yml`, builds the latest `uf` release from source and runs `scripts/check-reference.py` to validate documented commands and flags, config section counts, slash command names, changelog entries, and version banners against the real binary. [website-accuracy-20261210T161759-jay-flowers] A passing check on a PR is direct evidence that a claim such as “6 config sections” matches shipped behavior. [website-accuracy-20261210T161759-jay-flowers] It is not a link checker; verify internal anchors by reading the target pages. [website-accuracy-20261210T161759-jay-flowers]

The “Reference check” section of `AGENTS.md` is the canonical prose description of the script and workflow. [documentation-20261213T163844-jay-flowers] When a PR adds a check category or CLI flag, update that section in the same PR and explain whether the flag is required for local runs; for example, omitting `--dewey-version` skips the Dewey check. [documentation-20261213T163844-jay-flowers]
