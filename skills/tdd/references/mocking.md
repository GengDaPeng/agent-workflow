# When to Mock

Keep the behavior under test real. Use [test-design.md](test-design.md) to identify collaborators outside that seam. Substitute an external adapter, clock, RNG or filesystem when it helps isolate the proposition. Team ownership alone does not decide. A mocked store proves only unit behavior.

Inject external dependencies at the boundary. Prefer typed operations for each external action over a generic fetcher that forces every mock to interpret requests.
