---
name: writing-for-agents
description: Create, edit, or review skills, AGENTS.md, CLAUDE.md, agent-facing pointers or references, or choose a shared contract, script, hook, checker, or gate for a harness rule.
---

# Writing for agents

Skills, `AGENTS.md`, `CLAUDE.md`, and the documents they point to guide the same agent. Write them so the agent follows the intended process across runs, even when the answer differs.

When the document you're writing is a skill, read [`SKILL-MECHANICS.md`](SKILL-MECHANICS.md) for frontmatter, invocation choice, and router skills.

When reviewing a skill, `AGENTS.md` / `CLAUDE.md`, or another agent-facing instruction path, read [`references/agent-instruction-review.md`](references/agent-instruction-review.md). The review can target files, a working-tree diff, or a fixed commit range; it does not require a PR.

When adding, moving, or promoting an agent-harness rule, read [`references/harness-placement.md`](references/harness-placement.md) before choosing its owner and form.

## Authority survives a change of method

Project instructions give shared priorities and point to the rules that grant authority. The active assignment establishes scope. In projects using `project-role`, only that skill defines the controller and task owner identities. An action skill describes the work and its restrictions without assigning a new session identity. A task owner checking a PR still owns the task. That check cannot count as an independent review.

At a consequential decision after handoff or compaction, point to the original delegation, effective decision, current version and relevant evidence. Recover what the decision depends on. A summary may locate an approval to experiment. Check whether it also permits adoption. When an external write loses its receipt, check the destination before retrying.

## Context pointers

A **context pointer** names material outside the agent’s current context and tells it when to read that material. A skill description and an `AGENTS.md` line pointing to a guide both serve this purpose. If the agent keeps missing an essential guide, sharpen the trigger first. Inline the material only if a clearer pointer still fails.

Name the material and the **branches** it handles. Each branch is a distinct situation that should lead the agent to the document. An always-loaded pointer costs attention on every turn:

- **Front-load the leading word** — the pointer is where it does its triggering work.
- **One trigger per branch.** Collapse synonyms for the same case and keep triggers for genuinely different cases.
- **Cut identity the body already carries.**

## The two loads

Where you place guidance determines who has to remember it.

- **Context load** is the cost to the agent. An `AGENTS.md` line or skill description occupies tokens and attention on every turn, even when it never triggers.
- **Cognitive load** is the cost to the human of remembering which document to invoke and when. That cost buys human control. Spend it where the choice needs human judgment.

A document behind a pointer costs only the pointer’s line until it is needed. With no pointer, discovery depends entirely on the human.

## Information hierarchy

A document can consist of **steps** (ordered actions), **reference** (definitions, rules and facts), or both. Place each piece according to when the agent needs it:

1. **In-file step** — the primary tier: what the agent does, in order.
2. **In-file reference** — material consulted as needed. Rules that apply equally to a review can sit together as peers.
3. **Disclosed reference** — material in a separate file, loaded when its context pointer fires. The target can be a sibling file or an external reference shared across documents.

Use **progressive disclosure** where paths branch. Keep what every branch needs inline and put branch-specific detail behind a pointer at the decision that needs it. Inline too much and the next step gets buried. Disclose a fact needed on every path and runs can miss it.

Use **co-location** within a file. Keep a concept’s definition, rules and caveats under one heading so the agent encounters them together. Scattering splits one meaning across several places. Duplication repeats the same meaning in each.

Even a document with no stale or duplicated lines can suffer from **sprawl**. If the steps become hard to follow, disclose reference or split by branch or sequence so each path carries what it needs.

## Steps and completion criteria

Describe the user outcome, why it matters and what would disprove it. Make the cost of a wrong judgment clear in a concrete case. Let the agent choose methods where results are observable. Preserve order where it protects correctness or independence, such as deriving expected behavior before reading an author's answer. Leave stretch targets to the particular assignment.

Give each step a **completion criterion** that tells the agent when it is done. Its wording affects both when the agent stops and how far it investigates.

- **Clarity** prevents premature completion. “Understanding reached” is easy to claim when the next steps are already visible. First sharpen the bound so the agent can distinguish done from unfinished. If the bound remains inherently fuzzy *and you observe rushing*, hide the **post-completion steps** behind a real context boundary, such as a handoff or fresh subagent. An inline call leaves the later steps visible.
- **Demand** sets the depth of the investigation. “Produce a change list” can be satisfied with the first few results. “Account for every modified model” makes the agent look for omissions without prescribing each lookup. Coverage requirements can stand on their own without a fixed search order.

Give the agent access to feedback that could expose a wrong result. Prefer speed only among equally trustworthy, sufficient checks. State when evidence stops being valid and when further work adds no protection.

When relaxing an instruction, identify the failure it prevented. Keep the necessary check near the action where it might be lost. For example, reviewers may combine routine nodes in a short report while still tracing every affected consumer. Use a real counterexample to see whether the check survives. Avoid adding generic reminders to unrelated branches.

## When to split

Splitting one document into two spends one of the two loads, so split only when the cut earns it:

- **By sequence** — separate later steps when seeing them causes the agent to rush the current one. Merging sequences can reintroduce that pressure.
- **By invocation** — skill-specific: see [`SKILL-MECHANICS.md`](SKILL-MECHANICS.md).

## Leading words

A **leading word** names a concept the model already knows, such as *tracer bullets*. Repeat the term consistently so each use draws on the same understanding. An invented term can work if you define it, but familiar language costs less to establish.

In the body, the word guides *execution*: it recalls a behavior or tells the agent what to look for in a set of rules. In a pointer, it guides *invocation*: a term shared by the user’s prompts, the codebase and the document helps the agent reach the right material.

Choose a word that preserves the operative distinction:

- "fast, deterministic, low-overhead" → *tight* (a *tight* loop).
- "a loop you believe in" → *red* — a fuzzy gate becomes a binary observable state (the loop goes *red* on the bug, or it doesn't).

**Negation** can make the prohibited behavior more salient simply by naming it. State the desired action directly (“write one-line comments”). Keep a prohibition when a hard guardrail cannot be expressed positively, and pair it with the action the agent should take.

## Pruning

Before adding a permanent step, identify what failed. A missing source, unusable feedback or unclear delegation calls for a different repair in each case. Preserve a small failing example and revisit the rule when the model or tools change.

- Give each meaning a **single source of truth**. Repeating a rule makes it look more important than its place in the hierarchy warrants and leaves several places to update. Keep conditions, thresholds, exceptions and machine-readable syntax exact at the owner. Elsewhere point to that rule when needed. A short reminder may explain a risk without restating part of the protocol.
- Treat the **environment** as a source. An agent can read a `package.json` script, a directory or `--help` directly. Copying that fact creates a **cache** that can go stale. Cache an expensive lookup when it earns its cost, and document the convention or rationale the lookup cannot reveal.
- Check **relevance**. Remove stale instructions and exposition that does not affect the task. If guidance is still useful but only on one branch, put it behind that branch’s pointer.
- Test a suspected **no-op** against the model’s default behavior. If people disagree, run the document and observe the difference. Delete a sentence that changes nothing. If a leading word is too weak to change the default, try a more specific or stronger one, such as *relentless* in an interview that ends too soon.
