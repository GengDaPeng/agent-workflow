# Finding disposition

The minimum correct fix closes the root cause everywhere it remains active inside the task proposition and affected subgraph. Investigate all same-root locations. Change those needed for acceptance or invariants.

| Disposition | Required result |
|---|---|
| `FIX_CURRENT` | This work caused the regression or the task cannot pass with it present. Fix and bind proof to the delivered version. |
| `TRACK_ISSUE` | The problem stands independently of this task. Return a tracking request. Implementation verifies, creates or reuses durable work and returns its reference. If the claim fails verification, reclassify as `INSUFFICIENT_EVIDENCE` without creating an artifact. |
| `DECISION_REQUIRED` | Missing/conflicting authority or a material behavior, ownership, trust or scope choice requires the user. Pause dependent work, return a decision package. The user chooses the outcome and any durable forum. Resolve delegated technical choices locally. |
| `INSUFFICIENT_EVIDENCE` | Record the decisive gap for an unsupported claim. No repair or mandatory follow-up. Missing required acceptance evidence keeps the task `NOT_DONE`. |

Assign each finding exactly one disposition, reason, evidence and required reference. Reviewer classification is provisional until its result exists. A future capability stays a nonblocking note unless an authorized owner accepts it for tracking.

Recheck scope for a new/changed owner, authority, trust boundary, store, session, lifecycle, domain, consumer, acceptance or proof, or work exceeding one fresh context. Return `DECISION_REQUIRED` for necessary work beyond the proposition. Track independent established problems. Preserve in-scope work and evidence. After a decision, `to-tickets` owns any split.
