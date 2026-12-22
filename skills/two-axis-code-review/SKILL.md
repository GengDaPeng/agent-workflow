---
name: two-axis-code-review
description: "Review a local candidate or fixed change range against repository standards and the originating spec. Run Standards and Spec in fresh parallel sub-agents. Use for full two-axis self-review or when explicitly requested. Follow project review routing for a PR."
---

# Two-Axis Code Review

Review the same candidate along two axes:

- **Standards**: does the code conform to this repo's documented coding standards?
- **Spec**: does the code faithfully implement the originating issue / spec?

Both axes run as **parallel sub-agents** so they don't pollute each other's context, then this skill aggregates their findings. Start every sub-agent with a fresh context window.

Read the project’s [task sources](../../../docs/agents/issue-tracker.md) and [review parameters](../../../docs/agents/review.md). Keep the caller’s role, scope and stop point. Both agents work read-only. A developer’s self-review, even when the task owner dispatches the agents, cannot count as independent A/S review or L3 groups.

## Process

### 1. Pin the fixed point

Respect an explicit commit, branch, tag, range or patch. In an active implementation session recover the task baseline from the assignment and Git history. Ask if the boundary is still unclear.

- **Local candidate, even with a named branch base.** The diff is `git diff --merge-base <fixed-point>` plus the untracked files (`git ls-files --others --exclude-standard`). List the commits with `git log <fixed-point>..HEAD --oneline`. For an exact starting commit use `git diff <commit>`. Check `git status --short --untracked-files=all`, `git diff --cached` and `git diff` for attribution. Read every in-scope untracked file. Exclude pre-existing work.
- **Fixed range or PR.** Resolve both ends of a branch comparison and use `git diff <base>...<head>` and `git log <base>..<head> --oneline`. Honour a narrower supplied target. Reuse the PR reviewer’s fixed head, range and evidence. For a direct PR request, follow the project’s PR intake first. Keep local edits out of that snapshot. A delegated check never restarts PR intake.

Resolve each supplied Git endpoint to a commit (`git rev-parse --verify '<ref>^{commit}'`). Stop before dispatch on a bad ref or genuinely empty scope. A local candidate counts if it has a tracked change **or** an in-scope untracked file, even when `git diff` is empty. For a fixed range, PR or patch, only its own contents count.

### 2. Identify the spec source

Look for the originating spec, in this order:

1. The user’s explicit spec or acceptance criteria and the current task contract. Follow the project’s source order and effective decisions.
2. Issue references in the commit messages (`#123`, `Closes #45`, GitLab `!67`, etc.), fetched via the workflow in the tracker doc. Follow intake issues to their current contract.
3. A spec file under `docs/`, `specs/`, or `.scratch/` matching the branch name or feature.
4. If nothing is found, ask the user where the spec is. The patch itself cannot supply a missing requirement.

### 3. Identify the standards sources

Start with the named project and path-specific rules. Search the repo for every file that documents how code should be written. When `CODING_STANDARDS.md` or `CONTRIBUTING.md` exists, it must be on the list.

For code, verify uncertain framework behaviour against the installed version or official source. Include the [project code-quality checks](references/code-quality.md) and require a reachable consequence for each judgement call.

The Standards axis for code also carries the **smell baseline** below: a fixed set of Fowler code smells (_Refactoring_, ch.3) that applies even when a repo documents nothing. Two rules bind it:

- **The repo overrides.** A documented repo standard always wins; where it endorses something the baseline would flag, suppress the smell.
- **Always a judgement call.** Each smell is a labelled heuristic ("possible Feature Envy"), never a hard violation. Like any standard here, skip anything tooling already enforces.

Each smell reads _what it is_ → _how to fix_; match it against the diff:

- **Mysterious Name**: a function, variable, or type whose name doesn't reveal what it does or holds. → rename it; if no honest name comes, the design's murky.
- **Duplicated Code**: the same logic shape appears in more than one hunk or file in the change. → extract the shared shape, call it from both.
- **Feature Envy**: a method that reaches into another object's data more than its own. → move the method onto the data it envies.
- **Data Clumps**: the same few fields or params keep travelling together (a type wanting to be born). → bundle them into one type, pass that.
- **Primitive Obsession**: a primitive or string standing in for a domain concept that deserves its own type. → give the concept its own small type.
- **Repeated Switches**: the same `switch`/`if`-cascade on the same type recurs across the change. → replace with polymorphism, or one map both sites share.
- **Shotgun Surgery**: one logical change forces scattered edits across many files in the diff. → gather what changes together into one module.
- **Divergent Change**: one file or module is edited for several unrelated reasons. → split so each module changes for one reason.
- **Speculative Generality**: abstraction, parameters, or hooks added for needs the spec doesn't have. → delete it; inline back until a real need shows.
- **Message Chains**: long `a.b().c().d()` navigation the caller shouldn't depend on. → hide the walk behind one method on the first object.
- **Middle Man**: a class or function that mostly just delegates onward. → cut it, call the real target direct.
- **Refused Bequest**: a subclass or implementer that ignores or overrides most of what it inherits. → drop the inheritance, use composition.

### 4. Spawn both sub-agents in parallel

Freeze the candidate, including uncommitted contents, before dispatch. Give each agent the same snapshot, original task, effective decisions and source pointers. Follow project model routing. Keep conversation history, author explanations, prior judgements and the other axis’s findings out of both briefs.

Issue both sub-agent calls together, in the foreground, and aggregate the reports they return. Use two distinct fresh contexts even for self-review (on Codex, `fork_turns="none"`). With one slot, run them in succession. Each agent investigates just its own axis and reports only to the caller. Neither may restart this skill or PR intake, publish, change state or assign formal IDs.

If dispatch is unavailable or one agent fails, return the pinned evidence, results so far and the missing work. For self-review the task owner can dispatch the missing axis or both on the same snapshot and relay findings to the implementer. Until both report, label the review incomplete. The caller cannot stand in for a missing agent.

**Standards sub-agent prompt** should include:

- The applicable diff commands and commit list, or the fixed evidence package and project citation rules.
- The list of standards-source files you found in step 3, **plus the smell baseline from step 3** and applicable project checks. Provide the actual text if the agent cannot read the sources.
- The brief: "Report, per file/hunk where relevant, (a) every place the diff violates a documented standard: cite the standard (file + the rule); and (b) any baseline smell you spot: name it and quote the hunk. Distinguish hard violations from judgement calls: documented-standard breaches can be hard, but baseline smells are always judgement calls, and a documented repo standard overrides the baseline. Skip anything tooling enforces."

**Spec sub-agent prompt** should include:

- The applicable diff commands and commit list, or the fixed evidence package.
- The path or fetched contents of the spec and affected consumers to check, including those outside the diff.
- The brief: "Report: (a) requirements the spec asked for that are missing or partial; (b) behaviour in the diff that wasn't asked for (scope creep); (c) requirements that look implemented but where the implementation looks wrong. Quote the spec line for each finding."

If the user confirms there is no spec, have the Spec agent record `no spec available` and state what cannot be judged. Standards cannot fill that gap.

### 5. Aggregate

Check that both reports cover the same candidate and that the snapshot still holds. Recheck any claims affected by a change before using them on a newer version. Follow up on gaps and verify evidence before claiming coverage. A targeted repair check may reuse its own agent. A new full review requires two new contexts.

When embedded, return both judgements in the caller’s format and leave formal findings and publication to the authorised lead. For a standalone review, present the two reports under `## Standards` and `## Spec` headings, verbatim or lightly cleaned. Do **not** merge or rerank findings, because the two axes are deliberately separate (see _Why two axes_).

End with a one-line summary: total findings per axis, and the worst issue _within each axis_ (if any). Don't pick a single winner across axes: that's the reranking the separation exists to prevent.

## Why two axes

A change can pass one axis and fail the other:

- Code that follows every standard but implements the wrong thing → **Standards pass, Spec fail.**
- Code that does exactly what the issue asked but breaks the project's conventions → **Spec pass, Standards fail.**

Reporting them separately stops one axis from masking the other.
