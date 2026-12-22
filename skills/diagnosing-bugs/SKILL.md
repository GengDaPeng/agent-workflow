---
name: diagnosing-bugs
description: Diagnosis loop for hard bugs and performance regressions. Use when the user says "diagnose"/"debug this", or reports something broken/throwing/failing/slow.
---

# Diagnosing Bugs

Explain the user's actual failure well enough to predict when it will happen and show why a fix prevents it. A nearby red test or a clean log can be quite convincing while the original bug survives. Keep the original trigger, expected outcome and observed symptom available throughout the investigation.

Use the project vocabulary and decisions relevant to the affected behaviour. Find them via [domain parameters](../../../docs/agents/domain.md), defaulting to the root `CONTEXT.md` and `docs/adr/` when present. Stay within the assigned scope. A diagnosis-only request ends with evidence and a recommendation.

## Find a signal that can change your mind

Choose the observation that separates the plausible causes. When an import fails at a known path, check the actual export, resolution and failing invocation directly. When several causes fit, predict what each would produce at the first place their effects differ. Prefer the most informative safe check. Between equally reliable checks, favour faster feedback.

For example, a phone saves a note and overwrites a status changed on another device. Inspect the submitted fields. An old status in the request points toward client state. If the field is absent, trace server defaults, persisted state and later writers. A successful response alone settles none of these. Verify the final value through the original user journey.

Use the evidence to narrow, reject or reopen explanations. Change one variable at a time where practical. If two factors must vary together, account for their interaction before attributing cause. A hypothesis should predict an observation that could prove it wrong.

## Reproduce at the right boundary

Choose a test, a real interaction, a CLI or HTTP invocation, a sanitised trace replay, a targeted harness or a comparison between known states according to what can expose the symptom. Use an isolated checkout for disruptive comparisons. If only a person can perform a step, the [human-assisted loop](scripts/hitl-loop.template.sh) can capture non-sensitive observations.

Run the check against the failing case. Save the relevant input, environment, invocation or actions and actual output. Reduce the case while it still exhibits the same failure. If removing the second writer makes the bug disappear, keep that writer in the reproducer. Retain the full original case for the final check.

- **Intermittent failures.** Preserve failing seeds, ordering, timing and load. Compare occurrences and attempts under stated conditions. Increase sampling or control scheduling according to risk and cost. Forced timing can expose a race but cannot establish its normal frequency. A quiet run alone does not rule it out.
- **Performance regressions.** Measure a baseline at the user-visible endpoint. Compare equivalent inputs, outputs, cache conditions, load and timing boundaries. Profiles, query plans or a version bisection can locate the change. Look for deferred work, reduced functionality and cost shifted to another consumer.
- **No reproduction yet.** Continue checks that can distinguish causes using available facts. State what you tried, what is ruled out and what remains unobserved. Request the specific missing access, redacted example or permission only when it blocks the next useful check. Avoid speculative patches.

## Instrument safely

Use a breakpoint or narrow probe where a prediction can be tested. Tag temporary logs with a unique marker so you can find and remove them. Instrumentation can change timing. Verify the result without it.

Keep credentials in the environment. Redact secrets and private data before saving or sharing commands, traces, screenshots and outputs. Use sanitised fixtures and isolated destinations for replay. Never replay a live mutation just to obtain a faster loop.

## Verify a repair

When authorised to fix, follow the project's test-first rules. Turn the reproducer into a regression check at a seam that reaches the failing interaction. Observe it fail for the expected reason before the repair. If a controlled mutation was needed, compare it with the unmodified case. A mock that simply returns the desired answer cannot demonstrate a fix.

If no suitable seam exists, explain the missing protection and use the strongest available direct observation. A missing seam does not waive required tests or authorise an architecture change. Fix the demonstrated cause within scope, rerun the check and return to the original, unreduced scenario. Verify adjacent paths that share the cause.

Remove your temporary probes and scratch artifacts, check for the marker and inspect the final diff. Preserve requested evidence and other people's work. Report the causal evidence, observed before/after result and outstanding uncertainty. If the original symptom could not be rechecked, limit the conclusion accordingly. Where a practical prevention measure follows, explain which future failure it would catch.
