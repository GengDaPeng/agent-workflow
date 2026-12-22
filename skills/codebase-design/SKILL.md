---
name: codebase-design
description: Design or improve module interfaces, find deepening opportunities, place seams, improve testability or AI navigability, or supply deep-module vocabulary to another skill.
---

# Codebase Design

Judge a design from the work it takes off real callers. Start with a call that is awkward to write or easy to get wrong. Trace a change to the rule it relies on. Where must someone remember the rule, edit code, handle failure and prove the change worked?

Consider `reserve(item, quantity)`. If every caller checks stock, acquires a lock and releases it on failure, a short signature buys little. If the module arbitrates competing requests and tells callers how to handle a conflict, the same signature shields them from real complexity. Check what happens when a caller retries after losing the response.

## Shared vocabulary

Use these terms consistently when another skill asks for an architectural assessment. Use the project's own names for domain concepts.

- **Module** — anything with an interface and an implementation, from a function to a slice spanning several tiers.
- **Interface** — everything a caller must know for correct use, including ordering, invariants, configuration, errors and relevant performance limits as well as types.
- **Implementation** — how the module delivers the behaviour behind that interface.
- **Seam** — a place where behaviour can vary without editing the code that uses it. Deciding where to put the seam is separate from choosing what sits behind it.
- **Adapter** — a concrete way to satisfy the interface at a seam. Production storage and an in-memory substitute can play the same role with different guarantees.
- **Depth** — how much behaviour a caller or test can rely on for the interface it has to learn. A **deep module** hides consequential decisions. A **shallow module** exposes most of the work. Counting lines or parameters misses both.
- **Leverage** — the capability callers gain through that interface.
- **Locality** — how well knowledge, changes and verification concentrate around the rule they serve.

## Does the module earn its place?

**Deletion test.** Mentally inline or remove the layer. What breaks, and where does the complexity go? If all callers now need to coordinate retries, the module was doing useful work. If only a forwarding call disappears, consider removing it or using an existing component directly. Check for obligations such as compatibility and error translation before declaring a wrapper redundant.

**Adapter test.** Name the variation that warrants the seam. A real production dependency and a faithful test substitute may justify one. A second hypothetical implementation alone buys little. Keep internal seams private when callers have no decision to make there.

**Interface as test surface.** Show how a caller observes success, refusal and recovery through the public operation. Make policy testable independently where useful. Keep proof of effects at the real integration point when correctness depends on storage, timing or transport. Use [Deepening](DEEPENING.md) to judge dependencies and existing tests.

## What would change?

Compare the current call and proposed call under the same normal case, failure and representative change. Identify which responsibility actually moves, what knowledge disappears from callers and any new coupling or cost. A rule that still has to be edited in every caller has gained little locality. Keep the existing structure when the alternative buys no meaningful improvement.

Use [Design It Twice](DESIGN-IT-TWICE.md) for a consequential trade-off or an explicit request for alternatives. When only one option fits, explain the decisive constraint and the evidence behind it. Respect the original assignment. Recommending an improvement grants no authority to implement it.
