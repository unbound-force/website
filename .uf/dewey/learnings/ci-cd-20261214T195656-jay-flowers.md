---
tag: ci-cd
author: jay-flowers
category: gotcha
created_at: 2026-12-14T19:56:56Z
identity: ci-cd-20261214T195656-jay-flowers
tier: draft
as_of: "website@5f73dca291b8bcac3bc6f31cf13ef9e1c0f2ae6a"
---

A GitHub Actions step that authenticates with the default `${{ github.token }}` cannot remediate cross-repo access by 'checking the token's access': that token is scoped to the current repository, and `gh release view --repo <other-owner>/<repo>` succeeds only because the target repo is public. If a lookup against another org repo fails, the realistic causes are (a) the repo was renamed/deleted, (b) it became private, or (c) rate limiting — and the fix for (b) is to plumb in a dedicated PAT/GitHub App token, not to adjust the existing token. Error/skip messages should name the concrete remediation (confirm the repo is public, or supply a token with access) rather than 'check token access'.
