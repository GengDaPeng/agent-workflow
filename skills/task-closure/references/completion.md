# Completion

**Architectural impact**

Before declaring a task complete, ask whether today's requirements and constraints justify this approach even without a precedent in the codebase. Repetition alone cannot establish that a pattern fits. When reusing one, check whether its assumptions still hold and whether this change spreads a defect or extends a workaround beyond its purpose.

If the next similar task followed this example, what would become harder to change or verify, and why? Ground findings in concrete consequences supported by current evidence. For any finding, apply [finding disposition](finding-disposition.md) to distinguish problems introduced or amplified here from independent existing problems. Hypothetical future needs alone do not justify blocking delivery or adding abstractions.

A task is complete only when:

- evidence bound to the delivered version proves its task proposition;
- no `FIX_CURRENT` or required decision remains unresolved;
- every established out-of-scope problem has a durable reference;
- the non-proof boundary is explicit.

A parent goal is complete only when:

- completed child evidence covers every remaining clause of the parent proposition;
- all blocking edges and integration seams are closed;
- the combined system reaches the promised observable outcome;
- deferred work is durably tracked and does not contradict the claimed outcome.

Start at `NOT_DONE`. Report `DONE` only when the applicable evidence above is complete.

## Repair-loop stop

Stop routine item-by-item repair of a problem after three consecutive review rounds still leave it open (the 3+1 circuit breaker). After round 3 (or the project's overridden round limit), stop local incremental patching: the task owner returns to the project's design checkpoint (letting the configured design skill set the remodeling depth, or remodeling the design directly when none is configured), steps back from the review thread to re-examine root cause, architecture drift, out-of-bounds findings, and missed sibling locations, lands at most one consolidated revision, and submits it for one final full recheck (round 4 by default); if that recheck still does not close, stop hard and escalate to the reporting owner for decision. The project parameter file [`docs/agents/git.md`](../../../../docs/agents/git.md) may override the round-counting unit, round limit, consolidation rule, and escalation action. Commits and test reruns are not rounds; by default, different problems are counted separately, and a new finding number for the same root cause does not reset the count. Stop at once, without waiting for the limit, when authorization is missing, authoritative sources conflict, no viable path remains, or the next step needs an unauthorized destructive, production, or paid action.

Before deciding how to resume after a consolidation stop or hard stop, step back from the remaining finding numbers and audit the whole change against the original task proposition:

- **Whole-diff & added-mechanism audit**: inspect the full diff footprint (production vs test lines, touched boundaries) and list every mechanism accumulated across rounds (tables, triggers, locks, caches, custom parsers, test harnesses) to check whether the core proposition is already satisfied and whether review-driven bloat or upstream/out-of-scope intrusion has crept in.
- **Classify the loop before choosing an action**: distinguish a genuine core defect or broken design (remodel or split) from a review arms race where fixes for low-probability assumptions keep introducing new edge cases (stop chasing zero findings; reject unsupported or disproportionate demands, prune redundant mechanisms, or close and rebuild lean).
- **Verify before ruling; never renew a one-shot exception**: before authorizing any final single-point pass, verify every claimed constant, lock order, and upstream behavior directly against code and runtime facts. If a one-shot post-stop exception still fails to close, stop local patching permanently and escalate structurally (prune/revert, split, or close and rebuild) rather than granting repeated final passes.

On stop, pause only that problem and its dependent work, record each round's finding, repair, evidence version, and remaining cause in the original record, and request a decision from the reporting owner. Continue any other authorized, independent work; when none remains, report the evidence, open items, and resume condition.

## Report

For task closeout, return `DONE` or `NOT_DONE`, delivered-version evidence, unresolved items, and the non-proof boundary. For parent closeout, also return clause-to-child evidence coverage, the integration result, and durable deferred work.
