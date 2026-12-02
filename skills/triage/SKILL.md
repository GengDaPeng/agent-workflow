---
name: triage
description: Classify and verify issues or external PRs, route accepted work and supply missing handoff context.
disable-model-invocation: true
---

# Triage

Read [tracker parameters](../../../docs/agents/issue-tracker.md) and [label roles](../../../docs/agents/triage-labels.md) for commands, bare issue numbers, labels, external PR boundary, comment identity, decision forum and execution-contract owner. Defaults: role names as labels, external authors lack write access, complete accepted item or its brief is the contract, unresolved decisions return to the user. Start **every posted comment** with the configured identity (default `评论者：<模型ID>`).

## Roles

Select one category (`bug` or `enhancement`) and one state. Ask the user to resolve conflicting states. On a PR, `ready-for-agent` hands off the existing diff with a brief and `ready-for-human` means ready for human merge.

## Show what needs attention

List three buckets oldest first: unlabeled, `needs-triage`, and `needs-info` with reporter activity since the last triage notes. Show counts, one-line summaries and `[issue]`/`[PR]` tags when PRs are included. Discover only external PRs. Let the user choose. A named PR skips discovery but still follows the external-PR boundary. Return an answered `needs-info` item to `needs-triage` for evaluation.

## Triage a specific issue or PR

1. Read body, comments, prior notes, labels, author, dates and PR diff. Check glossary and decisions in [domain parameters](../../../docs/agents/domain.md). Search code by domain concept for existing behavior and report where you looked. Check all prior rejection records using [OUT-OF-SCOPE.md](OUT-OF-SCOPE.md).
2. Recommend category and state with reasons and code evidence. Wait for direction. Before grilling, reproduce a bug from reported steps or check out the PR and run relevant tests/commands. Report confirmed with code path, failed or missing details.
3. If underspecified, call the Skill tool for both `grilling` and `domain-modeling`. Update glossary and decision records as decisions land.
4. Get explicit confirmation of the exact labels, comments, closures and rejection-record writes. Apply only the selected outcome:
   - Open decision — return to user. Move to the configured forum after they select it.
   - Accepted goal with multiple execution tasks — call the Skill tool: `to-tickets`.
   - `ready-for-agent` — hand one task to the configured execution-contract owner. Use the complete accepted issue or fill missing durable context with [AGENT-BRIEF.md](AGENT-BRIEF.md).
   - `ready-for-human` — use the [brief structure](AGENT-BRIEF.md) and identify the judgment, access or manual work required.
   - `needs-info` — post the notes below. `needs-triage` — label and optionally record partial progress.
   - `wontfix` — explain and close. For existing behavior point to the implementation. For a rejected enhancement issue or PR, follow the [rejection record workflow](OUT-OF-SCOPE.md) and link the record before closing. For a rejected bug explain the decision.
   - External PR — record intake and stop at the configured boundary.

For an explicit state override, confirm the exact mutation and apply directly within project boundaries. Skip grilling. Add a brief only for missing handoff context.

## Needs-info template

```markdown
## Triage Notes

**What we've established so far:**

- point 1
- point 2

**What we still need from you (@reporter):**

- question 1
- question 2
```
