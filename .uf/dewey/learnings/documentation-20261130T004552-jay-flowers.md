---
tag: documentation
author: jay-flowers
category: pattern
created_at: 2026-11-30T00:45:52Z
identity: documentation-20261130T004552-jay-flowers
tier: draft
as_of: "website@d7d0126668f994133180f60268608eb60ee6d7ac"
---

When contributor docs must reference an externally-pinned tool version, point at the CI workflow pin (e.g., .github/workflows/ci.yml) as the source of truth rather than duplicating the version number in prose — duplicated numbers drift on the next CI bump; file references do not. Docs recommending a rolling install channel (e.g., `brew install hugo`) while CI pins an exact version should explicitly direct contributors to match the CI-pinned version to preserve local/CI build parity.
