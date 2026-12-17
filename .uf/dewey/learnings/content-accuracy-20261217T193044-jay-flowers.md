---
tag: content-accuracy
author: jay-flowers
category: gotcha
created_at: 2026-12-17T19:30:44Z
identity: content-accuracy-20261217T193044-jay-flowers
tier: draft
as_of: "website@51d2f60c3dd19c02bb89edff90c6a0aa34f2b048"
---

Universal quantifiers in website page descriptions are checkable against the repo's own scaffolded .uf/ directory — and they fail. The website Configuration page's broadened description claims "Every uf configuration file in .uf/", but the page covers config.yaml, review-matrix(.override).yaml, reviewer-capabilities.yaml, and model-matrix(.override).yaml only; .uf/preflight.yaml (which the site's own changelog tells readers to use) and .uf/sibling-repos.yaml are also uf-read configuration files with no coverage there. Enumerate the files instead of claiming totality, or verify "Every"/"all" against the directory listing before publishing.
