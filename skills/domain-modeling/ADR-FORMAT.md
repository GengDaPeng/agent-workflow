# ADR Format

Use the configured decision location, default `docs/adr/`. Create the directory with the first decision. Increment the highest existing number and name the file `NNNN-slug.md`.

```md
# {Short title of the decision}

{1-3 sentences: what's the context, what did we decide, and why.}
```

Add only useful sections: status frontmatter (`proposed | accepted | deprecated | superseded by ADR-NNNN`), considered options worth remembering, or non-obvious consequences. Record the reason for an enduring architecture, integration, technology, ownership or scope decision when the entrypoint's three criteria hold. Include hidden constraints or rejected alternatives if they explain the choice.
