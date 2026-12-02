# Test design

Read existing proof and acceptance terms. Name the reachable failure, owner, observable seam, independent oracle and non-proof boundary. Resolve missing semantics at the acceptance source. Reuse adequate proof, extend a case for the same evidence, add a case for a distinct gap. Compare assertions and real dependencies before merging tests.

## Choose the direct seam

| Proposition | Lowest direct seam |
|---|---|
| Rules, mappings, calculations, limits | Unit |
| Persistence, constraints, transactions, audit, cleanup, integration | Integration with real dependency |
| HTTP, auth, validation, response | API/contract |
| UI state and interaction | Unit/component |
| Routing and critical journey | Browser/end-to-end |
| Producer/consumer compatibility | Contract or both sides |

State what each seam catches and misses. Follow project seam agreement, otherwise confirm with the user before writing. Extra layers require a distinct reachable risk and [verification-stop.md](verification-stop.md).

Use independent expectations from acceptance, worked examples or external contracts. Assert actual members and justified exceptions so empty results or missed enumeration cannot pass accidentally. Fixed counts/snapshots need a contract. Cover decisive permit, denial and failure branches for identity, scope, authorization, transitions, idempotency and errors. Structural assertions need a protocol, architecture or observable order to protect. Keep test-only exports/flags/wrappers out of production interfaces.

Trace discovery and consumers to intended run scope. Match setup and data size to risk, justify expensive triggers separately. Record reuse/extend/new and scope per proof group in the existing task/design. Revisit gaps or observed cost; reconcile with the first required run or reusable evidence before handoff.

## Real dependencies and isolation

Apply [environment, access and cleanup policy](../../../../docs/agents/testing.md). For parallel runs isolate schemas, cache/queue namespaces and buckets. Keep cases repeatable, independent and order-insensitive. Reuse fixtures, extract support only for multiple consumers. Observe rollback/residual writes outside the completed transaction. Mock only outside the seam; use an adapter substitute for uncontrollable externals and report unproved real integration. Report unavailable dependencies. Test/demo/preview data cannot prove production initialization or readiness.
