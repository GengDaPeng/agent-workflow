# Writing Agent Briefs

Use a durable brief to hand off a `ready-for-agent` issue or PR. Reuse the accepted item or its attached brief when it already conveys the work. The tracker configuration names the execution contract. If a separate contract exists, the brief supplies only the missing intake context.

For an issue, describe the change to build. For a PR, start with what the diff already does and describe the work still needed.

## Principles

### Durability over precision

The code may change before someone picks up the issue. Name the relevant interface, type, function signature or config shape and the behavior it must support. Paths, line numbers and assumptions about the current implementation can go stale.

### Behavioral, not procedural

Describe the outcome so the next agent can choose an implementation after reading the current code.

- **Good:** "The `SkillConfig` type should accept an optional `schedule` field of type `CronExpression`"
- **Bad:** "Open src/types/skill.ts and add a schedule field on line 42"

### Complete acceptance criteria

Give each acceptance criterion an observable result that the next agent can verify independently.

- **Good:** "Running `gh issue list --label needs-triage` returns issues that have been through initial classification"
- **Bad:** "Triage should work correctly"

### Explicit scope boundaries

State what is out of scope. This prevents the agent from gold-plating or making assumptions about adjacent features.

## Template

```markdown
## Agent Brief

**Category:** bug / enhancement
**Summary:** one-line description of what needs to happen

**Current behavior:**
Describe what happens now. For bugs, this is the broken behavior.
For enhancements, this is the status quo the feature builds on.

**Desired behavior:**
Describe what should happen after the agent's work is complete.
Be specific about edge cases and error conditions.

**Key interfaces:**
- `TypeName` — what needs to change and why
- `functionName()` return type — what it currently returns vs what it should return
- Config shape — any new configuration options needed

**Acceptance criteria:**
- [ ] Specific, testable criterion 1
- [ ] Specific, testable criterion 2
- [ ] Specific, testable criterion 3

**Out of scope:**
- Thing that should NOT be changed or addressed in this issue
- Adjacent feature that might seem related but is separate
```

## Examples

### Good agent brief (bug)

“Descriptions currently break mid-word. At the existing limit, end on the last whole word and fit the ellipsis inside the limit. Short descriptions stay unchanged.” The brief gives both the failing case and the behavior to preserve.

### Good agent brief (enhancement)

“After an explicitly confirmed rejection, append the issue to the matching concept’s prior requests, or create the concept record if none exists.” A repeated request tests deduplication. Bug reports are outside this feature’s scope.

### Good agent brief (PR)

“The PR already emits JSON on success. Finish the error path using the existing serializer, preserve exit codes, and verify that output without `--json` stays byte-for-byte unchanged.” The next owner can pick up the diff without rebuilding its working path.

### Bad agent brief

“Fix the triage thing around line 150” gives a location that may move. It omits the category, current and desired behavior, a verifiable result, and the boundary of the change.
