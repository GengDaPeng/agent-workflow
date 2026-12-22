---
name: wayfinder
description: Chart or advance a shared issue-tracker map of decisions for a multi-session effort. Follow dependencies, resolve connected questions and hand off accepted decisions.
disable-model-invocation: true
---

# Wayfinder

Use this manually invoked skill for exploration that spans sessions. A shared map lets the next person see what has been decided, which questions are ready and what still depends on a choice. Define the **destination** in terms of the result needed for handoff. Let that result determine which questions belong on the map.

**Exploration ends when the necessary decisions are settled.** Hand off implementation unless the map's Notes explicitly include it and the current assignment authorises it. A decision ticket, a convincing prototype or a completed investigation cannot by itself change a formal rule.

Read the project's [issue tracker](../../../docs/agents/issue-tracker.md) and [Git parameters](../../../docs/agents/git.md). Use their account, relationship, closure, evidence, branch and cleanup rules. Apply the defaults below where unspecified. Respect the scope of the current request. For a read-only assessment or draft, inspect the sources and return the proposed changes without claiming, publishing or editing anything.

## The map

Use one issue labelled `wayfinder:map` as the index. Decision tickets are child issues. Refer to them by linked title. Keep detailed evidence and answers on their own tickets. Find open work through the tracker rather than copying an open list into the map.

```markdown
## Destination

<what reaching the end of this map looks like — the spec, decision, or change this effort is finding its way to. One or two lines; every session orients to it before choosing a ticket.>

## Notes

<domain, skills to consult, standing preferences and scope limits>

## Decisions so far

<!-- Link resolved decisions here. Keep the full answer and evidence on the ticket. -->

- [<closed ticket title>](link) — <one-line gist of the answer>

## Not yet specified

<!-- In-scope uncertainties that need a prior answer before a precise question can be stated. -->

## Out of scope

<!-- Exclusions and their reasons. Link excluded tickets here. -->
```

### Tickets

Give each child a decision with a recognisable answer. Split it when independent questions have different owners, evidence or blockers. Use the real issue ID as its identity.

```markdown
## Question

<the decision or investigation this ticket resolves>
```

Label each decision ticket with one of the [ticket types](#ticket-types). By default use only `wayfinder:` labels. Follow any required project state labels without treating a decision as an implementation assignment.

**Dependencies.** Use native parent and blocking relations. Use a body convention only where the tracker lacks that relation. An edge is satisfied only by a close reason accepted by the tracker configuration. Without a configured rule use closed status. A ticket closed as out of scope can still block a dependent that requires a completed answer.

**Frontier.** Query open, unclaimed children with a decision type and every blocking edge satisfied. Apply any additional project restrictions. Ordinary execution issues never qualify. Check the real dependency and assignee state again when choosing a ticket, including one named by the user.

## Ticket types

- **`wayfinder:research`** — Use `research` for source-backed facts. Check the actual version and setting at issue. Investigate directly when the relevant evidence is already in reach. Use independent investigators for separable questions when delegation is authorised and useful. See [research evidence](#research-evidence).
- **`wayfinder:prototype`** — Use `prototype` to distinguish alternatives by observation. Link the authorised evidence and explain what the experiment cannot decide. Wait for human feedback when the outcome depends on experience or preference.
- **`wayfinder:grilling`** — Use `grilling` for unresolved choices. Present a recommendation and wait for the responsible person's decision. Use `domain-modeling` when the meaning of a domain concept or a durable model decision is at stake. Write only to authorised destinations.
- **`wayfinder:task`** — Perform an authorised prerequisite, such as preparing an isolated sample. If a person must act, identify the specific missing action. Record the result and safe pointers needed downstream. Keep secrets out of tickets.

## Chart the map

Establish the destination and exclusions from the request and existing decisions. Use `grilling` for consequential ambiguity. If a single investigation settles the question and no map was requested, return the answer directly.

For a requested map, draft or create the index and each question you can state, including blocked questions. Use **Not yet specified** for in-scope uncertainties whose question depends on a pending answer. Keep exclusions under **Out of scope**. When authorised to publish, create issues before wiring their real IDs and read back the labels, parents and edges. A chart-only assignment stops at the map.

## Work through the map

Load the current map and relevant decisions, including applicable Notes. Respect a named ticket or stopping point. Otherwise choose ready work whose answer will unlock the most useful next decision. Another session may already own a ticket. For authorised ticket work, assign the unclaimed ticket to the configured account (defaulting to the developer driving the map) and verify the claim before proceeding. Resume an existing claim only when its handoff or working context is clear. A shared account alone cannot establish that another session has stopped.

**Follow the decisions that become possible.** Once an answer is recorded, refresh the frontier. Continue with related ready questions when the mandate covers them, claiming and resolving each separately. If a library's documented capability settles a dependent technical question, reuse that evidence once the applicable version and configuration are confirmed. If the next question asks whether users can tolerate a lost feature, keep it open for the decision maker. Only the dependent work waits.

### Research evidence

A read-only fact check needs no branch or worktree. Cite the source, version, observed fact and limitations in the authorised handoff. Where a resolution comment suffices, record the evidence there. If a durable report is required, the ticket stays open until the required artifact is available.

For retained research, follow project isolation rules. Use a dedicated Wayfinder worktree and branch for shared artifacts and separate child worktrees for parallel writers. The default research branch is `research/<research-issue-number>-<topic>`. Give each writer a distinct scope and destination. When authorised, commit reports on their assigned branches, integrate child results into the parent before closure and link the exact integrated commit and path from the ticket. Verify the cited artifact exists there.

After the resolution is recorded and the ticket is closed, verify each child is clean, its commit is reachable from the parent and no one still uses it. Remove only dedicated child worktrees and branches covered by cleanup authority. Ask first unless the user or project already authorises the specific cleanup. Protect the parent and any unrelated work.

### Resolve and reconcile

Record each answer as a resolution comment with its evidence, decision maker where relevant and remaining limits. Close with the appropriate reason and add a linked one-line gist to **Decisions so far**. Re-read live state before writing to preserve concurrent changes. If a claim or dependency has changed, pause affected work and reconcile it first. Verify the comment, closure, index and dependencies. After an interrupted write, check what landed and resume at the missing part.

Promote newly clear questions out of **Not yet specified** and wire their dependencies. When a decision changes, revisit affected tickets, edges and prior conclusions. Preserve the superseded record and point to its replacement. Move excluded items to **Out of scope** with the reason and link. Reassess dependent questions before treating any as ready.

At handoff, identify the decisions reached, open dependencies and destination for formal adoption. A map indexes the evidence. Only the project's authorised writeback to the responsible specification or code establishes the adopted rule.
