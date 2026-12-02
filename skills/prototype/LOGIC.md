# Logic Prototype

Build one self-contained, double-clickable HTML/CSS/JS file for a domain expert to drive. For visual alternatives, use [UI.md](UI.md).

1. State the model and question visibly at the top. Put domain logic in a portable script block. Choose a reducer for discrete actions, explicit transitions for legality, pure functions for transformations or a module with methods for owned state. Keep DOM access in the page shell.
2. Show the full relevant state as labelled fields in domain language. Give each action a free-play button, dispatch it and redraw after every click. Explain changes in plain words.
3. Add a tab per scenario. Describe the starting situation and what to watch. Reset to a known state on start. Each ordered step is a real button that executes the action and advances. Include a happy path, awkward edge and attempted illegal action.
4. Use clear typography, spacing and one accent. Inline assets and code so the demo travels without a server, framework or build step. Share or open the file, observe where behavior surprises the user and add cases they need.
5. Record the answer per [SKILL.md](SKILL.md). Carry validated logic into the real module. Keep the HTML shell with the throwaway artifact.
