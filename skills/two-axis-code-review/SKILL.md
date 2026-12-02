---
name: two-axis-code-review
description: Review a commit range or active task diff against independent Standards and Spec axes.
---

# Two-axis code review

Read [tracker parameters](../../../docs/agents/issue-tracker.md) and [review parameters](../../../docs/agents/review.md) for PR routing, ordered spec sources, standards and evidence requirements.

## Fix the review boundary

For an existing PR, if project parameters specify an upstream PR review skill, call it with the Skill tool first unless it already routed the fixed evidence here; otherwise use the supplied comparison base. Use the supplied commit, branch, tag or ref. Verify `git rev-parse <fixed-point>`, capture `git diff <fixed-point>...HEAD` and `git log <fixed-point>..HEAD --oneline`. For implementation self-review without a supplied ref, capture all task commits, staged and unstaged diffs and `git status --short`. Read every in-scope untracked file. Ask if pre-existing work cannot be separated. Stop on a bad ref or empty evidence.

## Find the sources

Spec priority: explicit acceptance or supplied spec, then configured task sources (follow exact pointers), then commit-linked issue and its current contract, then formal feature spec. If missing, ask the user. Skip Spec only on confirmation and report `no spec available`.

For Standards start with task and project entries. Search repository-wide for coding standards, including CODING_STANDARDS.md and CONTRIBUTING.md when present. Select the smallest applicable current set. Check unresolved framework behavior against installed types/source or official docs.

## code-quality

For every code review include [the code-quality baseline](references/code-quality.md) on Standards. Repository rules prevail. Each judgment needs a concrete consequence in the changed code.

## Review independently

Keep axes separate until aggregation. Split each by independent owner, lifecycle, risk or diff only when that preserves invariants and outcome. One subagent per group, no fixed count. Dispatch in parallel as slots allow or in batches on the same boundary. Give each the fixed diff/version, scope, adjacent invariant or journey, source paths/sections/versions. Agents read accessible sources themselves; supply attributed, versioned excerpts otherwise.

Only implementation self-review may inherit the developer conversation. Other reviews start fresh. Targeted rechecks may reuse the same axis's prior context. Groups report only to the reviewer. No tracker, task or document writes, formal IDs, user-facing conclusions or cross-axis findings in the brief.

- **Standards**, under 400 words: cite the rule or evidence to project standard, quote the hunk and explain the reachable consequence. Separate hard violations from judgment calls. Skip tool-enforced issues.
- **Spec**, under 400 words: quote the spec line for each missing/partial requirement, unrequested behavior or incorrect implementation.

Wait for every required group. Request targeted continuation for incomplete coverage. Reconcile overlaps and gaps within each axis. Report under `## Standards` and `## Spec`; close with one line giving the count and worst issue in each. Preserve independent judgments.
