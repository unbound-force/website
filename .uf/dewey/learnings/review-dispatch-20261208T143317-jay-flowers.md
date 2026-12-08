---
tag: review-dispatch
author: jay-flowers
category: gotcha
created_at: 2026-12-08T14:33:17Z
identity: review-dispatch-20261208T143317-jay-flowers
tier: draft
as_of: "website@ba4adfc231fcf7136c3abfae407f2d236b5e1743"
---

When a GitHub review is dismissed because new commits were pushed, its findings leave the visible record. An author who defers a finding should file a tracking issue at reply time; a deferral that exists only as a review reply is lost on dismissal and returns as an unaddressed finding on re-review. The file-then-reply pattern (issue number plus 'Not changed in this PR') keeps every deferral durable across dismissals.
