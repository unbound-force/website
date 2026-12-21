---
topic: documentation
tier: draft
compiled_at: 2026-12-21T06:26:47Z
compiled_by: dewey-distill-auto
synthesis_model: gpt-6.2-sol
sources:
  - documentation-20261130T004552-jay-flowers
  - documentation-20261130T172506-jay-flowers
  - documentation-20261130T172508-jay-flowers
  - documentation-20261130T180205-jay-flowers
  - documentation-20261208T143321-jay-flowers
  - documentation-20261208T183127-jay-flowers
  - documentation-20261213T163843-jay-flowers
  - documentation-20261214T190404-jay-flowers
  - documentation-20261214T200329-jay-flowers
  - documentation-20261218T221706-jay-flowers
  - documentation-20261218T221706-jay-flowers-2
---

# documentation

## Keep contributor instructions aligned with CI

When CI pins a tool version, point contributors to the workflow that owns the pin (for example, `.github/workflows/ci.yml`) instead of repeating the version number in prose, where it can drift after the next CI update. [documentation-20261130T004552-jay-flowers]

If the docs recommend a rolling install channel such as `brew install hugo`, explicitly tell contributors to match the exact version pinned in CI so their local builds use the same version. [documentation-20261130T004552-jay-flowers]

## Sync workflow context along with configuration

Before documenting an upstream feature, grep the site's content tree for its name; if the site has never mentioned it, define it in one sentence at first mention and add it to the relevant lifecycle or feature list. [documentation-20261130T172506-jay-flowers]

A link to the configuration reference does not introduce `unattended distill` or tell readers how to invoke it, so establish that workflow context before telling readers they must recalibrate it when the model changes. [documentation-20261130T172506-jay-flowers, documentation-20261130T180205-jay-flowers]

Define internal terms such as `group_learners` and “uncited learnings” inline, and reconcile upstream paths such as `.uf/dewey/config.yaml` with the destination page's vault layout and site conventions before merging. [documentation-20261130T180205-jay-flowers]

When a tutorial gains a canonical section, update its lead and frontmatter description so search results and section listings reflect the expanded scope. [documentation-20261130T172508-jay-flowers] In website issue #481, four pages linked to Distill Grouping Calibration, but the tutorial description still advertised only embedding and synthesis providers. [documentation-20261130T172508-jay-flowers]

## Verify references and correct samples in place

Treat every “see the reference” pointer in prose or a sample comment as a promise that the destination answers the reader's question; read the target section, because a link checker only confirms that the URL resolves. [documentation-20261208T143321-jay-flowers]

In unbound-force/website#555, the sample showed seven blocks, but its comment sent readers looking for `workflow` to a reference that listed six sections and did not cover that key. [documentation-20261208T143321-jay-flowers, documentation-20261208T183127-jay-flowers] Either extend the reference to explain the behavior or make the annotation self-contained, for example: “Legacy block — no effect; safe to delete.” [documentation-20261208T143321-jay-flowers, documentation-20261208T183127-jay-flowers]

When a correction retracts part of a sample, remove or clearly annotate the retracted lines in the sample itself so readers don't copy invalid settings. [documentation-20261213T163843-jay-flowers] Revise the surrounding prose too, especially any lead-in that still promises the feature the correction retracts. [documentation-20261213T163843-jay-flowers]

## Document what commands accept, where they work, and what they print

When describing a machine-parsed format, spell out the item grammar in prose, including every required literal token. [documentation-20261214T190404-jay-flowers] For `/uf.run-pipeline-plan`, state that the literal `Change:` keyword must precede the kebab-case change name rather than leaving that requirement implicit in an example. [documentation-20261214T190404-jay-flowers]

When `uf init` installs a command in every project but its guardrails target one repository, explain up front that installation does not establish general usability: tell readers whether they can run it elsewhere and what happens if they try. [documentation-20261214T200329-jay-flowers] Make the Quick Reference row reflect that scope rather than presenting the command as generally usable and qualifying it only at the end of the section. [documentation-20261214T200329-jay-flowers]

Derive a tutorial's Expected Output block by running or tracing the exact commands the tutorial provides, then reproduce the actual output verbatim. [documentation-20261218T221706-jay-flowers] The council-review-action tutorial's discovery step prints a single comma-separated `Discovered personas:` line, not a multiline report grouped by role. [documentation-20261218T221706-jay-flowers]

## Check numerical claims across the entire site

When a roster changes, grep all of `content/`, including blog posts, for present-tense claims and update them or explicitly date them as historical. [documentation-20261218T221706-jay-flowers-2] The Divisor council grew from five to six review personas, with nine canonical roles in total: six review and three content. [documentation-20261218T221706-jay-flowers-2] Updating only the getting-started pages leaves older blog claims in conflict with the docs and fails FA-002's requirement for consistent numerical claims. [documentation-20261218T221706-jay-flowers-2]
