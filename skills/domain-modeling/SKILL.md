---
name: domain-modeling
description: Resolve domain terminology, maintain a context glossary and record durable architectural decisions.
---

# Domain Modeling

Before writing, read [domain parameters](../../../docs/agents/domain.md) for glossary, context layout, decision location and writing rules. Defaults are one root CONTEXT.md and `docs/adr/`. If a root CONTEXT-MAP.md exists, follow it to the appropriate glossary and context-specific or system-wide decisions. Ask when the context is unclear.

Challenge conflicts with canonical terms as they arise. Offer a precise term for overloaded language. Probe concept boundaries with concrete edge cases. Check claims against code and surface contradictions for the user to resolve.

Write each settled term immediately using [CONTEXT-FORMAT.md](./CONTEXT-FORMAT.md). Keep the glossary about domain language. Create it on the first resolved term. Create a map or decision directory only as allowed by parameters, by default the ADR directory on the first ADR.

Offer a decision record only when it is hard to reverse, surprising without context and the result of a genuine trade-off. Use the configured owner and [ADR-FORMAT.md](./ADR-FORMAT.md) for the default format.
