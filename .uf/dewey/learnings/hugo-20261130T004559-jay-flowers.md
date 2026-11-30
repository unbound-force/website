---
tag: hugo
author: jay-flowers
category: gotcha
created_at: 2026-11-30T00:45:59Z
identity: hugo-20261130T004559-jay-flowers
tier: draft
as_of: "website@d7d0126668f994133180f60268608eb60ee6d7ac"
evidence:
  - "https://raw.githubusercontent.com/Homebrew/homebrew-core/HEAD/Formula/h/hugo.rb"
  - "https://gohugo.io/installation/macos/"
---

Hugo v0.170.0 removed the extended and extended/deploy editions — WebP encoding moved into the standard edition and Sass is now transpiled by Dart Sass instead of embedded LibSass. Homebrew's hugo formula (0.170.1) builds the deploy edition (tags: withdeploy, CGO_ENABLED=0), so `brew install hugo` cannot deliver an "extended" binary and no hugo-extended core formula exists. Install-doc claims about package-manager editions must be verified against the formula/build tags at publish time (parent-verified during PR #482 review, correcting a child reviewer's incorrect hugo-extended-formula claim).
