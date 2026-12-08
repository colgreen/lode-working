# Set up a project

**What will this project produce or keep track of?** Pick the closest row. A project can change its profile as its purpose evolves.

| Intended outcome | Instructions | What a later session will need |
| --- | --- | --- |
| An answer or decision supported by evidence | Core + research | The question, sources, and reasoning behind the conclusion. |
| Software someone will maintain | Core + software | The intended behaviour, design decisions, and how to verify them. |
| A plan, draft, or continuing record | Core alone | The current state and any decisions or events someone will need to look up. |

For a continuing record, start with one entry. In an equipment log, the date, fault and repair are enough for someone to answer “What did we try last time?”

## 1. Put the instructions in the project

Work in the directory that will hold the project. For a new Git repository, create the directory and run `git init` inside it. For an existing project, use its repository root.

Copy the following files **from this guide repository into the target project**. Create the target's `instructions/` directory as you copy. Keep these local copies with the project so they are available in a fresh checkout.

| Source | Target path | When to copy |
| --- | --- | --- |
| [Shared instructions](lode-working.md) | `instructions/lode-working.md` | Always |
| [Lode Working license and attribution](LICENSE) | `instructions/LICENSE` | With the shared instructions |
| [Software profile](profiles/software.md) | `instructions/software.md` | For software |
| [Research profile](profiles/research.md) | `instructions/research.md` | For research |

## 2. Give the project its own entry points

Write the intended outcome in the target's `README.md`. For the tariff decision, “Compare two electricity offers for this household and record the basis for the choice” is enough.

Create `AGENTS.md` in the project root with the following text, or add it to the project's existing instructions.

```markdown
Follow the [shared working instructions](instructions/lode-working.md).
On starting or resuming work, read the [current project state](memory/summary.md).
```

For a software project, append the software profile instruction to `AGENTS.md`.

```markdown
Apply the [software profile](instructions/software.md) when working on the code.
```

For a research project, append the research profile instruction.

```markdown
Apply the [research profile](instructions/research.md) when gathering evidence or making a recommendation.
```

The core-only route needs just the shared instructions and current-state lines. If the project already keeps its instructions or current state elsewhere, reuse those files and adjust the links in `AGENTS.md` to match. Keep project-specific conventions there too.

## 3. Write the first memory entry

Write the real objective, the starting information you have, and one concrete next action in the current-state file named in the target project's `AGENTS.md`. For a new project, create `memory/summary.md`. Here is a first entry for the illustrative household decision.

```markdown
# Household tariff comparison

Compare two electricity offers for the coming year. Use 2,400 kWh for both
estimates, based on the household's annual statement.

Next, collect the unit rate and daily standing charge from each offer.
```

The calculator project starts from a testable requirement.

```markdown
# Tariff calculator

Implement the energy-charge calculation. Rates are entered in pence per kWh
because that is how they appear on the offer sheets.

Next, write a test that 100 kWh at 25 p/kWh produces a £25 energy charge.
```

Keep the entry points, local instructions, and summary in version control. Start a fresh session in the target project and ask it to read `AGENTS.md` and answer “What are we trying to do, what do we already know, and what should we do next?” If the answer depends on the setup conversation, add the missing fact to the summary.
