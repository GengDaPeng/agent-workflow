---
name: diagnosing-bugs
description: Diagnose bugs, intermittent failures and performance regressions with a reproducible feedback loop.
---

# Diagnosing Bugs

Justify any skipped phase. Read glossary and local decisions from [domain parameters](../../../docs/agents/domain.md) (defaults: root CONTEXT.md and `docs/adr/`). Use env vars for credentials. Replace secrets with `<REDACTED>` before showing any command, output or artifact, including captured headers. Quote only signal-bearing lines. Ask if redaction leaves essential evidence unavailable.

## 1. Build a feedback loop

Use code, logs and runtime evidence to form provisional, falsifiable hypotheses. Build one unattended command that reaches the actual path and detects the user's exact symptom. Try, roughly in order:

1. A failing test at the seam, HTTP request or CLI fixture with a known-good output.
2. A headless browser assertion, captured trace replay or minimal throwaway harness.
3. A property/fuzz loop for intermittent wrong results, `git bisect run` between known states, or differential runs on identical input.
4. If a human must act, use the [HITL loop template](scripts/hitl-loop.template.sh) to collect the result.

Show the exact command and its redacted output from at least one run. For [human-driven loops](scripts/hitl-loop.template.sh), include the captured result. Narrow setup and assertions to seconds. Pin time, random seed, data and network. For flakes, repeat the trigger, stress concurrency or vary timing until the reproduction rate is high and measurable. If blocked, report attempts and what remains unseen. Continue distinguishing causes. Request only the access, artifact or instrumentation permission that blocks the next probe. Phases 3–4 can guide reproduction while its evidence is outstanding.

## 2. Reproduce and minimize

Observe the user's specific error, output or timing across repeated runs. Capture it. Remove one input, caller, setting or step at a time, rerunning after each cut, until every remaining element is necessary to reproduce.

## 3. Rank hypotheses

Show 3–5 ranked, falsifiable causes before testing them. For each predict what specific change removes or worsens the symptom. Incorporate user knowledge when available, otherwise proceed with the ranking.

## 4. Test predictions

Change one variable per probe. Prefer a debugger/REPL, then targeted logs at distinguishing boundaries with a unique prefix such as `[DEBUG-a4f2]`. For a performance regression first baseline timing, profile or query plan, then bisect.

## 5. Fix and verify

Turn the minimized repro into a failing test before the fix if a seam exercises the real caller pattern. If none does, document the architectural gap. Observe red. If red required mutating code or fixtures, diff against a pristine copy to confirm the mutation landed. Apply the causal fix, observe green, then rerun the original unminimized scenario.

## 6. Close

Report cause, supporting evidence, regression result and original symptom recheck. If the original cannot be rerun, state the gap and limit the conclusion. Search the unique prefix and remove debug instrumentation. Delete throwaway harnesses or move them to a marked debug location. Include the confirmed hypothesis in the commit/PR message. Record a prevention recommendation after the fix. For a missing seam or hidden coupling, name it and suggest the user run `improve-codebase-architecture`.
