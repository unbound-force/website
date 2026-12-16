---
tag: documentation-accuracy
author: jay-flowers
category: pattern
created_at: 2026-12-16T16:24:39Z
identity: documentation-accuracy-20261216T162439-jay-flowers
tier: draft
as_of: "website@f9041ce506ef55957da077a917f8a6c642772b48"
---

When documentation records a toolchain floor bump for an installable tool, sweep sibling pages for runnable copy-paste examples that pin the old version — blog CI recipes with a hard-coded setup-go go-version, tutorials, quickstarts. The floor change makes those examples silently depend on GOTOOLCHAIN=auto forwarding (or fail under GOTOOLCHAIN=local), and reference-check tooling rarely covers blog content.
