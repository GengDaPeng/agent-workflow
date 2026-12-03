# Skill mechanics

Use this branch of [`writing-for-agents`](SKILL.md) to choose how a skill is invoked and how other skills reach it.

## Invocation

Choose who needs to discover the skill:

- A **model-invoked** skill has an always-loaded description. Omit `disable-model-invocation` and write a model-facing trigger for each real branch. The user can still invoke it by name. This form also lets other skills call a shared reference without copying it.
- A **user-invoked** skill sets `disable-model-invocation: true`. Give it a one-line human-facing description. The user must remember when to invoke it, but its pointer takes no space in the model’s context. Choose this form when invocation is always a human decision.

Route from one skill to another through the Skill tool by stable skill name: "Call the Skill tool: `domain-modeling`." Do not link to another skill's filesystem path or use a client command prefix such as `/domain-modeling`. When the caller needs a specific resource, name both logical owners without a file extension: "Call the Skill tool: `tdd`, then read its `verification-stop` reference." The owning skill must map that logical reference to a relative Markdown link from its own entrypoint. A user-invoked skill cannot be called by another skill; when one is needed, tell the user to run it. Use relative links only inside the owning skill. In runnable examples, refer to the current package as `<skill-dir>/scripts/...` rather than assuming an installation root.

When two user-invoked skills need the same guidance, put it in a shared external reference both can point to.

## Splitting by invocation

Split out a model-invoked skill when a distinct leading word actually used in prompts should trigger it independently, or another skill needs to call it. That independent use must justify another always-loaded description.

## Router skills

If the user has too many manual skills to remember, a user-invoked **router skill** can name them and explain when each applies. The router recommends a skill and the user invokes it.
