---
topic: hugo-permalinks
tier: draft
compiled_at: 2026-12-21T06:28:37Z
compiled_by: dewey-distill-auto
synthesis_model: gpt-6.2-sol
sources:
  - hugo-permalinks-20261207T133403-jay-flowers
  - hugo-permalinks-20261216T162207-jay-flowers
  - hugo-permalinks-20261216T162220-jay-flowers
  - hugo-permalinks-20261216T190043-jay-flowers
  - hugo-permalinks-20261217T154030-jay-flowers
  - hugo-permalinks-20261217T165152-jay-flowers
---

# hugo-permalinks

## How docs permalinks are configured

The Unbound Force website sets `docs = "/docs/:sections[1:]/:slug/"` in `config/_default/hugo.toml`, and an explicit frontmatter `slug` pins the final URL segment [hugo-permalinks-20261207T133403-jay-flowers, hugo-permalinks-20261216T162220-jay-flowers, hugo-permalinks-20261217T154030-jay-flowers].

The site convention is to set an explicit `slug` when a page’s title differs from its filename and on every blog or tutorial page [hugo-permalinks-20261207T133403-jay-flowers]. For example, `slug: "custom-reviewer"` on a tutorial page gives it the permalink `/docs/tutorials/custom-reviewer/` [hugo-permalinks-20261216T162220-jay-flowers].

## Adding and reviewing internal links

Use the permalink Hugo actually generates rather than guessing from the file tree or the page title [hugo-permalinks-20261216T162207-jay-flowers, hugo-permalinks-20261217T154030-jay-flowers]. Before flagging a link as broken, check the permalink configuration and how sibling pages link to the same target [hugo-permalinks-20261217T154030-jay-flowers]. If existing prose uses a title-derived URL that the build does not serve, either update those links to the generated permalink or set the target page’s `slug` explicitly to serve the URL they already use [hugo-permalinks-20261216T162207-jay-flowers].

CI runs `hugo --minify --gc` without a link checker, and the Doks sidebar uses generated permalinks, so a successful build and working sidebar do not establish that hardcoded prose links work [hugo-permalinks-20261216T162207-jay-flowers]. Run `npm run build` locally and click through the prose links in the generated site [hugo-permalinks-20261216T162207-jay-flowers].

## Open Conflicts

**Title fallback.** Several reports say that when frontmatter omits `slug`, Hugo uses the URLized title: `config.md` (“Configuration”) serves at `/docs/reference/configuration/`, and `cli.md` (“uf CLI Reference”) serves at `/docs/reference/uf-cli-reference/` [hugo-permalinks-20261216T162220-jay-flowers, hugo-permalinks-20261216T190043-jay-flowers, hugo-permalinks-20261217T154030-jay-flowers, hugo-permalinks-20261217T165152-jay-flowers]. Issue #397 attributed 18 broken internal links to filename-based URLs for those two pages and `devenv-setup.md` (“Development Environment Setup”), reported at `/docs/getting-started/development-environment-setup/` [hugo-permalinks-20261207T133403-jay-flowers]. One report counted seven pages linking to `/docs/reference/configuration/`, and another reported 13+ valid links to `/docs/reference/configuration/#review-council-configuration`, illustrating how filename-based checks can produce false positives under the title-fallback behavior [hugo-permalinks-20261216T190043-jay-flowers, hugo-permalinks-20261217T165152-jay-flowers].

**Filename fallback.** A report for Hugo 0.155.1 with Thulite/Doks says that without explicit `slug` frontmatter, `:slug` uses the file’s base name, not the title, so `config.md` serves at `/docs/reference/config/` and prose links to `/docs/reference/configuration/` return 404 [hugo-permalinks-20261216T162207-jay-flowers].
