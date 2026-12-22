---
name: map-semantic-units
description: Decide whether a change needs a semantic map, maintain a compact or full map, or recover the contract for design, implementation, testing, review or handoff.
---

# Map Semantic Units

Use one contract across design, implementation, testing and review. Follow the project's workflow and [review parameters](../../../docs/agents/review.md). A project may require a map even if its PR parser accepts omission.

## Decide what needs to survive handoff

Verify actual owners, writers, consumers, invariants and failure paths in source beyond the named files. Resolve unknown impact before claiming an exemption. If the work has no semantic impact, confirm that ownership, behavior, consumers and proof are unchanged. No file is needed unless the project requires one. For semantic work, could a fresh session reconstruct the intended behavior, reasons and proof?

- **Full** for changes spanning owners, altering ownership, lifecycle, state transitions, authority, persistence schema, failure or recovery semantics, shared cross-boundary contracts, or carrying irreversible migration risk. Use it also when compact cannot express the critical edges unambiguously.
- **No map file** only if project rules allow it and full does not apply. There must be one implementer within one existing owner. The task, authoritative sources, code and automated tests must suffice for recovery. Use those sources directly. Omit the file and `[SEMANTIC-MAP]` section entirely.
- **Compact** for remaining bounded work within one owner. Preserve decisions, dependencies or invariants others could not reconstruct, especially where multiple implementers must agree on behavior.

Grade, file count, handoff, owner acceptance or independent review alone do not determine the form. A local focus fix can qualify for no file. Changing what a retry preserves across clients requires full even if the diff is tiny.

## Persist and recover

For a required map, reuse or create one current copy before dependent implementation. Name its maintainer and give consumers its location and version. Follow the project location and publication rules. Otherwise use a task-local file linked from the durable task entry. An existing document can carry the map if permitted and complete.

After compression or handoff, recover the assignment and effective decisions from the original records. Independent reviewers derive expected behavior before reading the author's map.

- **Without a map**, use the task, cited decisions, code and tests. A passing test shows what it asserts. If you cannot recover why a choice is binding, check the decision record before treating today's implementation as a requirement.
- **With a map**, compare `Bound to` and the cited evidence with the actual change. An updated SHA alone cannot prove that an older test exercised the changed path.

If a required map or decision is missing, identify the gap and pause only dependent work.

Reassess the form when new consumers or changed semantics surface. Before dependent work continues, obtain any required decision and update the same contract, creating a map if now required. A reviewer reports gaps to the maintainer without editing the contract.

## Build a required map

Start from the task proposition and authoritative evidence. Reuse formal owners; never invent an owner, authority, consumer, or future capability. Split units only where identity, owner, lifecycle, invariant, authority, or failure/recovery behavior differs.

### Compact map

```md
[SEMANTIC-MAP]
Form: compact
Task proposition: <observable outcome>
Maintainer: <agent or role responsible for updating this contract>
Decisions / reasons: <accepted task choices and rationale not recoverable from code; none if absent>
Owner: <single current owner>
Affected objects: <objects or relationships>
Invariants: <facts that must remain true>
Writers / consumers: <actual affected paths>
Proof / oracle: <observable evidence that decides the proposition>
Non-proof boundary: <what this task and evidence do not prove>
Bound to: <commit SHA or fixed working-tree diff>
```

### Full map

```md
[SEMANTIC-MAP]
Form: full
Task proposition: <observable outcome>
Maintainer: <agent or role responsible for updating this contract>
Decisions / reasons: <accepted task choices and rationale not recoverable from code; none if absent>
Bound to: <commit SHA or fixed working-tree diff>

| Object / fact | Owner | What changes | Writer / consumer | Invariant |
|---|---|---|---|---|

Critical edges:
- <trigger or writer> -> <owner / transition> -> <consumer or observable outcome>

Failure / recovery:
- <reachable failure and required stable outcome>

Proof / oracle:
- <observable evidence that decides each changed invariant>

Non-proof boundary:
- <explicitly unproved or deferred surface>
```

Record decisions when made; keep a rejected alternative only when its reason stops the same mistake from reopening. The map is a contract, not a transcript or implementation plan. Add provenance only when trust or validity depends on origin, and a critical edge only when it changes how the proposition succeeds, fails, recovers, or retires. A declared runtime capability must terminate at a real consumer.

## Challenge a required map only when disputed

The maintainer checks the map against current evidence before implementation. Use a separate clean-context challenge only when authority is unclear, an irreversible boundary is involved, evidence contradicts the map, or the map itself is the disputed claim.

A challenger returns `MAP-OK` or one bounded `MAP-CHALLENGE`: disputed object or edge, claim, evidence, impact, smallest correction. Resolve it in the same map with at most one targeted recheck; unresolved authority returns the project decision package and stops dependent work.

## Check the contract against reality

Implementation fixes the root cause. Tests must expose the relevant failure. Add a second layer for a distinct reachable risk. Review independently verifies actual writers and consumers beyond the author's account, including whether an exemption holds. Report proven risks immediately. Use `MAP-CHALLENGE` for a disputed map, not for a legitimately absent file.

The maintainer updates a required map before handoff or dependent work when the proposition, decisions, ownership, affected objects, invariants, edges or proof boundaries change. When only the version moves, inspect the delta before refreshing `Bound to`. If it affects a proof, identify what needs rechecking before carrying any result forward.
