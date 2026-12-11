---
tag: ci-cd
author: jay-flowers
category: gotcha
created_at: 2026-12-11T13:06:39Z
identity: ci-cd-20261211T130639-jay-flowers
tier: draft
as_of: "website@2248af1c31f8f559d1119d6b48dab623cb8815f4"
---

On Hugo 0.155.x extended, `css.Sass` falls back to embedded LibSass when `dart-sass-embedded` is not on PATH, so installing sass-embedded only in CI makes local `npm run build` use a different Sass compiler than production. Declare the Sass compiler in the project toolchain (or document the global install in the local setup steps) so local and CI builds are compiler-identical; otherwise LibSass tolerates SCSS that Dart Sass rejects and local green builds mask CI-only failures.
