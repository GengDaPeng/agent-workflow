---
name: writing-for-agents
description: Write or review skills, AGENTS.md, CLAUDE.md and context pointers. Choose owners for harness rules and gates.
---

# Writing for agents

For invocation and routing, read [SKILL-MECHANICS.md](SKILL-MECHANICS.md). To review an instruction path, use [agent-instruction-review.md](references/agent-instruction-review.md). Before adding, moving or promoting a harness rule, use [harness-placement.md](references/harness-placement.md).

## Context pointers

Name the target and front-load the word that triggers it. Include each distinct branch once. Use terms found in real requests, code or the glossary. When agents miss a required reference, sharpen its pointer first. Inline it if the pointer still fails.

## Information hierarchy

Put ordered steps and decisions every run needs in the entrypoint. Group definitions, rules and caveats for one concept together. Link branch-specific reference at the step that uses it. A pointer costs context on every load. A manual entry costs the human the effort of remembering it. Spend each where the agent or human actually makes the choice.

## Steps and completion criteria

End each step with a checkable result covering the whole claim. Name what must be accounted for and what evidence closes it. If agents rush a step, sharpen its criterion first. Split by sequence only for an observed rush past an irreducibly fuzzy criterion. Hiding later steps requires a real context boundary such as a fresh handoff. For an independent invocation, see [SKILL-MECHANICS.md](SKILL-MECHANICS.md).

## Pruning

- Give each meaning one owner. Let scripts, configuration and `--help` answer cheap lookups. Keep the reason, convention or gotcha that inspection would miss.
- Use an established term for a repeated concept. State the action in positive terms. Pair indispensable prohibitions with the action to take.
- Remove repeated meanings, irrelevant branches, stale caches and sentences that leave default behavior unchanged. If a default is disputed, try the instruction on a real request. Keep the shorter version only if the intended process still runs.
