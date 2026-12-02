# Writing Agent Briefs

Post a durable handoff when an accepted item lacks execution context. The tracker configuration names the execution-contract owner. For a PR, describe what the existing diff accomplishes and what the next agent must finish.

Use domain behavior, interfaces, types, signatures and config shapes. Avoid line numbers, volatile paths and implementation recipes. Give each outcome an independently verifiable criterion.

```markdown
## Agent Brief

**Category:** bug / enhancement
**Summary:** <one-line outcome>
**Current behavior:** <observed behavior or state of the diff>
**Desired behavior:** <result, edge cases and errors>
**Key interfaces:** <contracts affected and why>
**Acceptance criteria:**
- [ ] <observable result under stated conditions>
**Out of scope:** <adjacent work excluded>
```
