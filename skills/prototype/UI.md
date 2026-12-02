# UI Prototype

For state-model questions use [LOGIC.md](LOGIC.md). For visual choices:

1. State the design question, route and variant count in a line near the prototype. Default to three variants, cap at five. Mount them inside the existing host page, even for a new section. Preserve fetches, params and auth. If no plausible host exists, add a clearly named throwaway route using project conventions.
2. Give each variant a named component, the same available data and the project's styling system. Vary layout, information hierarchy and primary action. Keep shared primitives small enough for variants to diverge. Stub mutations.
3. Swap only the rendered subtree. Use a shared floating bottom-center switcher, visually distinct, hidden in production. Show previous/next arrows and the current key/name. Wrap at both ends. Use the router to update `?variant=` (default A) for reloads and shared links. Support ←/→ except when input, textarea or contenteditable has focus.
4. Share the route and keys. Ask which pieces to keep, including combinations across variants. Record the choice and why per [SKILL.md](SKILL.md). Implement the selected design to production standards in its host or a real new route. Remove the switcher, losing variants and throwaway route from main.
