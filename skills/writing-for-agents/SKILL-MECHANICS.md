# Skill mechanics

Use the pointer rules in [writing-for-agents](SKILL.md).

## Invocation

For agent discovery or a call from another skill, omit `disable-model-invocation`. Write a model-facing `description` with the distinct triggers. The user can still invoke it directly.

For manual entry only, set `disable-model-invocation: true`. Give the human a one-line description. Only the user can start it. If another workflow needs it, tell the user to run it.

Call a model-invoked skill through the Skill tool by stable name. For a resource, name the owning skill and logical reference without an extension. For example, call the Skill tool: `tdd`, then read its `verification-stop` reference. Its entrypoint must map that name to a relative Markdown link. Use local links within a skill and `<skill-dir>/scripts/...` in runnable examples. Shared material needed by multiple manual-only skills can live in one external reference.

## Splitting by invocation

Split when a distinct term in actual prompts must trigger independent work or another skill needs direct access. Each model-facing description spends context on every turn.

## Router skills

When users must remember too many manual entrypoints, one manual router can name each skill and its trigger. The human invokes the selected skill.
