# Finding disposition

## Root-cause minimum

A minimum fix closes the root cause wherever it still falsifies the task proposition. Use the affected subgraph to guide investigation and verification, then change only the nodes needed for that outcome. A review may legitimately examine more locations than the fix changes.

When a same-root location would still falsify the current acceptance criteria or invariant, include it in the current fix. When a valid problem forms an independent proposition, owner, authority, lifecycle, or consumer and the current proposition can still be proved honestly without changing it, persist it as follow-up work instead of expanding the task.

## Dispose every finding

Separate the problem claim from a suggested repair. A preference or an opportunity to improve a valid solution can go directly to the decision maker without entering this table. For each actual finding, select one current disposition.

| Disposition | Use when | Required result |
|---|---|---|
| `FIX_CURRENT` | The current work introduced the regression, or the task cannot satisfy its acceptance criteria or invariants while the problem remains. | Fix and bind relevant verification to the delivered version. |
| `TRACK_ISSUE` | The problem is established, but resolving it is an independent proposition or crosses into a new owner, authority, lifecycle, or consumer without preventing honest completion of the current proposition. | Return a tracking request; the implementation workflow verifies the claim, then creates or reuses the project's durable task artifact and returns its reference. If verification rejects the claim, reclassify it as `INSUFFICIENT_EVIDENCE` and do not create an artifact. |
| `DECISION_REQUIRED` | A necessary next step conflicts with a binding decision, lacks authority or would cross the approved boundary. | Pause only dependent work. Route the question, evidence, recommendation and consequences using [the decision rules](../SKILL.md#when-the-evidence-challenges-a-decision). After resolution, re-evaluate the underlying finding under the effective decision. |
| `INSUFFICIENT_EVIDENCE` | Available evidence does not establish the claimed problem. | Record the decisive evidence gap; do not repair or create mandatory follow-up from the unsupported claim. |

The initial classification is provisional. Close the item only when its required result exists. More than one valid implementation does not create a decision gate. A rejected repair proposal does not disprove a defect. Keep the obligation to fix a regression even if its remedy needs a decision.

`INSUFFICIENT_EVIDENCE` describes a claim the evidence cannot establish. Missing evidence required for delivery leaves the task `NOT_DONE`. A future capability becomes `TRACK_ISSUE` only after an authorized owner accepts it as intended work. Otherwise leave it as a non-blocking note.

## Stop scope drift

Re-evaluate the task proposition before proceeding when work would introduce or change any of the following:

- a formal owner, authority, trust boundary, store, session, or independent lifecycle;
- another business domain's behavior or a different real consumer;
- the acceptance proposition or the evidence needed to prove it;
- a unit of work that no longer fits one fresh implementation context.

If the work remains authorized and necessary, keep it in the current fix. If necessary work no longer fits the mandate, return `DECISION_REQUIRED` and identify the boundary that must change. If it is an established finding that is independently valid but not necessary, return `TRACK_ISSUE` and continue only within the original proposition. Preserve completed in-scope work and evidence; do not turn discovery into an unbounded patch loop. After a decision, any required multi-task structure is owned by the calling workflow (routing to `to-tickets` when installed, or confirming the split with the user before creating tickets), not this contract.

Return the disposition, reason, evidence, and follow-up or decision reference when required.
