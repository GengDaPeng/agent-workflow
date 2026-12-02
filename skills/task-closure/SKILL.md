---
name: task-closure
description: Classify findings, bound root-cause repairs, stop repair loops and judge task or parent completion.
---

# Task Closure

Fix four facts from the goal and authoritative sources before changing, reviewing or closing work:

- **Goal proposition** — the parent's observable outcome.
- **Task proposition** — the independently verifiable part assigned here.
- **Affected subgraph** — producers, writers, consumers, projections, invariants and failure/recovery paths that can verify or falsify it.
- **Non-proof boundary** — what this work and evidence leave unproved.

If one is unknown, report the smallest decisive gap. When work outgrows the task, return the boundary and accepted remaining goal. The caller routes a clear multi-task goal to `to-tickets` and owns tracker, authorization and PR actions.

## finding-disposition

For findings, root-cause repair or scope drift, use [finding-disposition.md](references/finding-disposition.md).

## completion

For task/parent closeout or the repair stop line, use [completion.md](references/completion.md). Load both branches only if doing both jobs.
