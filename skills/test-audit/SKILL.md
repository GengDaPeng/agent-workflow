---
name: test-audit
description: Audit test value, consolidate duplicate proof and remove obsolete test-only seams when authorized.
---

# Test Audit

Work one owner-boundary batch. Review is read-only. Edit tests or production seams only with authorization. Ask what real failure a candidate catches that stronger remaining proof would miss.

## Discovery

Read each complete test, owner, entry point, callers, siblings, overlapping tests, CI routing and history. Inspect dependency source for dependency-backed claims. Use parallel discovery lanes for broad scope. Look for assertion-free probes, self-comparisons, copied inventories, private call assertions, source greps, repeated shared contracts and tests keeping dead code alive.

Keep unique regression coverage and the cheapest independent guard for an API, protocol, config, migration, storage, security, platform, default, prompt-byte, generated, package, release or architecture contract, including observable call order. Slowness or sensitivity to refactors alone does not justify removal.

## Candidate evidence

Identify exact test and detectable failure, stronger remaining proof or why none is needed, non-test callers, relevant history, removable support or production code and focused validation command. Leave uncertain items as recommendations.

## Edit and validate

Move retained regressions to their owner and consolidate repeated package assertions into a generic contract. Remove obsolete test-only exports, globals, wrappers or dead paths after verifying no non-test callers and continued coverage of the original failure. Avoid aliases and tests that repeat implementation.

Call the Skill tool: `tdd`. Use `test-design` for proof changes, `verification-execution` for runs/reuse and project environment policy, `verification-stop` before adding support or layers. Validate each change and affected regressions. For a removed source check or gate assertion, run the owning script or dry-run. Run `git diff --check`.

Stop at the authorized batch. Report removed tests, reasons to retain others, production simplifications, run/unrun scope, production vs test LOC and remaining candidates. Another batch, push, PR and merge each require separate authorization.
