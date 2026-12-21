---
topic: reference-check
tier: draft
compiled_at: 2026-12-21T06:28:54Z
compiled_by: dewey-distill-auto
synthesis_model: gpt-6.2-sol
sources:
  - reference-check-20261210T165416-jay-flowers
  - reference-check-20261214T195129-jay-flowers
  - reference-check-20261214T195130-jay-flowers
  - reference-check-20261214T195658-jay-flowers
  - reference-check-20261220T182827-jay-flowers
  - reference-check-20261220T182829-jay-flowers
---

# reference-check

## What the slash check covers

The website’s `scripts/check-reference.py` checks slash-command mentions under `content/docs/` against commands shipped by `uf init` or present in the uf repository’s own `.opencode/commands`; it scans frontmatter and fenced code blocks, and `SLASH_SKIP_DIRS` excludes only `content/docs/changelog/` and `content/docs/roadmap/`. [reference-check-20261220T182827-jay-flowers, reference-check-20261220T182829-jay-flowers]

The check does not catch bare command names: a website table listing `review-council`, `agent-brief`, `uf-init`, and `cobalt-crush` without leading slashes passed even though it documented pre-rename and nonexistent commands. [reference-check-20261210T165416-jay-flowers] When renaming a command namespace, search table cells and prose for bare names as well as slash-prefixed forms, or extend the checker to validate backticked bare names in command-listing tables. [reference-check-20261210T165416-jay-flowers]

## Quoted terminal output

A verbatim `uf init` stale-command warning must show the old name, such as `/review-council`, but the checker treats that quoted name as an unshipped command and exits with status 1. [reference-check-20261214T195129-jay-flowers, reference-check-20261214T195130-jay-flowers] Inline code does not hide the token because `SLASH_RE` allows a preceding backtick, and `check_slash` does not track fences even though the `sections()` heading parser does. [reference-check-20261214T195129-jay-flowers]

Keep the real warning example and fix the checker: skip fenced `text` blocks during slash scanning, or add a targeted exemption for warning lines shaped like `path: /old → /new`. [reference-check-20261214T195129-jay-flowers, reference-check-20261214T195130-jay-flowers]

## Commands shipped by other tools

The non-required Reference check has no vibe-check category, so `/vibe-check`, which `vibe-check init` installs into `.opencode/commands/`, raises one “not a shipped slash command” error per mention on weekly runs and content PRs. [reference-check-20261220T182827-jay-flowers, reference-check-20261220T182829-jay-flowers] When adding docs for a non-uf tool, add that tool’s docs directory to `SLASH_SKIP_DIRS` if its command mentions are not claims about the current uf release, or teach the checker to validate against the tool’s own shipped command set. [reference-check-20261220T182827-jay-flowers, reference-check-20261220T182829-jay-flowers] Otherwise, recurring false positives make genuine uf command typos and removed commands harder to spot. [reference-check-20261220T182829-jay-flowers]

## Checking Dewey locally

Without `--dewey-version`, `check_dewey` returns early and the `dewey:` summary line disappears, so a local run can silently check less than CI. [reference-check-20261214T195658-jay-flowers] CI passes the flag only when its `gh release view --repo unbound-force/dewey` lookup succeeds. [reference-check-20261214T195658-jay-flowers] To verify Dewey banner claims locally, pass `--dewey-version` explicitly with the tag returned by `gh release view --repo unbound-force/dewey --json tagName -q .tagName`; the checker strips the leading `v` itself. [reference-check-20261214T195658-jay-flowers] The Reference check section of `AGENTS.md` documents this as of PR #702. [reference-check-20261214T195658-jay-flowers]
