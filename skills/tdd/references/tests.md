# Good and Bad Tests

Name the behavior and assert one logical outcome through its real seam. Use an independent expectation, such as a known total for a worked input. Repeating the implementation's formula makes its mistake pass.

Check a public result for a caller contract. Direct database assertions can prove persistence, constraints, audit, cleanup or transaction effects. Private methods, internal calls or order need an independent contract to justify assertions. Pick the proposition and seam using [test-design.md](test-design.md).
