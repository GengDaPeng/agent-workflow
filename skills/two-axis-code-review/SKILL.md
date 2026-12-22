---
name: two-axis-code-review
description: Review a change range from a fixed commit, branch, tag, or merge-base, or from an active implementation session, against repository standards and the originating spec.
---

# Two-Axis Code Review

Reach two separate judgements about the same candidate. **Standards** asks whether the engineering rules hold. **Spec** asks whether the change delivers the intended behaviour and stays within scope. A perfectly idiomatic withdrawal handler can still let the wrong teacher withdraw a request. A correct withdrawal can still duplicate a rule that must have a single owner.

Work read-only. Preserve the caller's role and stop point. A developer can use both axes for local self-review. Formal A/S review requires a reviewer isolated from implementation, even for a small diff. Delegating part of a self-review does not confer independent review status.

## Fix the scope and evidence

Read [task sources](../../../docs/agents/issue-tracker.md) and [review parameters](../../../docs/agents/review.md) for project routing, standards and citation requirements. Use the defaults below where unspecified.

- **Existing PR.** Reuse the upstream reviewer's fixed head, comparison range, task context and evidence. If the project routes PRs through a designated reviewer and this is a direct PR request, start there to fix live evidence. A recheck keeps its original findings and full repair delta. Do not restart upstream review from a delegated check.
- **Named base.** Resolve the base and head to commits. For a branch comparison use `git diff <base>...<head>` and `git log <base>..<head> --oneline` with those IDs. Honour an expressly supplied range, patch or single-commit target.
- **Active implementation.** Recover the task baseline and inspect the entire candidate. Include task commits, index, unstaged changes and the contents of every in-scope untracked file. Use `git status --short --untracked-files=all` alongside the diffs. Separate pre-existing work. A clean unstaged diff alone tells you very little.

Resolve ambiguities from the assignment and Git history before asking. An invalid reference, unknown boundary or empty scope cannot earn a pass. Keep file contents tied to the snapshot, including local files that a commit ID cannot identify. If the candidate moves, identify the affected evidence and refresh it before claiming coverage of the new version.

## Judge both axes

**Standards.** Start with named rules and configured entry points. Find applicable repository and path-specific instructions, including `CODING_STANDARDS.md` and `CONTRIBUTING.md` where present. For code, apply the [code-quality baseline](references/code-quality.md) with repository rules taking precedence. Resolve uncertain framework behaviour against the installed version or applicable official source. Cite the rule and changed location to the project's evidence standard. Distinguish a binding violation from a judgement call. For the latter, show who can encounter the problem and how. Avoid duplicating a finding already enforced by tooling.

**Spec.** Use the explicit task or acceptance source, then follow the project's source order. Without configuration, trace the PR context or task contract, issue references in commits and the applicable current specification. Follow an intake issue to its effective contract and superseding decisions. Compare promised outcomes with the actual paths, including affected consumers outside the diff. Look for missing behaviour, unintended scope and a plausible implementation that produces the wrong outcome. Cite the requirement and a reachable case. The implementation cannot supply its own missing requirement.

If an essential source is missing, report what that prevents you from deciding. Ask for its location only after checking available sources. If the user confirms there is no spec, record `no spec available` under Spec and still complete Standards. A gap on one axis cannot be cleared by the other's result.

## Decide whether to split

One reviewer can examine both axes separately for a bounded change. Reuse applicable evidence from other reviews, including execution traces from `zong-heng-audit`. Check its version and coverage, then draw each conclusion from its own sources.

Split when project rules require independent groups, a separate perspective is necessary or one context cannot cover the risks deeply. Preserve mandatory isolation and specialist groups, including any required L3 review. If required separation is unavailable, report the gap. Divide by genuinely independent responsibilities or failure paths. Keep a shared invariant and its consumers together or explicitly assign someone to check the join.

Give each group the fixed snapshot, relevant original sources, scope and neighbouring obligations. Use fresh contexts for independent work. A self-review group may inherit implementation context. A targeted recheck may reuse its own eligible review context. Keep other groups' conclusions out of the brief. Groups return evidence and gaps only to the lead reviewer, without publishing, writing to the tracker or assigning formal finding IDs.

## Reconcile and hand back

Collect every required contribution. Resolve overlaps against the source, check the joins and pursue missing evidence. If coverage remains incomplete, name the gap and withhold the affected conclusion.

Keep **Standards** and **Spec** distinguishable even when they point to the same hunk. In a standalone review use those headings and give each axis its scope, conclusion, finding count, most consequential issue if any, and supporting evidence. When called by another reviewer, return the two judgements in the caller's format. The lead owns formal identifiers, severity and any authorised publication.
