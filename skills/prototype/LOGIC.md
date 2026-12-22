# Logic and state prototypes

Pick a scenario that can distinguish two ways the model might work. For example, a teacher edits a note offline. Meanwhile a colleague corrects the attendance status. After the teacher saves, whose changes survive? Show the starting state, action and final stored values. A green “saved” message cannot answer the question.

## Choose what people need to see

For a technical question, a runnable script, existing test fixture or small integration example may be enough. Display inputs and observable outputs, including the failure that would disprove the model. Use the installed implementation when the uncertainty concerns real persistence, concurrency or API semantics. A simulated conflict illustrates a policy but cannot prove the database enforces it.

For a domain expert who wants to try the rules, a self-contained HTML file can be convenient. Use their vocabulary for people, actions and outcomes. Keep the logic separate from display code so the page cannot silently repair an invalid transition. A reducer, a state machine or a few functions can each work. Choose the representation that exposes the disputed behaviour.

## Make a wrong assumption visible

Let the observer replay the sequence from a known state. Show what changed, what stayed untouched and what the next actor can do. When action order matters, let the observer reverse it. When an action should be rejected, show the reason and whether any state changed. Include retry and recovery when those are the source of doubt.

Free exploration is useful for discovering unexpected sequences. A guided example helps someone reproduce a subtle one. Include the controls the question needs. If visual placement or interaction is also at issue, consult the [UI guide](UI.md).

Run the discriminating scenario and explain what remains simulated. Follow [Prototype](SKILL.md) for handoff, retention and adoption. Treat even a convenient stand-alone reducer as experimental code until the real implementation is authorised and verified.
