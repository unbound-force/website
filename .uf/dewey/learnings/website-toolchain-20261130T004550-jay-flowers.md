---
tag: website-toolchain
author: jay-flowers
category: gotcha
created_at: 2026-11-30T00:45:50Z
identity: website-toolchain-20261130T004550-jay-flowers
tier: draft
as_of: "website@d7d0126668f994133180f60268608eb60ee6d7ac"
evidence:
  - "gh:unbound-force/website#464"
  - "gh:unbound-force/website#482"
  - "dewey:package.json"
  - "dewey:.github/workflows/ci.yml"
---

In unbound-force/website, npm does not install Hugo: package.json, package-lock.json, and node_modules/.bin contain no hugo binary while the dev/build scripts invoke a bare `hugo` from PATH. Hugo is a system prerequisite — CI installs Hugo 0.155.1 extended via the SHA-pinned peaceiris/actions-hugo@v3 in both .github/workflows/ci.yml and deploy-gh-pages.yml. AGENTS.md:28 falsely claimed "Hugo is installed via npm (through @thulite)" until PR #482 (issue #464); verify toolchain install claims against package manifests and CI workflow Setup steps before documenting them.
