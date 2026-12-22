---
name: task-closure
description: Route proposed changes to agreed decisions, classify findings and scope disputes, repair a root cause across its affected surface, or judge task acceptance, completion, and when a repair loop must stop.
---

# Task Closure

A task is a **proposition to prove**, not a file list or a collection of patches. Project-specific Issues, statuses, approvals, PR actions, and durable trackers remain owned by the calling project workflow.

## Fix the proposition

Before changing, reviewing, or closing work, fix these four facts from the user's goal and the current authoritative sources:

- **Goal proposition**: the observable outcome the parent goal promises.
- **Task proposition**: the independently verifiable part assigned to the current task.
- **Affected subgraph**: the current producers, writers, consumers, projections, invariants, and failure / recovery paths that can confirm or falsify the task proposition.
- **Non-proof boundary**: what the current task and evidence do not establish.

Recover missing facts from the original mandate, applicable rulings and current evidence. If a gap remains, state what it prevents you from deciding and continue independent work. Do not silently substitute an implementation idea, file boundary, review comment, or child task for the proposition.

When the current task proposition no longer carries the required work, report that boundary and the accepted remaining goal; do not design child tasks here. If one clear goal now needs multiple execution Issues, the calling workflow routes it to `to-tickets` when installed (or confirms the split with the user and creates tickets under its own tracker rules when `to-tickets` is not installed).

## When the evidence challenges a decision

Investigate and choose unspecified methods within the existing mandate. A better alternative to a valid solution is a proposal. It need not block delivery.

Before replacing an agreed choice, give the responsible party the evidence, costs and remaining uncertainty. Authorized local choices belong to the task owner. Refer shared contracts, formal technical rulings and unresolved technical disputes to the designated project authority. The user retains product intent, scope, risk and reserved approvals. If authority is unclear after checking the original record, return the gap to the caller.

A missed case or faulty premise can reopen any decision. Report a harmful counterexample even without a replacement. Pause only dependent actions. Follow the effective decision until superseded. On approval, update the original record within granted permissions and recheck affected evidence. The decision alone cannot close a review finding.

## Read only the active branch

- **Classifying a finding, repairing a root cause, or controlling scope drift**: read [finding-disposition.md](references/finding-disposition.md).
- **Checking a candidate against the acceptance criteria, closing a task or parent goal, or deciding whether a repair loop must stop**: read [completion.md](references/completion.md).

Read both references only when the action needs both.
