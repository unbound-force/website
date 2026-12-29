---
tag: ci-cd
author: jay-flowers
category: context
created_at: 2026-12-29T22:16:15Z
identity: ci-cd-20261229T221615-jay-flowers
tier: draft
as_of: "unbound-force/website@130f8b2c7eec23975566f56568a37cacdbb2a0d9"
---

pr-scope.yml pin versions skew across org repos after the website bump to v0.14.2 (597a30fc38b5ed107fb7e51997a6911ff6266700): v0.14.2 classifies .uf/schemas/ JSON-schema rollouts as toolkit output so they skip full CI, but repos still pinned at v0.12.0 (3b0ce8bf47183be402df9eaec16644c213eee5f7 — replicator#220 and dewey#293 at adoption) keep treating .uf/schemas/ additions as code and will run their full CI matrix on the next toolkit rollout. Each needs the same one-line repin, deriving the SHA from the v0.14.2 annotated tag per CI-002 (tag object 7783ebf20d1c73005b0486b99f036f17744f734d dereferences to the pinned commit).
