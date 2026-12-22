---
name: prototype
description: Build a disposable experiment to resolve a design question about component integration, state transitions, interaction or UI alternatives.
---

# Prototype

A prototype earns its cost when an observation can change a decision. Name the question, the competing expectations and what would settle them. Choose the smallest experiment that preserves the condition in doubt. Stop once the evidence is sufficient or a missing condition prevents a meaningful conclusion.

## Match the experiment to the uncertainty

- **Can the installed component do this?** Exercise its actual version and configuration at the relevant integration point. A small executable example often suffices. A mock of the disputed capability can only show how the surrounding code would react.
- **Can this flow represent a difficult case?** Use the [logic and state guide](LOGIC.md) to make actions, decisions and resulting state observable.
- **Can someone complete the task in this interface?** Use the [UI guide](UI.md) for real interactions and comparisons under matching conditions.

Honour a requested format, number of alternatives or review checkpoint. Ask when different interpretations would lead to materially different experiments and the original assignment cannot resolve them. Otherwise state the working assumption and proceed within scope.

## Keep it safe to try and easy to judge

Isolate the experiment from production paths, real mutations and unrelated work. Mark temporary artifacts clearly. Prefer synthetic data and resettable in-memory state. When persistence matters, use an authorised disposable store. Check restrictions on custom code, dependencies, external calls and cost before starting. A temporary branch cannot supply missing permission.

Keep setup proportional to the decision. Give a runnable entry point and make relevant inputs, actions and outcomes visible. Use focused checks where they can catch a misleading result. A working demo with the difficult transition stubbed out leaves the original question open.

## Capture the answer

Run the relevant case where possible. Report the observed result, conditions, limits and how to reproduce it. Separate a prediction from a run, a technical result from user preference and a recommendation from an approved decision. If the user needs to try the artifact, leave it accessible through that handoff. Record unresolved choices explicitly.

Retain evidence in the authorised task record or handoff. Preserve prototype code only when requested or required, isolated from production. A branch, commit or issue update needs its own applicable authority. Remove only your disposable changes once they are no longer needed. Adoption follows the original decision and implementation rules, including the agreed design, tests and review. A successful experiment alone authorises none of those changes.
