---
name: tdd
description: Implement test-first or select test design, verification execution, evidence reuse and stop rules.
---

# Test-Driven Development

Read [testing parameters](../../../docs/agents/testing.md) for mandatory coverage, environment, data, resource, first-run, rerun, reuse and seam-agreement policies. Use the [domain glossary and decisions](../../../docs/agents/domain.md) (default root CONTEXT.md). The project owns acceptance and delivery approval.

## test-design

For test or proof changes, read [test-design.md](references/test-design.md). Consult [tests.md](references/tests.md) for assertion shape and [mocking.md](references/mocking.md) for collaborator isolation.

## verification-execution

To run checks or reuse evidence, read [verification-execution.md](references/verification-execution.md).

## verification-stop

Before adding a proof layer, test support, fault injection or tests for verification tools, read [verification-stop.md](references/verification-stop.md) and return the boundary decision.

## Red → green loop

For test-first implementation use both [test design](references/test-design.md) and [verification execution](references/verification-execution.md). Work one observable behavior at a time. Run one test red on the missing behavior, correct setup failures separately, then make the smallest change to pass. Refactor after green and rerun affected tests before the next slice. Standalone reference requests finish within their selected branch.
