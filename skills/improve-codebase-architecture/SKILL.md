---
name: improve-codebase-architecture
description: Find deepening opportunities in a codebase, compare them in a visual HTML report, and explore the chosen candidate through grilling.
disable-model-invocation: true
---

# Improve Codebase Architecture

Surface architectural friction and propose **deepening opportunities** — refactors that turn shallow modules into deep ones. The aim is testability and AI-navigability.

Use two vocabularies in the review:

- Call the Skill tool: `codebase-design`. Use its terms exactly and apply its deletion test, interface-as-test-surface principle and adapter test when judging a seam.
- The project glossary gives names to good seams; the decision records identify conclusions this command should not re-litigate. Both locations come from the project parameter file [`docs/agents/domain.md`](../../../docs/agents/domain.md); without it, the defaults are a root CONTEXT.md and ADRs in `docs/adr/`.

## Process

### 1. Explore

**Scope before you scan.** Deepening pays off when the module changes again, so give recently active areas more weight.

- If the user named a direction — a module, a subsystem, a pain point — take it, and skip the inference below.
- Otherwise, walk back a good stretch of the commit history (`git log --oneline`) to find the codebase's hot spots — the files and areas that keep coming up — and let those paths pull your attention first. If the changes are scattered with no clear hot spot, widen the net.

Read the project glossary and the decision records in the area you're touching first.

Have a sub-agent with a fresh context explore the codebase and describe where understanding or changing it becomes difficult:

- Where does understanding one concept require bouncing between many small modules?
- Where are modules **shallow** — interface nearly as complex as the implementation?
- Where have pure functions been extracted just for testability, but the real bugs hide in how they're called (no **locality**)?
- Where do tightly-coupled modules leak across their seams?
- Which parts of the codebase are untested, or hard to test through their current interface?

Apply the **deletion test** to a suspected wrapper. If removing it eliminates complexity, it is a candidate for removal. If each caller would have to reconstruct the same behavior, the module is already doing useful work.

### 2. Present candidates as an HTML report

Write a self-contained HTML file to the OS temp directory so nothing lands in the repo. Resolve the temp dir from `$TMPDIR`, falling back to `/tmp` (or `%TEMP%` on Windows), and write to `<tmpdir>/architecture-review-<timestamp>.html` so each run gets a fresh file. Open it for the user — `xdg-open <path>` on Linux, `open <path>` on macOS, `start <path>` on Windows — and tell them the absolute path.

Use Tailwind via CDN for layout and Mermaid via CDN for call graphs, dependencies and sequences. For mass diagrams, cross-sections or collapse animations, use CSS/SVG. Show each candidate before and after.

For each candidate, render a card with:

- **Files** — which files/modules are involved
- **Problem** — why the current architecture is causing friction
- **Solution** — plain English description of what would change
- **Benefits** — explained in terms of locality and leverage, and how tests would improve
- **Before / After diagram** — side-by-side, custom-drawn, illustrating the shallowness and the deepening
- **Recommendation strength** — one of `Strong`, `Worth exploring`, `Speculative`, rendered as a badge

End the report with a **Top recommendation** section: which candidate you'd tackle first and why.

**Use the repository glossary vocabulary for the domain, and the `codebase-design` vocabulary for the architecture.** If the glossary defines "Order," talk about "the Order intake module" — not "the FooBarHandler," and not "the Order service."

**Decision conflicts**: if a candidate contradicts a recorded decision, surface it only when the friction is real enough to justify reopening that decision. Mark the exact decision record and conflict in the card; do not list theoretical refactors already ruled out.

See [HTML-REPORT.md](HTML-REPORT.md) for the full HTML scaffold, diagram patterns, and styling guidance.

Do NOT propose interfaces yet. After the file is written, ask the user: "Which of these would you like to explore?"

### 3. Grilling loop

Once the user picks a candidate, call the Skill tool: `grilling` to walk the decision tree with them — constraints, dependencies, the shape of the deepened module, what sits behind the seam, what tests survive.

Side effects happen inline as decisions crystallize — call the Skill tool: `domain-modeling` to keep the domain model current as you go:

- **Naming a deepened module after a concept not in the glossary?** Add the term to the glossary. Create the file lazily if it doesn't exist.
- **Sharpening a fuzzy term during the conversation?** Update the glossary right there.
- **User rejects the candidate with a load-bearing reason?** Offer to record it where the parameter file says decisions go (by default, an ADR) so future architecture reviews do not re-suggest it. Skip ephemeral reasons ("not worth it right now") and self-evident ones.
- **Want to explore alternative interfaces for the deepened module?** Call the Skill tool: `codebase-design` and use its Design It Twice guidance to compare real trade-offs at the call site.
