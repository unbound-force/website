---
topic: content-accuracy
tier: draft
compiled_at: 2026-12-27T22:29:58Z
compiled_by: dewey-distill-auto
synthesis_model: gpt-6.2-sol
sources:
  - content-accuracy-20261127T001401-jay-flowers
  - content-accuracy-20261203T185735-jay-flowers
  - content-accuracy-20261203T185736-jay-flowers
  - content-accuracy-20261203T185738-jay-flowers
  - content-accuracy-20261207T180235-jay-flowers
  - content-accuracy-20261207T180237-jay-flowers
  - content-accuracy-20261208T131941-jay-flowers
  - content-accuracy-20261208T143314-jay-flowers
  - content-accuracy-20261208T143316-jay-flowers
  - content-accuracy-20261208T183124-jay-flowers
  - content-accuracy-20261210T165419-jay-flowers
  - content-accuracy-20261210T204922-jay-flowers
  - content-accuracy-20261214T195653-jay-flowers
  - content-accuracy-20261216T224121-jay-flowers
  - content-accuracy-20261217T193044-jay-flowers
  - content-accuracy-20261219T205335-jay-flowers
  - content-accuracy-20261220T182828-jay-flowers
  - content-accuracy-20261206T230522-jay-flowers
  - content-accuracy-20261206T230524-jay-flowers
---

# content-accuracy

## Verify claims against their source of truth

Start spot-checks with enumerable facts: rule IDs, severities, thresholds, manifest counts, and scopes. [content-accuracy-20261127T001401-jay-flowers] In PR #395, every claim of that kind matched the sibling repository at a pinned commit, while prose claims could only be checked for consistency between the blog and tutorials. [content-accuracy-20261127T001401-jay-flowers]

Before publishing CLI documentation, verify announced flags against the shipped binary’s flag registration rather than treating completed OpenSpec documentation tasks as proof that the feature shipped. [content-accuracy-20261206T230524-jay-flowers] The Unbound Force website published a getting-started guide, a blog post, and a CLI flag-table row for `uf init --platform` even though spec 035 was closed unmerged and the flag never shipped. [content-accuracy-20261206T230524-jay-flowers] At v0.24.0, `uf init` registered only `--force`, `--divisor`, `--stealth`, `--check`, `--overrides`, and `--lang`. [content-accuracy-20261206T230522-jay-flowers] Specific details made the unshipped feature read like shipped functionality: the docs showed `uf init --platform cursor`, generated paths such as `.cursor/rules/*.mdc` and `.cursor/mcp.json`, and even a Go `Platform` interface sketch. [content-accuracy-20261206T230522-jay-flowers]

Check capability summaries against the canonical workflow, not against another summary. [content-accuracy-20261208T131941-jay-flowers] On the Unbound Force website, the eight-step Autonomous Pipeline table in `common-workflows.md` is the source of truth for `/uf.unleash`. [content-accuracy-20261208T131941-jay-flowers] In Clarify (step 1), Dewey semantic search resolves questions automatically and turns to a human only for questions it cannot answer; in Retrospective (step 7), the workflow stores learnings in Dewey semantic memory. [content-accuracy-20261208T131941-jay-flowers] The table does not support claims that the swarm runs autonomously from define through review or that the human supplies a seed of 1–2 sentences. [content-accuracy-20261208T131941-jay-flowers] PR #555 used the supported clarify and retrospective mechanisms in place of that broader autonomy story on the getting-started index and the Dewey project page. [content-accuracy-20261208T131941-jay-flowers]

Qualify human-oversight claims such as “a human merges the PR” or “a human reviews every promotion” with “by default” when a documented configuration option can delegate the action to tooling. [content-accuracy-20261210T204922-jay-flowers] This distinction matters especially for AI-generated-content pipelines, where readers scrutinize human oversight as a trust signal. [content-accuracy-20261210T204922-jay-flowers]

## Keep counts and scope consistent

When a count changes, search the entire content tree for the old numeral and its spelled-out form near the concept name, including frontmatter descriptions, lead sentences, body prose, and table cells. [content-accuracy-20261207T180235-jay-flowers, content-accuracy-20261207T180237-jay-flowers] After a persona retirement reduced the artifact count from seven to five, `artifacts.md` gave the new count in its body but kept the old count in its frontmatter description and envelope table; PR #549 fixed the omissions tracked in issue #545. [content-accuracy-20261207T180235-jay-flowers, content-accuracy-20261207T180237-jay-flowers] Treat frontmatter descriptions as public copy: they appear in Open Graph previews and search snippets. [content-accuracy-20261207T180235-jay-flowers, content-accuracy-20261207T180237-jay-flowers]

Recompute counts when the definition of what qualifies changes, not just when entries are added or removed. [content-accuracy-20261216T224121-jay-flowers] After the panel definition changed from every discovered persona to manifest-registered reviewers, the count was 8, not 11: 9 canonical agents minus 3 content personas plus 2 repo-local reviewers. [content-accuracy-20261216T224121-jay-flowers] Counts are factual claims under convention-pack rule FA-002, even when they appear in a sentence or paragraph whose scope has already been corrected. [content-accuracy-20261216T224121-jay-flowers]

When qualifying a headline figure, account for the remainder in the same sentence rather than leaving readers to find it later: “48 of them work with the default Obsidian backend; the other 7 need Logseq.” [content-accuracy-20261214T195653-jay-flowers] Likewise, verify “every” and “all” against the actual inventory, or list what the page covers instead. [content-accuracy-20261217T193044-jay-flowers] The Configuration page claimed to cover every configuration file in `.uf/`, but omitted `.uf/preflight.yaml`, which the site's changelog tells readers to use, and `.uf/sibling-repos.yaml`. [content-accuracy-20261217T193044-jay-flowers]

Avoid reproducing growing, versioned lists in evergreen blogs, tutorials, and glossary-style references. [content-accuracy-20261219T205335-jay-flowers] The 8-phase-pipeline blog post still named four constitutional principles after the constitution grew to six, and a terminology sweep missed the stale list. [content-accuracy-20261219T205335-jay-flowers] Link to the authoritative list, or give only the count if it is useful; in this case the count changes once per MINOR amendment rather than with every list edit. [content-accuracy-20261219T205335-jay-flowers]

## Update every surface affected by a change

When retracting or narrowing a capability claim, search the whole site for its distinctive wording before merging, including landing-page cards, section intros, persona tables, and role guides. [content-accuracy-20261208T143314-jay-flowers, content-accuracy-20261208T183124-jay-flowers] In PR #555, “reducing human checkpoints from two to one” survived on a projects index card and in two intro or table locations after the source section was rewritten. [content-accuracy-20261208T183124-jay-flowers] Search for the wording readers actually see, such as “checkpoints from two to one,” rather than relying on a synonym like “autonomous drafting.” [content-accuracy-20261208T143314-jay-flowers]

Make the Website Documentation Gate work both ways: add docs when a feature merges, and audit sibling website repositories for published docs to remove when a spec or OpenSpec change is closed without merging. [content-accuracy-20261206T230522-jay-flowers] When removing docs for a feature that never shipped, search the entire published tree (`content/`, `config/`, and `layouts/`) for the feature name, flag, and page slug, paying particular attention to sibling See Also sections and CLI flag tables. [content-accuracy-20261206T230524-jay-flowers] Check the changelog for false claims that the feature shipped, but leave historical `openspec/changes/` records untouched because they are planning artifacts, not published pages. [content-accuracy-20261206T230524-jay-flowers] Distinguish stale references from legitimate uses of adjacent terms: mentions of “cursor” in sandbox `--ide` selection or MCP client lists should survive the cleanup. [content-accuracy-20261206T230524-jay-flowers]

When a changelog announces a removal, update pages that still present the component as current in the same change. [content-accuracy-20261203T185738-jay-flowers] At minimum, add retirement banners to the component's guide and hero pages using the existing banner pattern, and reword benefit claims that still present it as a flagship integration. [content-accuracy-20261203T185738-jay-flowers] The reverse applies when publishing a versioned reference for a shipped tool: update roadmap horizons and “not built yet” notes in the same PR, especially if an index links to both pages in adjacent sentences. [content-accuracy-20261220T182828-jay-flowers]

After a mechanical rename that touches titles or leads, compare the resulting text with sibling content for collisions. [content-accuracy-20261210T165419-jay-flowers] Changing `/review-pr` to `/uf.review-pr` made one published blog title byte-identical to a sibling title that already used the new form. [content-accuracy-20261210T165419-jay-flowers]

## Check links, references, and release dates

A green Hugo build does not prove plain Markdown internal links resolve: Hugo validates `ref` and `relref` shortcodes, not those links. [content-accuracy-20261203T185735-jay-flowers] Derive a hand-written URL from the content file path or its frontmatter slug, not from the page title, and grep the content tree to verify the target before merging. [content-accuracy-20261203T185735-jay-flowers] A rebuilt changelog linked to `/docs/reference/configuration/` because the page was titled “Configuration,” but the file was `config.md` and the page lived at `/docs/reference/config/`. [content-accuracy-20261203T185735-jay-flowers]

Verify that a reference contains the explanation the link promises, not merely that the page exists. [content-accuracy-20261208T143316-jay-flowers] A sample-config comment sent readers to the configuration reference for `workflow`, but the reference documented six sections and never mentioned it. [content-accuracy-20261208T143316-jay-flowers] Search the target for the key term and check the diff rather than trusting the PR description's account of what landed. [content-accuracy-20261208T143316-jay-flowers]

When rebuilding a changelog from release notes, cross-check the dates against the releases page and verify that they follow the version sequence. [content-accuracy-20261203T185736-jay-flowers] One rebuild put v0.14.0 at 2026-05-05 and v0.13.0 at 2026-05-06, an inversion made easier for readers to spot by the changelog's own invitation to cross-check the releases page. [content-accuracy-20261203T185736-jay-flowers]
