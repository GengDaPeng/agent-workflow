---
name: codebase-design
description: Design deep modules, choose interfaces and seams, or improve testability and code navigation.
---

# Codebase Design

Use the following terms consistently when designing or restructuring code.

| Term | Design question |
|---|---|
| Module | What function, class, package or cross-tier slice has one caller-facing interface and an implementation? |
| Interface | What must callers know, including types, invariants, order, errors, configuration and performance? |
| Implementation | Which details live inside the module? |
| Depth | How much behavior can a caller exercise for the interface they must learn? A shallow interface exposes nearly all the complexity. |
| Seam | Where can behavior change without editing code at that location? |
| Adapter | Which concrete implementation satisfies the interface at that seam? |
| Leverage | What do callers or tests gain per unit of interface? |
| Locality | Where do changes, knowledge, bugs and verification concentrate? |

Measure depth by caller leverage. Try fewer operations and simpler parameters. Apply the deletion test: if deleting a module removes complexity, reconsider the pass-through. If the complexity spreads to callers, the module earns its place.

Use the interface as the test surface. Accept dependencies and return results where practical. Internal seams can stay private even when internal tests use them. Require two justified adapters before introducing a port.

To deepen a cluster, classify its [dependencies](DEEPENING.md). To explore alternative interfaces, [design it twice](DESIGN-IT-TWICE.md).
