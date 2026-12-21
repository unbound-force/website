---
topic: gaze-multi-language-docs
tier: draft
compiled_at: 2026-12-21T06:27:26Z
compiled_by: dewey-distill-auto
synthesis_model: gpt-6.2-sol
sources:
  - gaze-multi-language-docs-20260823T180509-jay-flowers
  - gaze-multi-language-docs-20260823T180524-jay-flowers
  - gaze-multi-language-docs-20260823T180525-jay-flowers
  - blog-tutorials-batch-20260824T001123-jay-flowers
  - blog-tutorials-batch-20260824T001137-jay-flowers
  - ci-gating-20261128T002208-jay-flowers
  - ci-workflows-20261125T215253-jay-flowers
  - constitution-20261125T212335-jay-flowers
  - content-accuracy-20261206T230522-jay-flowers
  - content-accuracy-20261206T230524-jay-flowers
  - content-accuracy-20261207T193011-jay-flowers
  - content-accuracy-20261208T131943-jay-flowers
  - content-accuracy-20261210T123652-jay-flowers
  - content-accuracy-20261210T144451-jay-flowers
  - content-accuracy-20261210T191104-jay-flowers
  - content-accuracy-20261216T224120-jay-flowers
  - content-accuracy-20261217T153412-jay-flowers
  - content-consistency-20261208T143319-jay-flowers
  - content-consistency-20261210T161757-jay-flowers
  - content-pipeline-20261125T194211-jay-flowers
  - critical-doc-fixes-1
  - docs-accuracy-20261125T194200-jay-flowers
  - docs-accuracy-20261126T234131-jay-flowers
  - docs-accuracy-20261210T194306-jay-flowers
  - docs-accuracy-20261213T163840-jay-flowers
  - docs-accuracy-20261216T193115-jay-flowers
  - docs-alignment-20261211T205055-jay-flowers
  - docs-consistency-20261211T195737-jay-flowers
  - docs-consistency-20261214T185615-jay-flowers
  - docs-consistency-20261216T190045-jay-flowers
  - docs-consistency-20261217T154028-jay-flowers
  - docs-consistency-20261217T165151-jay-flowers
  - docs-consistency-20261217T171812-jay-flowers
  - docs-consistency-20261217T192926-jay-flowers
  - docs-consistency-20261217T192927-jay-flowers
  - docs-consistency-20261217T205921-jay-flowers
  - docs-consistency-20261218T145912-jay-flowers
  - docs-drift-20261126T234132-jay-flowers
  - docs-drift-20261130T001047-jay-flowers
  - docs-release-sync-20261211T191801-jay-flowers
  - docs-release-sync-20261211T192435-jay-flowers
  - docs-release-sync-20261216T190054-jay-flowers
  - docs-review-20261216T190056-jay-flowers
---

# gaze-multi-language-docs

## Preserve work across pipeline sessions

For documentation-only OpenSpec changes on the Unbound Force website, `/uf.unleash` creates OpenSpec artifacts and modifies content files but leaves them uncommitted until `/uf.finale` [gaze-multi-language-docs-20260823T180509-jay-flowers]. During `gaze-multi-language-docs`, a session break after implementation and code review left the branch clean, so the entire pipeline had to be rerun [gaze-multi-language-docs-20260823T180509-jay-flowers].

Commit the spec artifacts as soon as they are created with the message `wip: openspec artifacts`, then commit implementation changes at each phase checkpoint rather than waiting for `/uf.finale` [gaze-multi-language-docs-20260823T180509-jay-flowers].

On the website, the spec-first mandate came from `AGENTS.md`, not the constitution; workflow tiers may differ as long as every tier preserves the constitutional floor of a feature branch, approving review, passing CI, and conventional commits [constitution-20261125T212335-jay-flowers]. Gaze made spec-first a constitutional requirement in PR #52, so check the repository’s own policy rather than assuming an organization-wide rule [constitution-20261125T212335-jay-flowers].

## Check related pages for stale wording

When changing the framing on a primary documentation page, search related team pages, indexes, and guides for the old wording; `grep -r "for Go" content/` catches most instances of the old Gaze wording [gaze-multi-language-docs-20260823T180524-jay-flowers].

During spec review, Guard found that `content/docs/team/gaze-tester.md` and `content/docs/projects/_index.md` still said “for Go” while the project page was being updated to “Go-native with multi-language support” [gaze-multi-language-docs-20260823T180524-jay-flowers]. Tester also found that the tester guide’s “30+ types” side-effect count would conflict with the project page’s expanded “48+ types” taxonomy [gaze-multi-language-docs-20260823T180524-jay-flowers]. The review findings were addressed by adding tasks and spec requirements [gaze-multi-language-docs-20260823T180524-jay-flowers].

Search the entire `content/` tree for each stale pattern **before writing the spec**, and repeat the search after editing; issue locations and prior review findings are a minimum, not the scope of the sweep [critical-doc-fixes-1, content-accuracy-20261216T224120-jay-flowers, docs-consistency-20261217T171812-jay-flowers]. The initial `/finale` merge correction missed an entire blog post and several occurrences in the developer guide, including a table, prose, and a code block [critical-doc-fixes-1]. The pauses-to-exits sweep likewise missed a developer-guide reference one click from Quick Start, even though the pages named by issue #731 were covered [docs-consistency-20261217T171812-jay-flowers].

When replacing a capability claim or operating model, check direct link targets first, grep for the superseded model’s distinctive phrases, then inspect section index cards, guide introductions, and team or project summary tables [content-accuracy-20261208T131943-jay-flowers, content-consistency-20261208T143319-jay-flowers, docs-consistency-20261217T154028-jay-flowers]. The Dewey rewrite in PR #555 removed the claim about reducing human checkpoints from two to one from the project detail page, but the projects index repeated it and the knowledge guide and Dewey team page still echoed autonomous specification drafting [content-accuracy-20261208T131943-jay-flowers, content-consistency-20261208T143319-jay-flowers]. The index card is the highest-priority companion fix because it sends readers directly to the page it contradicts [content-consistency-20261208T143319-jay-flowers].

Search for plain-English names as well as syntax: removing a lifecycle stage or interaction requires looking for “define,” “accept,” and “seed,” not just `/workflow seed`, and checking whether artifact counts still match what the remaining stages produce [content-accuracy-20261207T193011-jay-flowers]. When renaming headings, search both the phrase and its hyphenated slug; Doks/Hugo regenerates heading anchors but does not rewrite inbound cross-page links [content-consistency-20261210T161757-jay-flowers]. Follow the site’s existing link conventions when adding links: OpenSpec points to `/docs/getting-started/common-workflows/#bug-fix-tactical`, and Speckit points to `https://github.com/github/spec-kit` [content-consistency-20261210T161757-jay-flowers].

For counts, names, and environment variables, search the old and new forms across the whole site, including frontmatter, lead paragraphs, decision tables, expected-output fences, and dated blogs [content-consistency-20261210T161757-jay-flowers, docs-consistency-20261217T192926-jay-flowers, docs-consistency-20261217T192927-jay-flowers, docs-consistency-20261218T145912-jay-flowers]. Include digits, spelled-out numbers, plus forms such as “5+,” and hedges such as “up to,” since a second occurrence can survive even on the page being fixed [docs-consistency-20261217T192927-jay-flowers, docs-consistency-20261218T145912-jay-flowers]. Check that the old wording is gone from current claims and that matches for the canonical wording agree; use an explicit update banner for genuinely historical claims rather than silently editing the record or leaving the old count looking current [docs-consistency-20261217T192926-jay-flowers].

The reviewer-manifest rollout illustrates why this takes more than reviewing the diff: the reference described registration and scope-based selection, while other pages still said the council launched everyone, discovered content personas automatically, or needed no configuration [docs-consistency-20261216T190045-jay-flowers]. After PR #723 fixed the pages a previous review named, the vision page, contributing page, team index, code-review tutorial, and announcement blog still described all nine personas as PR reviewers [content-accuracy-20261216T224120-jay-flowers, docs-consistency-20261217T154028-jay-flowers]. Search for the old model’s persona names, counts, and phrases such as “all of them” and “no configuration”; a green Hugo build or reference check does not establish that prose agrees across pages [content-accuracy-20261216T224120-jay-flowers, docs-consistency-20261216T190045-jay-flowers, docs-consistency-20261217T154028-jay-flowers].

## Target homepage badge edits by project link

The badge markup in `layouts/home.html` repeats across the Gaze, Dewey, and Replicator cards, so matching the badge alone can fail with `Found multiple matches for oldString` [gaze-multi-language-docs-20260823T180525-jay-flowers]. Make the `oldString` context unique by including the parent anchor with the project-specific link; for Gaze, include the `<a href="/docs/projects/gaze/"` line [gaze-multi-language-docs-20260823T180525-jay-flowers].

## Align companion tutorials, blog posts, and reference examples

Write the tutorial first and give it to the blog author, or reconcile independently written drafts before code review [blog-tutorials-batch-20260824T001123-jay-flowers]. In the blog-and-tutorial batch, all five Divisor reviewers requested changes on the first pass: drafts based on the same upstream issues disagreed on YAML store schema (map versus list), provider names (`vertex-ai` versus `vertexai`), config paths (`.dewey/` versus `.uf/dewey/`), CLI flags (`--json` versus `--format=json`), and model names (`gemini-2.5-flash` versus `claude-sonnet-4-20250514`) [blog-tutorials-batch-20260824T001123-jay-flowers]. Verify cross-references against actual file slugs; the Dewey knowledge-stores post needed its links corrected to `dewey-vs-karpathy` and `dewey-curator` [blog-tutorials-batch-20260824T001123-jay-flowers].

For FT-001, label shell-command fences `bash` and output or interactive terminal sessions `text`; label MCP calls `text` and tell readers to run them in their AI agent session, not in a terminal [blog-tutorials-batch-20260824T001137-jay-flowers]. SHA-pin GitHub Actions references in blog posts as well as tutorials; the Gaze baseline comparison blog used mutable `@v4` and `@v5` tags while its companion tutorial correctly used SHA pins [blog-tutorials-batch-20260824T001137-jay-flowers].

For every documented flag, reconcile the reference table with its usage in guides, tutorials, and blogs, and check every sample workflow’s pinned toolchain against the project’s minimum [docs-consistency-20261211T195737-jay-flowers]. In PR #644, the CRAP-baseline tutorial used `gaze crap --coverprofile=coverage.out` while the flag table said it was `report`-only, and a blog workflow pinned `go-version: "1.23"` while installing `gaze/v2`, whose documented minimum was Go 1.25 at the time [docs-consistency-20261211T195737-jay-flowers]. When Gaze v2.9.0 raised its build requirement to Go 1.27.5, old pins such as `go-version: "1.25"` became install failures because `actions/setup-go` defaults to `GOTOOLCHAIN=local` [docs-consistency-20261217T205921-jay-flowers]. Sweep install commands and CI snippets for the old pin, explain the version requirement beside the new pin, and, if the workflow must retain `go-version-file: go.mod`, scope `GOTOOLCHAIN: auto` to the install step so tests still run with the module’s Go version [docs-consistency-20261217T205921-jay-flowers].

## Verify prerequisites, external links, and reported counts

Check commands, versions, CI triggers, and paths against `package.json`, `go.mod`, `.github/workflows/`, and the content tree before assessing prose quality [docs-accuracy-20261126T234131-jay-flowers]. When a README repeats prerequisites, cite the machine-readable source inline, such as the `package.json` engines field or `go.mod` [docs-drift-20261126T234132-jay-flowers]. A new page inherits open docs-sync obligations for the tool it covers; add it to the existing issue’s affected-pages list rather than opening a duplicate, and state non-obvious install prerequisites or point to the canonical README [content-pipeline-20261125T194211-jay-flowers]. For example, vibe-check’s Python and TypeScript analysis requires ripwire on `PATH`, and a new vibe-check page can fall within the scope of website issue #450 even if it does not quote the stale pin [content-pipeline-20261125T194211-jay-flowers].

Treat published install commands as supply-chain surface: a static build does not verify the package a reader will install, so check the exact distribution in the live registry and verify upstream instructions where needed [docs-accuracy-20261125T194200-jay-flowers]. Repository, distribution, and executable names can differ: `zero-dot-force/snake-eyes` publishes `snake-eyes-analyzer` on PyPI and installs the `snake-eyes` binary [docs-accuracy-20261125T194200-jay-flowers]. PR #453 verified `reading-stone` 0.2.2 on npm, `snake-eyes-analyzer` 0.1.0 on PyPI with Python >=3.11, and public access to all four related repos; the parent session must do these checks when delegated reviewers lack shell or web access [docs-accuracy-20261125T194200-jay-flowers].

Hugo and CI check the build and internal links, not external URLs; fetch new external links or verify the target path through the GitHub contents API before merging [docs-drift-20261130T001047-jay-flowers]. The organization’s contributing guide is at `https://github.com/unbound-force/.github/blob/main/.github/CONTRIBUTING.md`; moving that link to the repository root would give readers a 404 [docs-drift-20261130T001047-jay-flowers].

In a version sync, search for old numbers, removed config keys, and renamed terms in blogs as well as reference pages [docs-accuracy-20261210T194306-jay-flowers]. Excluding blogs from Dewey doc-syncs let the curator post’s “50 MCP tools available across 12 categories” outlive the count changes from 48 to 50 to 55, while a linked walkthrough still showed unread config keys `min_confidence`, `extract_decisions`, and `extract_patterns` [docs-accuracy-20261210T194306-jay-flowers]. Carry upstream qualifiers with headline counts and apply them everywhere the count appears: Dewey’s 55 tools across 17 categories include Logseq-only functionality, while a live server using the site’s default Obsidian backend registered 48 [docs-accuracy-20261213T163840-jay-flowers, docs-consistency-20261214T185615-jay-flowers]. The seven Logseq-only tools span flashcards, whiteboards, and analysis, including `query_datalog` and `get_references`; fixing the project page and curator blog in PR #680 still left the team page’s unqualified count [docs-accuracy-20261213T163840-jay-flowers, docs-consistency-20261214T185615-jay-flowers].

## Document what shipped and retire claims honestly

Verify features against the shipped binary, not completed OpenSpec documentation tasks [content-accuracy-20261206T230522-jay-flowers, content-accuracy-20261206T230524-jay-flowers]. Spec 035 was closed unmerged, but a blog post, getting-started guide, and CLI flag-table row documented `uf init --platform` as if it shipped, down to generated `.cursor/rules/*.mdc` files, `.cursor/mcp.json`, and a Go interface sketch [content-accuracy-20261206T230522-jay-flowers, content-accuracy-20261206T230524-jay-flowers]. At v0.24.0, `uf init` registered only `--force`, `--divisor`, `--stealth`, `--check`, `--overrides`, and `--lang`, not the advertised `uf init --platform cursor` [content-accuracy-20261206T230522-jay-flowers].

Make the Website Documentation Gate work in both directions: document merged features when available, and audit sibling website repos for published claims when a spec or change closes without merging [content-accuracy-20261206T230522-jay-flowers]. To remove never-shipped docs, search `content/`, `config/`, and `layouts/` for the feature name, flag, and slug; check See Also sections, CLI tables, and the changelog for false shipped claims [content-accuracy-20261206T230524-jay-flowers]. Keep historical `openspec/changes/` records and preserve unrelated valid references, such as Cursor in sandbox `--ide` selection or MCP client lists [content-accuracy-20261206T230524-jay-flowers].

For a capability that actually shipped and was later retired, keep the historical changelog and add an explicit retirement entry with the release, tracking issue, and where each responsibility moved [content-accuracy-20261210T123652-jay-flowers]. In website PR #567, the Muti-Mind Product Owner retirement in uf v0.20.0 pointed readers to intake-kit for requirements and to GitHub issues plus Speckit or OpenSpec for backlog work [content-accuracy-20261210T123652-jay-flowers]. Sweep persona counts, `.uf/muti-mind/` paths, `mutimind sync` commands, and sibling-page descriptions of relationships; also check visual assets and envelope-field prose, which can retain the old roster or artifact names [content-accuracy-20261210T123652-jay-flowers]. Replace overclaims with the mechanism that remains: `/uf.unleash` searches Dewey for each open question and asks only what Dewey cannot answer, rather than drafting specifications autonomously and cutting human checkpoints from two to one [content-accuracy-20261210T123652-jay-flowers].

Since uf v0.20.0 removed the backlog-item artifact schema, “backlog item” means “the GitHub issue or PR the work belongs to,” not a proprietary artifact type [content-accuracy-20261210T191104-jay-flowers]. Use the gloss introduced in `content/docs/getting-started/artifacts.md` in PR #597 consistently, including when revisiting the constitution page’s provenance wording [content-accuracy-20261210T191104-jay-flowers].

When removing the name of an unaffiliated personal tool, describe what it did generically, preserve the supported or by-hand path with its caveats, and explain the removal without reintroducing the name in the PR or commit title [content-accuracy-20261217T153412-jay-flowers]. Grep the tracked files at the branch head to verify removal [content-accuracy-20261217T153412-jay-flowers].

## Keep release verification mechanical and review behavior separately

The reference check introduced in website PR #574 builds `uf` at the latest release tag, recursively parses `uf --help`, compares commands and flags with the CLI reference and per-command pages, validates config sections against `uf config init`, and checks slash-command mentions against what `uf init` ships [content-accuracy-20261210T144451-jay-flowers]. It also checks the release’s changelog entry and “This page reflects uf vX” banners, using deterministic standard-library checks rather than an LLM or network lookups [content-accuracy-20261210T144451-jay-flowers].

A new release can make the check fail on main without any website change; bundle the changelog entry, affected version banners, removal of any `CONFIG_RETIRED` exception once the release stops writing that section, and tutorial upgrade notes for retired features [docs-release-sync-20261211T192435-jay-flowers]. Website PR #641 did this for uf v0.25.0, reducing `CONFIG_RETIRED` to `{}` and passing the Reference check [docs-release-sync-20261211T192435-jay-flowers]. Also sweep version-relative prose outside the files the checker flags: once the changelog pinned the `/uf.run-pipeline-plan` fix to v0.26.0, the guide’s “in releases after uf v0.25.0” could be made as precise as the reference’s “Starting with uf v0.26.0” [docs-consistency-20261217T165151-jay-flowers].

Use the newest entry in `content/docs/changelog/_index.md` and the page’s version banner to establish the shipped baseline [docs-accuracy-20261216T193115-jay-flowers]. Anchor later behavior to the release that introduces it once known; until it ships, say “until the next release ships” or “a release after vX.Y.Z” rather than telling readers to “use a later release” that does not yet exist [docs-accuracy-20261216T193115-jay-flowers, docs-release-sync-20261216T190054-jay-flowers]. PR #726 encountered that gap when documenting the `/uf.run-pipeline-plan` fix from unbound-force/unbound-force#1534 while v0.25.0 was still the latest release [docs-release-sync-20261216T190054-jay-flowers].

A passing `scripts/check-reference.py` does not establish that sample outputs, triggers, or statements about when a behavior occurs are true [docs-release-sync-20261211T191801-jay-flowers, docs-accuracy-20261216T193115-jay-flowers]. Reconcile behavior across changelog, reference, and tutorial pages against source, and state the full trigger everywhere it is described [docs-release-sync-20261211T191801-jay-flowers, docs-alignment-20261211T205055-jay-flowers]. For example, `config init` backs up an existing file whenever it changes that file; call out adding or removing sections as examples, not as conditions limiting when `.uf/config.yaml.bak` is created [docs-alignment-20261211T205055-jay-flowers, docs-release-sync-20261211T191801-jay-flowers].

Diff verbatim config samples against actually seeded `.uf/*.yaml` files, which plain reruns of `uf init` do not reset [docs-accuracy-20261216T193115-jay-flowers]. The website’s `.opencode/commands/*.md` and `.opencode/plugins/*/index.ts` are local evidence for v0.25.0-era behavior such as delegation timers, gates, PR targeting, and plan-file contracts, not for later changes such as the fork detection in unbound-force/unbound-force#1534 [docs-review-20261216T190056-jay-flowers]. Review later claims against upstream source or the linked PR; the website’s Dewey index covers only the website repo, and with no siblings declared in `.uf/sibling-repos.yaml`, `acquire_sibling_evidence` returns nothing [docs-review-20261216T190056-jay-flowers].

## Verify workflow pins and required-check wiring

Trust verified action SHAs, not inline version labels: in the workflows reviewed for PR #456, `actions/checkout@de0fac2e4500dabe0009e67214ff5f5447ce83dd` was v6.0.2 and `actions/setup-node@6044e13b5dc448c55e2357c09f80417699197238` was v6.2.0, despite both comments saying `# v4` [ci-workflows-20261125T215253-jay-flowers]. The official release commits matched across `deploy-gh-pages.yml` and `ci.yml`, so production parity held and the error was in the comments, not the pins; `peaceiris/actions-hugo@75d2e84710de30f6ff7268e08f310b60ef14033f` was correctly labeled `# v3` for v3.0.0 [ci-workflows-20261125T215253-jay-flowers]. When auditing or bumping pins, verify tag-to-commit mappings with `gh api repos/<owner>/<repo>/git/ref/tags/<tag>` and dereference annotated tags through `git/tags/<sha>` [ci-workflows-20261125T215253-jay-flowers].

For a SHA-pinned reusable workflow that gates a required check, make the skip contract visible at the call site with explicit `with:` inputs such as `learnings_dir`, `toolkit_paths`, and `toolkit_author`, or document the effective defaults and branch patterns so reviewers can detect drift on pin bumps [ci-gating-20261128T002208-jay-flowers]. Pair the always-run aggregate job with an expected-outcome mapping that checks the wiring itself: the build must run when `code==true` and be skipped when `code==false`, not merely report an acceptable outcome [ci-gating-20261128T002208-jay-flowers]. Mark required-check comments as pending and name the dependency until branch protection actually changes, as in the replicator#189 precedent [ci-gating-20261128T002208-jay-flowers].
