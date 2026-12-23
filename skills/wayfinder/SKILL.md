---
name: wayfinder
description: Plan work too large for one session by charting a shared issue-tracker map or resolving its decision tickets one at a time.
disable-model-invocation: true
---

Use a **shared map** on the repository’s issue tracker when an idea is too large to resolve in one session. Name the **destination** first: it might be a specification to hand off, an architectural choice, or a change such as a data migration. In any domain, that outcome determines which questions belong on the map. Each **decision ticket** holds one of those questions.

## Plan, don't do

The map is complete only when the decisions needed to reach the destination have been made and **Not yet specified** is empty. When the next step is implementation, hand it off. Include execution in the map only if the effort’s **Notes** explicitly call for it and the assignment authorises it.

## Refer by name

Refer to maps and tickets by their linked issue titles in narration and in **Decisions so far**. A title tells readers what was decided without making them open a bare number or slug.

## The Map

The map is a single issue on this repo's issue tracker, labelled `wayfinder:map` — the canonical artifact. Its tickets are child issues of the map.

The map indexes decisions. Keep the full candidate answer on its ticket and put a one-line gist and link on the map. Tickets, resolution comments and linked assets are exploration evidence. An accepted conclusion becomes a formal project rule when a task writes it back to the specification or code owner.

Before starting, read the project parameter files [`docs/agents/issue-tracker.md`](../../../docs/agents/issue-tracker.md) and [`docs/agents/git.md`](../../../docs/agents/git.md). They should provide:

- how maps, tickets, parent relations and blocking edges are represented, and the commands that read and change them;
- which close reasons satisfy a blocking edge;
- the frontier query, and the account a session claims a ticket with;
- how a resolution is recorded and the ticket closed;
- research-branch naming, integration and cleanup rules.

Missing items use the defaults in this skill.

### The map body

The whole map at low resolution, loaded once per session. Open tickets are **not** listed — they are open child issues, found by query.

```markdown
## Destination

<what reaching the end of this map looks like — the spec, decision, or change this effort is finding its way to. One or two lines; every session orients to it before choosing a ticket.>

## Notes

<domain; skills every session should consult; standing preferences for this effort>

## Decisions so far

<!-- One line per settled decision. Link supporting research from the decision ticket. -->

- [<decision ticket title>](link) — <one-line gist of the decision>

## Not yet specified

<!-- see "Fog of war": in-scope fog you can't ticket yet; graduates as the frontier advances -->

## Out of scope

<!-- see "Out of scope": work ruled beyond the destination; closed, never graduates -->
```

### Tickets

Each ticket is a **child issue** of the map; the tracker's issue id is its identity. Its body is the question, sized to one 100K token agent session:

```markdown
## Question

<the decision or investigation this ticket resolves>
```

Each ticket carries a `wayfinder:<type>` label — one of `research`, `prototype`, `grilling`, `task` (see [Ticket Types](#ticket-types)). By default `wayfinder:` labels are the only labels a map and its tickets carry, never a triage or state label such as `ready-for-agent`: they are decisions, not implementation work. Where the tracker configuration also requires a state label, follow it; the `wayfinder:` label still marks a ticket as a decision.

Before starting work, **claim** the ticket by assigning it to the developer driving the map. Concurrent sessions can then skip it. An open ticket with no assignee is unclaimed.

Blocking uses the tracker's **native** dependency relation where it has one, so the human sees what's takeable in the tracker's own UI; only a tracker without native blocking falls back to a body convention. A ticket is **unblocked** only when every blocking edge is satisfied: by the close-reason contract in the tracker configuration, or, without one, by the blocker being closed. The **frontier** is the open, unblocked, unclaimed children that carry a `wayfinder:<type>` label; a map can also hold ordinary child issues, and those are never on its frontier. The tracker configuration may narrow it further.

The answer isn't part of the body — it's recorded on resolution (see [Work through the map](#work-through-the-map)). Assets created while resolving a ticket are linked from the issue, not pasted in.

## Ticket Types

An **AFK** ticket can be resolved by the agent alone. A **HITL** ticket requires a live exchange with the human. In particular, a grilling agent must wait for the human’s answers.

- **Research** (AFK): Reading documentation, third-party APIs, or local resources like knowledge bases to surface a fact a decision waits on. Resolved by a **subagent** with a fresh context window that calls the Skill tool: `research`. Each research ticket blocks a `wayfinder:grilling` ticket where the user considers the findings and decides what to adopt. Closing the research ticket establishes the evidence only.
- **Prototype** (HITL): Call the Skill tool: `prototype` when the question is how something should look or behave. Link the prototype as an asset.
- **Grilling** (HITL): Conversation. The default case. Always call the Skill tool twice, for `grilling` and `domain-modeling`.
- **Task** (HITL or AFK): Use this for work required to unblock a decision, such as provisioning access to evaluate an API. The agent does it when possible. If a human must act, provide a precise checklist. Record what was done and the facts later tickets need, such as credentials location, URLs or row counts.

## Fog of war

Keep an in-scope uncertainty in **Not yet specified** while an open decision prevents you from stating the next question precisely. Write enough for a collaborator to recognize what to revisit.

The test is whether you can **state** the question now. If you can, create a ticket, even when it is blocked or the answer is unknown. If you cannot, leave the area unsliced. A later decision may turn it into several tickets or make it disappear. Remove an entry once it has a ticket or decision of its own.

## Out of scope

Record work outside the named destination in **Out of scope**. Even a precisely stated question belongs here if this effort does not need its answer. Revisit it only as a fresh effort with a changed destination.

If a live ticket proves to be outside scope, close it and link it from **Out of scope** with one line explaining why. Keep **Decisions so far** for questions actually resolved toward the destination.

## Invocation

Run every Wayfinder effort from a dedicated branch in its own worktree. By default, name every research branch `research/<research-issue-number>-<topic>`; the git parameters may override the naming and the cleanup authority.

Two modes. Either way, **never resolve more than one ticket per session** — with the exception of research tickets.

### Chart the map

User invokes with a loose idea.

1. **Name the destination.** Call the Skill tool twice, for `grilling` and `domain-modeling`, to pin down what this map is finding its way to — the spec, decision, or change. The destination fixes the scope, so it's settled first.
2. **Map the frontier.** Grill breadth-first across the effort to identify open decisions and which can be taken now. If the route is clear and fits one session, stop and ask the user how they want to proceed.
3. **Create the map** (label `wayfinder:map`): Destination and Notes filled in, Decisions-so-far empty, the fog sketched into **Not yet specified**.
4. **Create the questions you can specify** as child issues. Wire blockers and cross-references in a second pass using real issue IDs. An invented `#<n>` can link to an unrelated issue. For each research ticket, create or reuse the dependent grilling ticket and verify the blocking relation.
5. **Fire the research subagents.** For each `research` ticket you just created, spin up a subagent with a fresh context window that calls the Skill tool: `research`, to resolve it in parallel, capturing its findings on an independent child branch created from the parent Wayfinder branch in its own worktree.
6. **Integrate before closing.** Merge each subagent's committed findings into the parent Wayfinder branch before closing its ticket, then point the ticket's context pointer at the exact integrated commit.
7. **Clean the child.** After the resolution comment and ticket closure, verify the child worktree is clean and its commit is reachable from the parent, then remove the Research child worktree and its dedicated local or remote branch. Ask the user before removing them unless the git parameters exempt this cleanup from confirmation. Never remove the parent Wayfinder worktree or branch here.
8. Stop — charting is one session's work; it hand-resolves nothing.

### Work through the map

The user supplies a map URL or number and may name a ticket.

1. Load the **map** — the low-res view, not every ticket body.
2. If the user named a ticket, check its claim and blockers before proceeding. Otherwise take the first frontier ticket in order. **Claim it** before work. If the frontier is empty, check for blocked or claimed work and inspect **Not yet specified**. Ask the user how to turn remaining uncertainties into tickets before declaring the map complete.
3. Use the `wayfinder:<type>` label to select the method (see [Ticket Types](#ticket-types)). Read related or closed tickets as needed and call the skills named in `## Notes`. If in doubt, call the Skill tool twice, for `grilling` and `domain-modeling`.
4. Post the answer as a **resolution comment** and **close** the issue. Keep research findings and the integrated commit on the research ticket. When a decision is settled, put its linked title and gist under the map's `## Decisions so far` heading. Link the supporting research from the decision ticket.
5. Add newly-surfaced tickets (create-then-wire); graduate any fog the answer has made specifiable, clearing each graduated patch from **Not yet specified** so it lives only as its new ticket. If the answer reveals a ticket — this one or another — sits beyond the destination, **rule it out of scope** rather than resolving it on the route. If the decision invalidates other parts of the map, update or delete those tickets.

The user may run unblocked tickets in parallel, so expect other sessions to be editing the tracker concurrently.
