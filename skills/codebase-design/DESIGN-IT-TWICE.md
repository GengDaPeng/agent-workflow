# Design It Twice

Compare alternatives when different placements of responsibility could change the outcome. Reuse the [module vocabulary](SKILL.md) and the project terms named in [domain parameters](../../../docs/agents/domain.md) (default `CONTEXT.md` at the root).

Anchor the comparison in a real call site. Identify the invariant, dependencies and failure the caller must handle. Include the current implementation as a baseline. Dropping a layer, reusing a mature component or changing an existing interface may resolve the issue without adding a module.

## Explore the disagreement

Vary a decision that matters. For a reservation, one design might let the caller coordinate the transaction, another might let the module own it. A caller reserving several items atomically exposes a trade-off that a single-item example would hide. Show enough of each interface and its use to expose preconditions, ordering, failures and the work left to the caller.

Explore directly when you can compare the alternatives fairly. Independent designers can help when assumptions are entrenched or genuinely different constraints call for separate investigation. When delegation is appropriate and authorised, give each a fresh context with the same source paths, use cases, vocabulary and constraints. Vary the design question, keep the bar for evidence the same and withhold preferred solutions.

## Choose on evidence

Trace the same success, failure and likely requirement change through each viable design. Check depth, locality, seam placement and the cost of testing [dependencies](DEEPENING.md). Which callers get simpler, who now owns the hard part, and what could reverse the recommendation?

Respect any requested comparisons. Where the evidence rules out an option, show the decisive counterexample. If a remaining uncertainty could change the choice, identify the observation that would settle it. Hand changes to agreed contracts or decisions back to the authorised owner before adoption.
