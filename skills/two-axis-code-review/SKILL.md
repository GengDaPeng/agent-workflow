---
name: two-axis-code-review
description: Review a local candidate or fixed change range against repository standards and the originating spec using two fresh subagents. Default A/S implementation self-review before first handoff.
---

# Two-Axis Code Review

Reach two separate judgements about the same candidate. **Standards** asks whether the engineering rules hold. **Spec** asks whether the change delivers the intended behaviour and stays within scope. A perfectly idiomatic withdrawal handler can still let the wrong teacher withdraw a request. A correct withdrawal can still duplicate a rule that must have a single owner.

Work read-only. Preserve the caller's role and stop point. When the implementer calls this skill, both agents contribute to self-review. Neither can serve as the independent A/S lead or count toward a required L3 group.

## Fix the scope and evidence

Read [task sources](../../../docs/agents/issue-tracker.md) and [review parameters](../../../docs/agents/review.md) for project routing, standards and citation requirements. Use the defaults below where unspecified.

- **Existing PR.** Reuse the upstream reviewer's fixed head, comparison range, task context and evidence. If the project routes PRs through a designated reviewer and this is a direct PR request, start there to fix live evidence. A recheck keeps its original findings and full repair delta. Do not restart upstream review from a delegated check.
- **Fixed comparison.** Honour an explicit range, patch or single commit. For a branch comparison resolve both ends to commits and use `git diff <base>...<head>` and `git log <base>..<head> --oneline` with those IDs. Keep unrelated worktree changes out of fixed comparisons and PRs.
- **Local candidate, even with a named base.** Inspect the whole task from its baseline through the working tree. For a branch base use `git diff --merge-base <base>`. For an exact starting commit use `git diff <commit>`. Check `git status --short --untracked-files=all`, `git diff --cached` and `git diff` to distinguish committed, staged and unstaged work. Read the contents of each in-scope file from `git ls-files --others --exclude-standard`. Separate pre-existing work.

Resolve ambiguities from the assignment and Git history before asking. An invalid reference, unknown boundary or empty scope cannot earn a pass. For uncommitted work, pause edits and pin the diff and new file contents for both agents. Recheck the snapshot when they return. If the candidate moves, identify the affected evidence and refresh it before claiming coverage of the new version.

## Give each axis a fresh context

For every full review, launch **two distinct read-only subagents**, one for **Standards** and one for **Spec**. Start both with empty conversation history, including during self-review (on Codex use `fork_turns="none"`). Run in parallel when possible. With one slot, use two successive fresh agents. The caller cannot fill in for either axis.

Give both agents the same fixed candidate, original task, applicable decisions and source locations, plus their assigned question. Use project model routing where configured. Share raw evidence, never the developer's or lead's conversation, rationale for the patch, expected verdict, previous judgements or the other agent's findings. Each agent investigates only its own axis and returns evidence and gaps to the caller. Axis agents must not recursively launch this skill, restart PR intake, publish or assign formal IDs.

If either agent cannot run or lacks the snapshot, obtain a fresh replacement or report the incomplete review. A targeted follow-up on a finding can go back to its original agent. A new full review always starts with two fresh contexts.

## Judge both axes

**Standards.** Start with named rules and configured entry points. Find applicable repository and path-specific instructions, including `CODING_STANDARDS.md` and `CONTRIBUTING.md` where present. For code, apply the [code-quality baseline](references/code-quality.md) with repository rules taking precedence. Resolve uncertain framework behaviour against the installed version or applicable official source. Cite the rule and changed location to the project's evidence standard. Distinguish a binding violation from a judgement call. For the latter, show who can encounter the problem and how. Avoid duplicating a finding already enforced by tooling.

**Spec.** Use the explicit task or acceptance source, then follow the project's source order. Without configuration, trace the PR context or task contract, issue references in commits and the applicable current specification. Follow an intake issue to its effective contract and superseding decisions. Compare promised outcomes with the actual paths, including affected consumers outside the diff. Look for missing behaviour, unintended scope and a plausible implementation that produces the wrong outcome. Cite the requirement and a reachable case. The implementation cannot supply its own missing requirement.

If an essential source is missing, report what that prevents you from deciding. Ask for its location only after checking available sources. If the user confirms there is no spec, record `no spec available` under Spec and still complete Standards. A gap on one axis cannot be cleared by the other's result.

## Reconcile and hand back

Collect both contributions and check their versions against the candidate. Resolve overlaps against the source, check the joins and pursue missing evidence. If coverage remains incomplete, name the gap and withhold the affected conclusion.

Keep **Standards** and **Spec** distinguishable even when they point to the same hunk. In a standalone review use those headings and give each axis its scope, conclusion, finding count, most consequential issue if any, and supporting evidence. When called by another reviewer, return the two judgements in the caller's format. The lead owns formal identifiers, severity and any authorised publication.
