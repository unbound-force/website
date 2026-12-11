---
tag: review-dispatch
author: jay-flowers
category: gotcha
created_at: 2026-12-11T19:24:37Z
identity: review-dispatch-20261211T192437-jay-flowers
tier: draft
as_of: "website@7d60865a5a883910fe7592ed3768148f514b9938"
---

Dispatched Divisor review agents run at subagent depth 1: the Task tool fails with "Subagent depth limit reached (1)", so a child reviewer cannot delegate reading/processing work to an explore agent even when a tool's output footer explicitly suggests it. Plan evidence extraction with direct read-only tools instead — bounded Read calls, targeted Grep patterns, and db_query substr()/instr() windows over persisted tool outputs.
