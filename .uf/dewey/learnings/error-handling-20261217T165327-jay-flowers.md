---
tag: error-handling
author: jay-flowers
category: gotcha
created_at: 2026-12-17T16:53:27Z
identity: error-handling-20261217T165327-jay-flowers
tier: draft
as_of: "website@b9eabb67af30073cadcdad6f87f64972205747ab"
---

Under `set -o pipefail`, a `producer | grep` pipeline fails OPEN when the producer errors and grep exits 1 (no match on empty or partial input): pipefail returns the rightmost non-zero exit, so grep's 1 masks the producer's failure and the pipeline reads as "no match" instead of a search error. Fail-closed search pipelines must surface the producer's status separately — capture output first (`out=$(producer) || rc=$?`, fail on rc != 0) or inspect `${PIPESTATUS[@]}` after the pipeline. Related trap in the same shape: `grep -q` exits on the first match and can SIGPIPE the producer on inputs larger than the pipe buffer, turning a real match into a non-zero pipeline status under pipefail; dropping `-q` (or redirecting to /dev/null) keeps grep reading to EOF so the producer always completes.
