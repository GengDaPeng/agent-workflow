---
name: improve-codebase-architecture
description: Find deepening opportunities, compare them in an HTML report and explore a selected refactor.
disable-model-invocation: true
---

# Improve Codebase Architecture

1. Call the Skill tool: `codebase-design`. Use its exact architecture vocabulary, deletion test and seam discipline. Read glossary and decisions from [domain parameters](../../../docs/agents/domain.md) (defaults: root CONTEXT.md and `docs/adr/`).
2. Start with the user's named area. Otherwise inspect `git log --oneline` for recurring change hotspots, widening only if history is scattered. Dispatch a fresh-context subagent to trace concepts across modules. Look for leaks, shallow pass-throughs, tests that miss caller interactions, and behavior hard to exercise through its interface. Apply the deletion test to each candidate.
3. Render candidates using [HTML-REPORT.md](HTML-REPORT.md). A conflict with an existing decision merits inclusion only when concrete friction justifies reopening it. Name the decision and conflict. Reserve interface proposals for the selected candidate.
4. Save `<tmpdir>/architecture-review-<timestamp>.html` under `$TMPDIR`, fallback `/tmp` (`%TEMP%` on Windows). Open via `xdg-open <path>`, `open <path>` or `start <path>` as appropriate. Give the absolute path and ask “Which of these would you like to explore?”
5. After selection call the Skill tool: `grilling`. Work through constraints, dependencies, the deepened module, what it hides and which tests survive. Call `domain-modeling` via the Skill tool as terms settle. Add or sharpen glossary entries inline, creating the glossary lazily. Offer a decision record for a durable, non-obvious rejection. For alternative interfaces call the Skill tool: `codebase-design` and use design-it-twice.
