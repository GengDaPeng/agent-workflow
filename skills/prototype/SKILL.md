---
name: prototype
description: Build a throwaway logic demo or switchable UI variants to settle a design question.
---

# Prototype

Identify the question before building. For behavior, transitions or data shape, use the [logic demo](LOGIC.md). For appearance, layout or interaction alternatives, use [UI variants](UI.md). Ask if ambiguous. If the user is unavailable, choose from nearby code and state the assumption at the top of the prototype.

Place clearly named throwaway code near its module or page. Use the project's routing convention. Open a logic demo directly or start a UI prototype with one task-runner command. Keep state in memory unless persistence itself is under study, then use a scratch DB or file marked “PROTOTYPE — wipe me”. Add only what the question needs to run, skip tests and speculative abstractions. Show relevant state after each action or variant switch.

Record the question and verdict in the issue or a commit. Fold the validated decision into production code. If the user wants the artifact retained and authorizes a Git write, commit it to a throwaway branch and link the branch from the implementation issue.
