---
tag: reference-check
author: jay-flowers
category: gotcha
created_at: 2026-12-20T18:28:29Z
identity: reference-check-20261220T182829-jay-flowers
tier: draft
as_of: "website@bf7db231bb1e8f21c6bcb27014b80732ba3a6941"
---

check-reference.py's slash validation (check_slash) scans every line of content/docs/** — frontmatter and fenced code blocks included — and raises an ERROR for any `/command` token that `uf init` or the uf repository's own .opencode/commands does not ship; only content/docs/changelog/ and content/docs/roadmap/ are skipped (SLASH_SKIP_DIRS). A website page documenting another org's tool (e.g. zero-dot-force/vibe-check's `/vibe-check`) therefore produces one permanent false-positive slash ERROR per mention on every check run (weekly plus every content PR). PRs that add pages for non-uf tools must pair the page with a SLASH_SKIP_DIRS entry for that tool's docs directory — the constant's comment already frames skip dirs as command names that are "not claims about the current [uf] release" — or teach the check the tool's shipped command set; otherwise the check's genuine drift signal (real `/uf.*` typos, removed commands) drowns in noise.
