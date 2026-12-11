---
tag: reference-check
author: jay-flowers
category: gotcha
created_at: 2026-12-11T14:14:05Z
identity: reference-check-20261211T141405-jay-flowers
tier: draft
as_of: "website@6526f2e76fa37c7dc8ad0b073e7858f5654aa6e6"
---

scripts/check-reference.py's check_slash runs over every line of content/docs/**/*.md, content/blog/**/*.md and layouts/**/*.html — code fences included — and errors on any /token preceded by whitespace, a backtick or an opening paren whose name is not a uf-shipped slash command. Tokens containing "/" (paths like /docs/foo) and slash-prefixed words inside longer code spans (gaze/v2) are exempt; bare inline-code tokens are not. Documenting non-uf slash-like tokens — /v2 as a Go module suffix, /gaze-local as a user-created OpenCode command — needs phrasing that avoids the leading-slash form, or the reference check stays red on every content-touching PR and the weekly main run.
