# Repository review

Reviewed 7 December 2026. The question was whether one repository can explain the method, help someone adopt it, and accommodate different kinds of projects. The assessment is based on reading the instructions and tracing how a new session would use them. A worked handover would give us a way to test that assessment.

## Findings

- **The ongoing workflow is clear.** The instructions tell an agent to distinguish evidence from inference, preserve the rationale for rejected options, and refresh the summary when the project changes. Those rules help a later session make decisions with the context the user has already supplied. [Operating principles](https://github.com/colgreen/lode-working/blob/82c48281f611c706ac78c506c72fd6a70a6f4f2e/lode-working.md#operating-principles)
- **The first session requires guesswork.** The README says to adapt or link the instructions and shows a sizeable directory tree. It gives no copyable project-level instruction or example of a first memory entry. Copying this repository’s own `AGENTS.md` would give the new project rules for maintaining the method itself. [Typical use](https://github.com/colgreen/lode-working/blob/82c48281f611c706ac78c506c72fd6a70a6f4f2e/README.md#typical-use) · [Maintainer instructions](../AGENTS.md)
- **A returning agent can miss the current state.** The startup sequence offers both the README and the memory summary as possible entry points. A project’s `AGENTS.md` could name the exact file to read on return. This repo now uses that convention. [Session start](https://github.com/colgreen/lode-working/blob/82c48281f611c706ac78c506c72fd6a70a6f4f2e/lode-working.md#session-start)
- **Continuity gives the method a useful boundary.** A practical test for recording something is whether losing it would change a later decision, cause someone to repeat work, or make them ask the user again. The current list of things to capture would be easier to apply with that test and a two-session example. [What to capture](https://github.com/colgreen/lode-working/blob/82c48281f611c706ac78c506c72fd6a70a6f4f2e/lode-working.md#what-to-capture)

## Proposed direction

The user suggested that a person or agent setting up a new Git repository could follow different instructions according to the kind of project. The review recommendation is to keep one repository and one canonical core. Software and research are candidate first profiles because they give different answers to “what should the next session know?” Separate repositories would duplicate the shared setup and handover guidance.

Lode Coding offers a model for the software profile. It records current system behaviour, contracts and the reasons for engineering decisions, and checks memory against the implementation when the two disagree. The original method and prompt are primary sources for those practices. Lode Working’s conventions for folder names and tool independence are defined in its own maintainer instructions. Sources consulted 7 December 2026. [Lode Coding method](https://fjzeit.github.io/lode) · [Upstream prompt](https://github.com/fjzeit/lode/blob/main/prompts/SystemPrompt.txt) · [Maintainer instructions](../AGENTS.md)
