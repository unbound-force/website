---
topic: gaze-multi-language-docs
tier: draft
compiled_at: 2026-12-14T06:24:13Z
compiled_by: dewey-distill-auto
synthesis_model: gpt-6.2-sol
sources:
  - gaze-multi-language-docs-20260823T180509-jay-flowers
  - gaze-multi-language-docs-20260823T180524-jay-flowers
  - gaze-multi-language-docs-20260823T180525-jay-flowers
---

# gaze-multi-language-docs

## Preserve work across pipeline sessions

For documentation-only OpenSpec changes on the Unbound Force website, `/uf.unleash` creates OpenSpec artifacts and modifies content files but leaves them uncommitted until `/uf.finale` [gaze-multi-language-docs-20260823T180509-jay-flowers]. During `gaze-multi-language-docs`, a session break after implementation and code review left the branch clean, so the entire pipeline had to be rerun [gaze-multi-language-docs-20260823T180509-jay-flowers].

Commit the spec artifacts as soon as they are created with the message `wip: openspec artifacts`, then commit implementation changes at each phase checkpoint rather than waiting for `/uf.finale` [gaze-multi-language-docs-20260823T180509-jay-flowers].

## Check related pages for stale wording

When changing the framing on a primary documentation page, search related team pages, indexes, and guides for the old wording; `grep -r "for Go" content/` catches most instances of the old Gaze wording [gaze-multi-language-docs-20260823T180524-jay-flowers].

During spec review, Guard found that `content/docs/team/gaze-tester.md` and `content/docs/projects/_index.md` still said “for Go” while the project page was being updated to “Go-native with multi-language support” [gaze-multi-language-docs-20260823T180524-jay-flowers]. Tester also found that the tester guide’s “30+ types” side-effect count would conflict with the project page’s expanded “48+ types” taxonomy [gaze-multi-language-docs-20260823T180524-jay-flowers]. The review findings were addressed by adding tasks and spec requirements [gaze-multi-language-docs-20260823T180524-jay-flowers].

## Target homepage badge edits by project link

The badge markup in `layouts/home.html` repeats across the Gaze, Dewey, and Replicator cards, so matching the badge alone can fail with `Found multiple matches for oldString` [gaze-multi-language-docs-20260823T180525-jay-flowers]. Make the `oldString` context unique by including the parent anchor with the project-specific link; for Gaze, include the `<a href="/docs/projects/gaze/"` line [gaze-multi-language-docs-20260823T180525-jay-flowers].
