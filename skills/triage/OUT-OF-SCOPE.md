# Out-of-Scope Knowledge Base

Keep one `.out-of-scope/<kebab-case-concept>.md` per rejected enhancement, including enhancement PRs. During intake, read all records and match by concept. Surface the reason and linked requests to the user.

```markdown
# <Concept>
**Decision:** <excluded behavior>
## Why this is out of scope
**Reason:** <durable scope, technical or strategic constraint>
## Prior requests
- <issue or PR link and title>
```

If the user confirms the match and exact writes, append the new request. For a new rejection, create the concept record. Comment with its link, then close using configured semantics. Already-implemented features get a link to the implementation. Bugs and temporary deferrals do not create rejection records.

If the user reconsiders, confirm edits or removal of the old record, then triage the new request normally. Leave historical issues closed. If the concepts differ, keep the record and triage the new item independently.
