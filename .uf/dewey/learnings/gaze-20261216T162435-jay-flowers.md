---
tag: gaze
author: jay-flowers
category: gotcha
created_at: 2026-12-16T16:24:35Z
identity: gaze-20261216T162435-jay-flowers
tier: draft
as_of: "website@f9041ce506ef55957da077a917f8a6c642772b48"
---

When a website docs-sync PR documents a new Go toolchain floor for a tool installed via `go install ...@latest` (e.g. Gaze v2.9.0 needing Go 1.27.5), sweep every CI example on the site that installs that tool, not just the project page: setup-go pins GOTOOLCHAIN=local from the repo's go.mod (org-documented in the osv-transitive-scan recipe), so a tutorial using `go-version-file: go.mod` or a blog hardcoding an older `go-version` breaks its install step the moment the new release becomes @latest. On the unbound-force website, scripts/check-reference.py validates uf and Dewey version banners only — Gaze version claims have no automated drift check, so cross-page consistency is the reviewer's job.
