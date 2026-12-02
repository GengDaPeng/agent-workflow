# Deepening

Use the terms in [SKILL.md](SKILL.md). Classify each dependency before choosing a seam.

| Dependency | Design and proof |
|---|---|
| In-process computation or state | Merge responsibilities and test the new interface directly. |
| Local-substitutable I/O | If a local stand-in exists, run it in the suite behind an internal seam. |
| Remote, owned service | Keep logic in one deep module. Inject a transport adapter at a port and exercise the logic with an in-memory adapter. |
| External service | Inject its port and use a mock adapter for behavior outside the module. |

Introduce ports only for justified variation. Keep internal seams behind the interface. Test observable outcomes through the deepened interface. Once that suite covers the old shallow-module tests, remove superseded cases. Preserve distinct regressions.
