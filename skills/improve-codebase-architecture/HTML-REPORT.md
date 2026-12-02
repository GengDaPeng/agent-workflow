# HTML Report Format

Write one static HTML document. Use only the Tailwind CDN and Mermaid ESM import as scripts. Replace placeholders for each candidate.

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Architecture review — {{repo}}</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <script type="module">
    import mermaid from "https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs";
    mermaid.initialize({ startOnLoad: true, theme: "neutral", securityLevel: "loose" });
  </script>
</head>
<body class="bg-stone-50 text-slate-900">
  <main class="mx-auto max-w-5xl space-y-10 px-6 py-12">
    <header><h1>{{repo}} architecture review</h1>{{date and diagram legend}}</header>
    <section id="candidates">
      <article id="{{slug}}">
        <h2>{{candidate}}</h2>
        <p>{{strength badge and dependency category}}</p>
        <p class="font-mono">{{files}}</p>
        <div class="grid gap-4 md:grid-cols-2">{{before and after figures}}</div>
        <p>{{problem}}</p><p>{{solution}}</p>
        <ul>{{wins}}</ul>
      </article>
    </section>
    <section id="top-recommendation"><h2>Top recommendation</h2>
      <a href="#{{slug}}">{{candidate}}</a> — {{why first}}
    </section>
  </main>
</body>
</html>
```

Give each candidate a titled card. Badge `Strong` (emerald), `Worth exploring` (amber) or `Speculative` (slate), plus `in-process`, `local-substitutable`, `ports & adapters` or `mock`. Name affected files. Give one sentence each for friction and solution. Wins (≤6 words each) identify locality, leverage and test improvements. Flag a conflicting decision by exact record in amber.

Label before/after diagrams side by side, about 320px tall. Legend: solid box = module, dashed line = seam, red arrow = leakage, thick dark box = deep module. Use Mermaid for call graphs, dependencies or sequences. Use inline SVG or divs for cross-sections, interface/implementation proportions and collapsed calls. Use whitespace, small schematic labels and one accent. Use project terms for domain concepts and the `codebase-design` glossary for architecture.
