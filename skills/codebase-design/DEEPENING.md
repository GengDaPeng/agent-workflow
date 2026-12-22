# Deepening

Use the [module vocabulary](SKILL.md). Find a rule that callers currently have to coordinate and ask whether one module could enforce it through a smaller interface. Keep separate responsibilities separate when they have different owners, lifetimes or failure semantics.

## What can each dependency prove?

| Dependency | Useful way to exercise it | Where the evidence stops |
| --- | --- | --- |
| In-process computation or state | Exercise real behaviour through the caller's interface. Combine pieces when the same invariant holds them together. | Sharing a process alone says little about shared responsibility. |
| Locally substitutable storage | A compatible local engine can expose query or mapping errors. | Check engine-specific constraints, locking and concurrency on the relevant engine. |
| Remote service you own | A port and an in-memory adapter can isolate policy, retries and partial failure. | The real contract, transport and timeout behaviour need integration evidence. |
| External dependency | A focused substitute can model provider responses and failures without real effects. | Verify assumptions against the applicable provider contract or authorised test environment. |

Keep a seam internal if only the implementation needs it. Expose configuration, state and failure information to callers when it changes what they can safely do next. Weigh the cost of a new adapter against an existing reliable way to observe the outcome.

## What protection survives the change?

Exercise the behaviour through the proposed interface. Check which existing tests would still catch a broken rule, an unhandled failure or an integration error. A new happy-path test can leave an old failure mode completely uncovered.

When changing tests is in scope, replace superseded tests only after establishing that their independent protection survives and deletion is authorised. Keep distinct integration evidence. Flag unprotected behaviour or a missing test seam when the assignment is design only.
