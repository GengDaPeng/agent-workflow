# Completion

## Architectural impact

Before declaring a task complete, ask whether today's requirements and constraints justify this approach even without a precedent in the codebase. Repetition alone cannot establish that a pattern fits. When reusing one, check whether its assumptions still hold and whether this change spreads a defect or extends a workaround beyond its purpose.

If the next similar task followed this example, what would become harder to change or verify, and why? Ground findings in concrete consequences supported by current evidence. For any finding, apply [finding disposition](finding-disposition.md) to distinguish problems introduced or amplified here from independent existing problems. Hypothetical future needs alone do not justify blocking delivery or adding abstractions.

A task is complete (and passes Task Owner acceptance) only when all five criteria hold:

1. **Goal & scope alignment**: evidence bound to the delivered version proves every clause of the task proposition within agreed scope; every established out-of-scope problem has a durable reference and the non-proof boundary is explicit.
2. **Design fidelity & principle alignment**: rules, workflows, and UI specified by the task card, specs, or approved designs are delivered faithfully (with real-runtime UI checks where required by project parameters). Uncodified details, omitted pieces, and edge handling align with the system's core design goals and principles, frontline user commonsense, and project-configured mainstream benchmarks; whenever a design gap fails those principles, diverges sharply from commonsense, or has a clearly better and simpler alternative, pause the affected part and escalate upward with concise options.
3. **Ruling & self-decision compliance**: disclosure is not justification—uncodified minor adjustments (self-decision / implicit-adjustment list) and newly added behavioral branches must both stay strictly outside the project's controller and user ruling gates **and** uphold clean target-state modeling (never weakening production schemas, types, or required invariants merely to avoid updating test fixtures or callers, nor using deterministic heuristics to guess natural-language intent); any change crossing a ruling gate, masking a structural deadlock, or requiring invented business rules/patch algorithms to reach `0 MUST` must pause and escalate rather than enter the self-decision list.
4. **Minimal mechanism & footprint health**: core facts remain single-owner with justified mechanisms only; review core-area net diff and newly added mechanisms—any net expansion on a slimming/refactoring task, or any task reaching three or more review rounds, accounts for each added block's necessity or prunes it before declaring `DONE`.
5. **Verification & review closure**: required verification and independent review pass on the delivered version, all `FIX_CURRENT` items and required decisions are closed, and fixes address real reachable root causes.

A parent goal is complete only when:

- completed child evidence covers every remaining clause of the parent proposition;
- all blocking edges and integration seams are closed;
- the combined system reaches the promised observable outcome;
- deferred work is durably tracked and does not contradict the claimed outcome.

Start at `NOT_DONE`. Report `DONE` only when the applicable evidence above is complete.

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

For task acceptance/closeout, record `DONE` or `NOT_DONE` together with objective facts only: delivered-version evidence, core-area net diff and newly added mechanisms (with justification when a slimming task grew or reached ≥3 review rounds), out-of-ruling-gate self-decisions (omit if none), unresolved items, and the non-proof boundary. For parent closeout, also return clause-to-child evidence coverage, the integration result, and durable deferred work.
