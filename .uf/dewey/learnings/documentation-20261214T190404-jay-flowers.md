---
tag: documentation
author: jay-flowers
category: gotcha
created_at: 2026-12-14T19:04:04Z
identity: documentation-20261214T190404-jay-flowers
tier: draft
as_of: "website@83c904c48c2515cf7a2808e70c7dbfac6b00a1fe"
---

When summarizing a machine-parsed input format for the website, every literal token the parser requires must survive the summary. The /uf.run-pipeline-plan plan-file grammar requires a literal `Change:` keyword before the kebab-case change name (upstream openspec/changes/run-plan-command design decision D4), but the website prose ("Each item names its issues and a change name") omitted it — leaving the example line as the sole, under-specified spec, so a reader following the prose writes an unparseable item. Prose that describes a file format should state the item grammar with its literal tokens, not paraphrase it.
