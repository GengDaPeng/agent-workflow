---
name: map-semantic-units
description: Build or recover a compact or full semantic map for design, implementation, test or review.
---

# Map Semantic Units

## Persist and recover

Before dependent implementation, persist one versioned map, including for solo work. Use the location in [review parameters](../../../docs/agents/review.md), otherwise a task-local file linked from the durable task entry. A task card/design can hold the complete contract. Name its maintainer and give every consumer the location and version. After compression, resumption or handoff, reread the map and cited evidence, check its binding and stop only work depending on unrecoverable decisions.

## Choose the smallest form that holds

Honor the design checkpoint's choice. Otherwise:

- No semantic change: explain in one line why behavior, owner, invariant, consumer and proof remain unchanged. No map file.
- Compact: bounded change inside one existing owner, with owner, lifecycle, authority, state and failure/recovery unchanged.
- Full: other semantic changes. Escalate for ambiguity, regardless of file count or grade.

## Build the map

Start with the proposition and authoritative evidence. Split objects only at differences in identity, owner, lifecycle, invariant, authority or failure/recovery. Trace declared capabilities to real consumers. Record accepted decisions as made, rejected alternatives only for a still-relevant reason, provenance only when validity depends on it, and edges that affect success, failure, recovery or retirement.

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

## Challenge only when disputed

The maintainer checks current evidence before implementation. Seek a clean-context challenge only for unclear authority, an irreversible boundary, contradictory evidence or a disputed map. Return `MAP-OK` or one `MAP-CHALLENGE` naming disputed object/edge, claim, evidence, impact and smallest correction. Resolve in this map, with at most one targeted recheck. For unresolved authority, return the project decision package and stop dependent work.

## Consume the same contract

Design from the map, fix the owner/root cause, and test the oracle at the lowest direct seam. Each additional layer needs a distinct reachable risk. Review actual writers, consumers and omissions independently. Report proven risks immediately and challenge an incorrect map.

Update the same map before dependent work or handoff when any decision, proposition, owner, object, invariant, edge, proof or non-proof boundary changes. For version-only movement, inspect the delta before refreshing `Bound to`.
