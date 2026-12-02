# Completion

Default `NOT_DONE`. Return `DONE` only with delivered-version proof, no open `FIX_CURRENT` or required decision, durable references for every established out-of-scope problem and an explicit non-proof boundary. For a parent, map every clause to child evidence, close blocking edges and integration seams, verify the combined observable outcome and track deferrals consistent with that outcome.

## Repair-loop stop

Stop routine item-by-item repair of a problem after three consecutive review rounds still leave it open (the 3+1 circuit breaker). After round 3, pause incremental patching so the task owner can step back from the review thread, re-examine root cause, architecture drift, out-of-bounds findings, and missed sibling locations, land at most one consolidated revision, and submit it for a 4th full recheck; if round 4 still does not close, stop hard and escalate to the reporting owner for decision. The project parameter file [`docs/agents/git.md`](../../../../docs/agents/git.md) may override the round limit or consolidation rule. Commits and test reruns are not rounds; different problems are counted separately; a new finding number for the same root cause does not reset the count. Stop at once, without waiting for the limit, when authorization is missing, authoritative sources conflict, no viable path remains, or the next step needs an unauthorized destructive, production, or paid action.

On stop, pause only that problem and its dependent work, record each round's finding, repair, evidence version, and remaining cause in the original record, and request a decision from the reporting owner. Continue any other authorized, independent work; when none remains, report the evidence, open items, and resume condition.

## Report

Return `DONE` or `NOT_DONE`, versioned evidence, open items and non-proof boundary. For a parent include clause coverage, integration result and durable deferrals.
