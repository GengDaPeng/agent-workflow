---
name: to-tickets
description: Split an implementation goal into verifiable tickets, confirm dependencies and publish the approved set.
---

# To Tickets

1. Read supplied sources in full, including ticket comments. Check current code, specifications, decisions and the glossary in [domain parameters](../../../docs/agents/domain.md) (default root CONTEXT.md).
2. Draft tracer-bullet vertical slices. Each delivers one independently verifiable user outcome across relevant layers. Keep preparation with its consumer. Merge overlapping discovery, owners, setup and evidence while the outcome stays reviewable. Split distinct lifecycles or work that benefits from independent delivery. Record only dependencies that prevent starting.
3. For a wide refactor that cannot stay green in vertical slices, expand with the new form beside the old, migrate callers in independently green batches, then contract. If batches only work together, use a shared integration branch and final integrate-and-verify ticket.
4. Present numbered titles, outcomes and blockers. Map every parent clause and contract seam to a ticket or durable follow-up. Ask about granularity, genuine blockers and splits/merges. Revise until approved.
5. Immediately before publication, read [tracker parameters](../../../docs/agents/issue-tracker.md) for commands, relations, close semantics, labels, readback, stop state and next owner. Reuse a source ticket as parent. For several sources forming one task, create a task linking them all. Without a source, create a parent only for multiple tickets. All slices, even sequential ones, are children. Show exact set, relations and labels and obtain explicit confirmation.
6. Create parent, then children with native parent relations where supported. Wire blockers in a second pass with real IDs and native relations where available. Apply configured intake/type labels (fallback `ready-for-agent`). Read back every parent, child and edge against the approved set. Stop and report partial state on mismatch. Stop at the configured publication state and hand off to its owner.

<issue-template>

## Parent

Parent reference. Omit for a native relation or standalone ticket.

## What to build

End-to-end behavior. Include only the decision-rich part of a prototype when it captures an accepted decision better than prose.

## Acceptance criteria

- [ ] Observable, independently checkable outcome.

## Blocked by

List blockers or “None (can start immediately)”. Omit for native edges.

</issue-template>
