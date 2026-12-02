---
name: grilling
description: Stress-test a plan, decision or idea through rounds of dependent questions and recommendations.
---

Map the decisions and their dependencies. Each round ask every question whose prerequisites are settled. Number each, recommend an answer and wait for the user's choices.

```
❓ **Q1** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>
```

Delegate environmental fact-finding to a subagent. Ask independent questions while it works. After each round or returned fact, recompute which decisions are unblocked. Finish when every branch is settled without silent assumptions. Act only once the user confirms shared understanding.
