---
tag: docs-drift
author: jay-flowers
category: gotcha
created_at: 2026-11-30T00:10:47Z
identity: docs-drift-20261130T001047-jay-flowers
tier: draft
as_of: "website@d7d0126668f994133180f60268608eb60ee6d7ac"
---

In the unbound-force/website repo, Hugo's build (and CI) validates internal links and build integrity but never external URLs, so links pointing outside the repository ship unverified — a blind spot in the Zero-Waste "no dead links" mandate. When a README or content page adds an external link, verify it resolves by fetch (or gh api repos/<org>/<repo>/contents/<path>) before merge. Verified example: the org-level CONTRIBUTING guide lives at .github/CONTRIBUTING.md INSIDE the unbound-force/.github repo (nested path, confirmed via contents API; the repo-root CONTRIBUTING.md 404s), so README links to https://github.com/unbound-force/.github/blob/main/.github/CONTRIBUTING.md are correct — do not "fix" them to the root path.
