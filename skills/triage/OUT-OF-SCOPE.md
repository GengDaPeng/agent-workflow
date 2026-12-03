# Out-of-Scope Knowledge Base

Keep the reason for a rejected feature in `.out-of-scope/` so a later reporter can find the decision after the issue closes. Grouping requests by concept also lets triage recognize the same proposal under a different name.

The tracker configuration defines the authorization, deferral and close semantics around these records.

## Directory structure

```
.out-of-scope/
├── dark-mode [Markdown]
├── plugin-system [Markdown]
└── graphql-api [Markdown]
```

One file per **concept**, not per issue. Multiple issues requesting the same thing are grouped under one file.

## File format

Write for someone encountering the decision for the first time. Include a short example or code excerpt when it explains a constraint.

```markdown
# <Concept name>

<The decision and the work it covers.>

## Why this is out of scope

<The lasting scope, technical constraint or trade-off that led to the decision.>

## Prior requests

- #<issue number> — <request title>
```

### Naming the file

Use a recognizable kebab-case concept name and the Markdown extension, for example `dark-mode.md`.

### Writing the reason

Give a lasting reason grounded in project scope, a technical constraint or a strategic choice. “Embedding applications own the theme” explains who should act on a request for dark mode. “We don’t want it” gives a future reader nothing to apply, and “we’re busy this month” is a deferral.

## When to check `.out-of-scope/`

During initial triage, read all `.out-of-scope/` entries and match by concept. A request for a “night theme” may match **dark-mode**. Show the earlier reason and ask whether it still applies. The user may:

- **Confirm** — the new issue gets added to the existing file's "Prior requests" list, then closed
- **Reconsider** — the out-of-scope file gets deleted or updated, and the issue proceeds through normal triage
- **Disagree** — the issues are related but distinct, proceed with normal triage

## When to write to `.out-of-scope/`

Write a record after the user explicitly confirms rejection of an **enhancement** and its close action. Rejected enhancement PRs use the same record, so the same request doesn't return as fresh code.

If the feature already exists, point to its implementation in the closing comment. Calling it a rejection would mislead future triage.

Find the matching concept record and append the request, or create a record with the decision, reason and first request. Explain the decision in the issue comment, point to the record, then close under the configured rejection semantics.

## Updating or removing out-of-scope files

After explicit confirmation, update or remove a reconsidered record and take the new issue through normal triage. Old issues can stay closed as historical records.
