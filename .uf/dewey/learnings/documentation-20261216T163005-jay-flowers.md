---
tag: documentation
author: jay-flowers
category: gotcha
created_at: 2026-12-16T16:30:05Z
identity: documentation-20261216T163005-jay-flowers
tier: draft
as_of: "website@f9041ce506ef55957da077a917f8a6c642772b48"
---

When documenting agent-pipeline enforcement machinery on user-facing website pages, internal gate error codes do not make readable prose. uf.unleash's enforcement checks surfaced on common-workflows.md as "a missing human decision, an undeclared step, or an unrelayed escalated advisory" — the last phrase is the SYNTH-004 escalated_advisory_unrelayed hold transliterated; it appears nowhere else on the site and is unparseable to a mid-level developer new to the project. Translate gate names into reader-facing outcomes (e.g., "a review advisory it must show you before continuing") or drop the enumeration and let the behavior sentence ("stops to ask you rather than decide on its own") carry the meaning — the exit message explains the specific case when a user actually hits it.
