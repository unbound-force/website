---
topic: cli-reference-and-positioning
tier: draft
compiled_at: 2026-12-14T06:23:58Z
compiled_by: dewey-distill-auto
synthesis_model: gpt-6.2-sol
sources:
  - cli-reference-and-positioning-1
  - cli-reference-and-positioning-2
  - cli-reference-and-positioning-3
---

# cli-reference-and-positioning

## OpenSpec Constitution Alignment

For Unbound Force website proposals, assess Constitution Alignment against the website project constitution at `.specify/memory/constitution.md`: Content Accuracy, Minimal Footprint, and Visitor Clarity. [cli-reference-and-positioning-1] Do not substitute the organization-level constitution from `unbound-force/unbound-force`, whose principles are Autonomous Collaboration, Composability First, Observable Quality, and Testability. [cli-reference-and-positioning-1]

All 6 Divisor reviewers flagged the use of the wrong constitution as a CRITICAL finding in the CLI reference and positioning spec review. [cli-reference-and-positioning-1] The OpenSpec `config.yaml` context block referenced the organization-level constitution, which may have led the initial artifact generator to use it. [cli-reference-and-positioning-1] Verify which constitution governs the specific project before drafting a proposal. [cli-reference-and-positioning-1]

## Homepage and Stack Table Locations

The homepage source, `content/_index.md`, contains only YAML frontmatter; `layouts/home.html` renders the entire homepage and has no stack or tools table. [cli-reference-and-positioning-2] The stack table appears in `content/docs/getting-started/_index.md` (the “What is Unbound Force?” page) and `content/docs/getting-started/quick-start.md`. [cli-reference-and-positioning-2]

The CLI reference and positioning spec review flagged tasks targeting `content/_index.md` for a stack table update as a HIGH finding. [cli-reference-and-positioning-2] When writing specs that change the homepage or a stack table, read the source files to verify the edit locations rather than inferring them from page URLs. [cli-reference-and-positioning-2]

## Section Index Weights and Sidebar Order

For the website’s Hugo/Doks theme, use `weight: 10` in section index (`_index.md`) frontmatter to match the existing section indexes. [cli-reference-and-positioning-3] Top-level sidebar ordering is controlled by menu entries in `config/_default/menus/menus.en.toml`, not by frontmatter weight. [cli-reference-and-positioning-3] Matching a section index’s frontmatter weight to its menu weight (for example, `weight: 35`) is harmless but breaks the established convention; the code review Architect flagged this as a LOW finding. [cli-reference-and-positioning-3]
