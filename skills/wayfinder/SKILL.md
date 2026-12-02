---
name: wayfinder
description: Map multi-session decisions on the issue tracker and resolve research, prototype, grilling or task tickets.
disable-model-invocation: true
---

## The Map

Read [tracker parameters](../../../docs/agents/issue-tracker.md) for commands, relations, close reasons, frontier order and claimant. Read [git parameters](../../../docs/agents/git.md) for branch naming, integration and cleanup. Defaults follow.

Use a dedicated worktree and branch, normally `research/<research-issue-number>-<topic>`. One `wayfinder:map` issue indexes decisions. In prose, link issues by title. Keep full answers and asset links on tickets. They become project rules only when a formal task updates the authoritative spec or code.

```markdown
## Destination
<decision, spec or change that defines completion>
## Notes
<domain, skills, preferences, any explicit execution mandate>
## Decisions so far
<one linked ticket title and one-line gist per resolution>
## Not yet specified
<in-scope questions still too vague to ticket>
## Out of scope
<excluded work, reason and any closed ticket link>
```

Find open children by query. Each decision is a child issue, sized for one 100K-token session, labelled `wayfinder:<type>` ([Ticket Types](#ticket-types)). Use only `wayfinder:` labels unless a tracker state is mandatory.

```markdown
## Question
<one decision or investigation>
```

Use native blockers if supported, otherwise the tracker body convention. The frontier is open, unassigned, typed children whose blockers meet the configured close reasons (default: closed), subject to project filters. Assign the configured account (default: developer driving the map) **before work** so concurrent sessions skip the claim.

## Ticket Types

- **research** (AFK): a fact outside the working directory. Dispatch a fresh subagent to call the Skill tool: `research`.
- **prototype** (HITL): call the Skill tool: `prototype`. Make a cheap artifact, get the human's reaction, link it.
- **grilling** (default, HITL): call the Skill tool for both `grilling` and `domain-modeling`. The human answers.
- **task**: prerequisite work that unblocks a decision. Execute AFK when possible, otherwise give the human a precise checklist. Record completion and resulting facts.

## Chart the map

1. For a loose idea, call the Skill tool for `grilling` and `domain-modeling` to settle the destination. Grill breadth-first for decisions and available first steps. If the route is clear and fits one session, stop and ask how to proceed.
2. Create the map with Destination, Notes and an empty Decisions so far. Create tickets for all precise questions, even blocked ones. Leave vague in-scope questions in Not yet specified.
3. Wire blockers and cross-references in a second pass using real IDs. Dispatch research in parallel, each on its own child worktree and branch off the map branch.
4. Merge committed findings into the parent before closing each research ticket. Link the exact integrated commit from the ticket’s context pointer. After commenting and closing, verify a clean child worktree and reachability from parent. Ask before removing that worktree and its dedicated local or remote branch unless git parameters exempt cleanup. Retain the parent.
5. Stop after charting. In subsequent sessions [work through the map](#work-through-the-map).

## Work through the map

1. Load the map by URL or number. Claim the named ticket or first available frontier ticket. Resolve one per session except research. Load related tickets on demand and call the skills in Notes.
2. Follow the label ([Ticket Types](#ticket-types)). If uncertain, call `grilling` and `domain-modeling` via the Skill tool. HITL requires a live exchange.
3. Post the resolution comment, close, then append the linked title and gist to Decisions so far. For a mis-scoped ticket, close and index only in Out of scope with its reason. Revisiting it needs a new effort.
4. Create then wire newly precise tickets, clear their entries from Not yet specified and update or drop invalidated tickets. Finish when the route is clear and no decisions remain. Hand off execution unless Notes explicitly includes it.
