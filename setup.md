# Set up a project

**What will this project produce or keep track of?** Pick the closest row. A project can change its profile as its purpose evolves.

| Intended outcome | Instructions | Example first objective | What a later session will need |
| --- | --- | --- | --- |
| An answer or a decision supported by evidence | Core + research | Compare two offers for a household using 2,400 kWh a year. | The usage figure came from the household’s annual statement. Both estimates must use the same period and consumption. |
| Software someone will maintain | Core + software | Make a tariff calculator pass its first cost calculation test. | The calculator accepts a rate in pence per kWh. A test with 100 kWh at 25 p/kWh should yield £25 for the energy charge. |
| A record or reference you expect to consult again | Core alone | Record the first garment that fits well. | The retailer, cut, size and measurements make it possible to find a similar fit later. |
| A draft, event plan, or other ongoing work | Core alone | Draft the programme for a half-day workshop. | The organiser reserved the final half hour for questions. |

The figures above are illustrative. Choose by the deliverable. A spreadsheet or script used to investigate a household decision still fits the research row.

For a continuing record, begin with one entry and the question it should help answer later. [Examples of case records, personal references and project plans](examples/project-examples.md)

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

Create `memory/summary.md` with the real objective, the starting information you have, and one concrete next action. Here is a first entry for the illustrative household decision.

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
