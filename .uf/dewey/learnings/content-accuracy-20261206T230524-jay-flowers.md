---
tag: content-accuracy
author: jay-flowers
category: gotcha
created_at: 2026-12-06T23:05:24Z
identity: content-accuracy-20261206T230524-jay-flowers
tier: draft
as_of: "website@d0bf426502c54cc4f7ed2c029404bad157144011"
---

Website documentation can ship for a feature that never did: this site published a full getting-started guide, a blog post, and a CLI flag-table row for `uf init --platform` from OpenSpec changes whose doc tasks were marked complete, while the underlying feature PR (unbound-force spec 035) was closed unmerged and the flag never existed in any release. When removing never-shipped feature docs: (1) grep the entire published tree (content/, config/, layouts/) for the feature name, the flag, and the page slug — sibling See Also sections and CLI flag-table rows are the usual dangling-reference spots; (2) check the changelog for false shipped claims; (3) leave historical openspec/changes/ records untouched — they are planning artifacts, not published pages; (4) expect remaining mentions of adjacent terms (e.g. "cursor") to belong to real unrelated features (sandbox --ide selection, MCP client lists) that must survive the cleanup. Verify announced flags against the actual shipped binary's flag registration before publishing, not just the spec's task checkboxes.
