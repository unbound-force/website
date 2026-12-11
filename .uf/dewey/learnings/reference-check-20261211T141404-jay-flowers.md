---
tag: reference-check
author: jay-flowers
category: gotcha
created_at: 2026-12-11T14:14:04Z
identity: reference-check-20261211T141404-jay-flowers
tier: draft
as_of: "website@6526f2e76fa37c7dc8ad0b073e7858f5654aa6e6"
---

scripts/check-reference.py's check_slash treats any /token preceded by whitespace, a backtick, or an opening paren in content/ prose as a claimed uf slash command (SLASH_RE), with no allowlist beyond changelog/roadmap directories. Website prose that mentions Go module-path suffixes (a bare backticked `/v2`) or user-created local commands (`/gaze-local`) fails the check — and because the check also runs weekly on the default branch, the failure persists after merge until prose or checker changes. Authoring rule: write version suffixes inside the full module path (`github.com/unbound-force/gaze/v2` — the preceding character is a letter, so the regex does not match) or without the leading slash ("the v2 suffix"), and reserve bare `/name` code spans for commands uf actually ships; a genuinely-needed local-command mention requires either an allowlist entry in the checker (the SLASH_SKIP_DIRS / CONFIG_RETIRED precedent) or an explicit maintainer decision to accept the red.
