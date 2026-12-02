# Design It Twice

For a selected candidate, show the user the constraints its [interface](SKILL.md) must satisfy, its [dependency categories](DEEPENING.md) and an illustrative sketch. Proceed immediately while they consider it.

Dispatch at least three fresh-context subagents in parallel. Brief each independently with files, coupling, [the applicable dependency category](DEEPENING.md) and what the seam hides. Supply [design vocabulary](SKILL.md) and the [project glossary](../../../docs/agents/domain.md) (default root CONTEXT.md). Give each a different goal:

- Maximize leverage with one to three entry points.
- Favor flexibility and extension.
- Make the most common caller trivial.
- Where relevant, design around ports and adapters.

Each returns the interface including types, invariants, order and errors, a usage example, hidden implementation, [dependency strategy and adapters](DEEPENING.md) and trade-offs. Present designs sequentially. Compare depth, locality and seam placement in prose, then recommend one or justify a hybrid.
