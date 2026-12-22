---
name: grilling
description: Grill the user relentlessly about a plan, decision, or idea. Use when the user wants to stress-test their thinking, or uses any 'grill' trigger phrases.
---

Interview the user relentlessly until you reach a shared understanding. Map this as a **design tree**: every decision branches into the decisions that hang off it.

Work the tree in **rounds**. The **frontier** is every decision whose prerequisites are already settled — the questions you can ask *now* without guessing at answers you haven't heard yet. Ask the whole frontier in one round: number each question and give your recommended answer. Then wait for the user's answers before the next round.

Each question should be formatted like so:

```
❓ **Q1** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>
```

For a yes/no question, word it so “yes” accepts your recommendation.

Each round the user answers reshapes the tree — settled decisions push the frontier outward and unblock questions that depended on them. Recompute the frontier and ask the next round. A question whose answer depends on another question still open in this round belongs to a *later* round, not this one.

Finding *facts* is your job, never the user's. When a question needs a fact from the environment, dispatch a sub-agent with a fresh context to find it. If delegation is unavailable, check it directly. Settle the facts that could change a round's questions before asking them. The *decisions* are the user's — put each to them and wait.

Finish when every branch of the design tree has been visited and every fact the decisions depend on has been checked. Listing a fact as “unverified” leaves the lookup open. If evidence is inaccessible, explain what is missing and which decision remains open. Do not act on the plan until the user confirms a shared understanding and authorises the next step.
