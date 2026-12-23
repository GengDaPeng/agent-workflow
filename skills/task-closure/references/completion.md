# Completion

## Architectural impact

Before declaring a task complete, ask whether today's requirements and constraints justify this approach even without a precedent in the codebase. Repetition alone cannot establish that a pattern fits. When reusing one, check whether its assumptions still hold and whether this change spreads a defect or extends a workaround beyond its purpose.

If the next similar task followed this example, what would become harder to change or verify, and why? Ground findings in concrete consequences supported by current evidence. For any finding, apply [finding disposition](finding-disposition.md) to distinguish problems introduced or amplified here from independent existing problems. Hypothetical future needs alone do not justify blocking delivery or adding abstractions.

A task is complete (and passes Task Owner acceptance) only when all five criteria hold:

1. **Goal & scope alignment**: evidence bound to the delivered version proves every clause of the task proposition within agreed scope; every established out-of-scope problem has a durable reference and the non-proof boundary is explicit.
2. **Design fidelity & principle alignment**: use the currently effective requirements and approved design, including superseding decisions. Check workflows and UI against actual user scenarios and applicable project benchmarks. A counterexample that defeats a required outcome blocks acceptance. Offer improvements to a valid solution separately. A missed exploratory target is not a failed requirement unless the agreement made it binding.
3. **Ruling & self-decision compliance**: check both authority and quality. Trace approved changes to the original decision. Inspect consequential unprescribed choices and new branches for unnecessary user burden, weakened schemas or types to fit tests, invented rules, and deterministic guesses at natural-language intent. Disclosure cannot cure an unauthorized choice. Use [the decision rules](../SKILL.md#when-the-evidence-challenges-a-decision) when a boundary must change.
4. **Minimal mechanism & footprint health**: keep one owner per core fact. Check the core-area net diff and new mechanisms. Account for each added block or prune it when a slimming or refactoring task grows, or when a task reaches three or more review rounds. Judge what the change costs and protects. A shorter diff can hide work moved to callers or a lost safeguard. Keep explicit size constraints binding.
   Include the affected tests in that judgment. Check what new failures they
   catch, whether any now guard only retired behavior, and what extra work
   unrelated changes will trigger in CI. Justify material increases in
   recurring cost with the protection they provide.
5. **Verification & review closure**: required checks and independent review pass on the delivered version. All `FIX_CURRENT` items and required decisions are closed, and fixes address reachable root causes. Verify the promised end state across components. Separate local passes cannot establish an untested integration. Confirm the agreed deliverable actually reached its destination before reporting delivery.

A parent goal is complete only when:

- completed child evidence covers every remaining clause of the parent proposition;
- all blocking edges and integration seams are closed;
- the combined system reaches the promised observable outcome;
- deferred work is durably tracked and does not contradict the claimed outcome.

After handoff or compaction, recover the original requirements, approvals, delivered version, evidence and applicable review history before deciding. A summary or green status can help locate evidence. Start at `NOT_DONE`. Report `DONE` only when the applicable evidence above is complete.

## Repair-loop stop

Stop routine item-by-item repair of a problem after three consecutive review rounds still leave it open (the 3+1 circuit breaker), or stop at once without waiting for the limit when authorization is missing, authoritative sources conflict, no viable path remains, or the next step needs an unauthorized destructive, production, or paid action. Commits and test reruns are not rounds; by default, different problems are counted separately, and a new finding number for the same root cause does not reset the count. The project parameter file [`docs/agents/git.md`](../../../../docs/agents/git.md) may override the round-counting unit, round limit, consolidation rule, escalation action, and whether any post-hard-stop exception exists.

- **On immediate stop (at any round)**: pause only the blocked problem and its dependent work, record the concrete blocker, evidence version, and resume condition in the original record, and request the needed decision or authorization from the designated responsible owner (keeping existing write-authorization bounds unchanged).

On any consolidation stop (round 3 by default) or post-consolidation hard stop (round 4 by default):

1. **Audit the whole change before choosing an action**: step back from remaining finding numbers and audit the full diff (production vs test footprint, touched boundaries) and every mechanism accumulated across rounds (tables, triggers, locks, caches, custom parsers, test harnesses) against the original task proposition. Record in the original record: the task proposition, added-mechanism inventory, remaining cause/risk, evidence version, and recommended structural disposition.
2. **Classify the loop**: distinguish a genuine core defect or broken design (remodel at the project's design checkpoint or split/close structurally) from a review arms race where fixes for low-probability assumptions keep introducing new edge cases (stop chasing zero findings; separate claim validity from disproportionate demands via [finding disposition](finding-disposition.md), prune redundant mechanisms, or recommend structural reset).
3. **Act strictly within stop-stage bounds**:
   - **At the consolidation stop (round 3)**: return to the project's design checkpoint (letting the configured design skill set the remodeling depth, or remodeling directly when none is configured), verify every claimed constant, lock order, and upstream behavior against active rulings and code/runtime facts, **prioritize deleting misguided heuristic or patch branches accumulated in earlier rounds rather than refining them**, land **at most one** consolidated revision, and submit it for **one** full recheck (round 4 by default; this is the default consolidation recheck, not a post-hard-stop exception).
   - **At the post-consolidation hard stop (round 4 still open)**: pause only that problem and its dependent work, record each round's finding, repair, evidence version, and remaining cause in the original record, and escalate to the reporting owner. **Default: zero further agent-initiated repair passes exist after the post-consolidation hard stop.** Only when project parameters explicitly allow a post-hard-stop one-shot exception—and verified code/runtime facts confirm the issue is single-point and erasable in one commit without disproportionate bloat—may the project's designated responsible agent (e.g., Controller) authorize that **single** post-hard-stop pass, recording the target problem/root cause, authorized scope, evidence version, fail condition, and consumption result in the original record. That **agent-level** exception is **non-renewable** and consumed **at most once per task** (across finding IDs, re-opened threads, and fresh contexts); once exhausted (or when inapplicable), agents lose all autonomous repair authority and must escalate directly to the **human user** with full footprint/mechanism audit facts. When escalating to the human user: recommend structural disposition (prune/revert, split, or close and rebuild) whenever design muddle or patch bloat remains; if bloat is absent and only a tiny, deterministic single-point fix remains, explicitly include **user-authorized in-place completion on the existing PR** as a pragmatic option. **Never close an existing PR and copy its changes into a new branch/PR merely to reset the round counter.**

Continue any other authorized, independent work; when none remains, report the evidence, open items, and resume condition.

## Report

Record `DONE` or `NOT_DONE` with delivered-version evidence, core-area net diff, added mechanisms and the justification required by criterion 4. Reference approved changes. Include material self-decisions with reasons and effects, unresolved items and the non-proof boundary. For parent closeout, give clause-to-child coverage, the integration result and durable deferred work.

Keep conclusions as narrow as the evidence. If the only verified result is a draft, report where it is and what remains for delivery. When the draft itself was the requested outcome, judge that outcome without inventing another stage.
