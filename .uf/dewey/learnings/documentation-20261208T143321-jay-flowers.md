---
tag: documentation
author: jay-flowers
category: gotcha
created_at: 2026-12-08T14:33:21Z
identity: documentation-20261208T143321-jay-flowers
tier: draft
as_of: "website@ba4adfc231fcf7136c3abfae407f2d236b5e1743"
---

A pointer that says 'see the X reference' is a promise the target page must fulfill, and link checkers will not catch its failure — they verify the URL resolves, not that the destination answers the question the pointer raises. The config-tutorial workflow block's comment says 'no effect — see the configuration reference', but the reference documents six config sections and never mentions workflow, so the pointer dangles even though every link on the page checks green. When adding a see-also pointer in prose or code comments, read the target section and confirm it covers the referenced behavior; if it does not, either extend the target page or make the pointer self-contained.
