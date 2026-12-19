# Set up a project

Each project keeps an unchanged copy of [`lode-working.md`](lode-working.md). Its own root `AGENTS.md` tells the assistant to read that copy and points to the current work. The project can then run a fresh session using its own files alone.

## What to copy

Use the two files from the same revision of this repository. Copy them together into the target project, normally beside its root `AGENTS.md`.

| Source in Lode Working | Copy to the target project as |
| --- | --- |
| [Shared instructions](lode-working.md) | `lode-working.md` |
| [Licence and attribution](LICENSE) | `lode-working.LICENSE` |

Keep the project's own licence intact. Include the Lode Working licence and attribution with any substantial excerpts you copy elsewhere. The `AGENTS.md` in this repository is for maintaining Lode Working. Write or adapt the target project's own instructions using the examples below.

## What to customise

Put the project's conventions, exceptions and any explicit delegation of decisions in its `AGENTS.md`. Keep the shared file intact so each project gets the full method and local differences are easy to identify.

Consult the [software profile](profiles/software.md) for projects that produce software and the [research profile](profiles/research.md) for work that depends on interpreting evidence. Use either, both or neither. Draw on them to write specific local rules, such as which tests to run or where to cite sources. The profiles stay here.

## New repository

1. Work in the target project's root. If you're starting in an empty directory, run `git init` there. Give the project a short description in its README.
2. [Copy the core and licence](#what-to-copy). Create a root `AGENTS.md` with the instructions below and add the project's own rules.
3. Start with `memory/summary.md`. Give the actual objective, any known constraints and the first concrete action. Link to it from `AGENTS.md` and from a place people already look for guidance, such as the README.

With the default locations, start `AGENTS.md` with these lines.

```markdown
At the start of each session, read and follow [Lode Working](lode-working.md).
Then read the [project summary](memory/summary.md) to find where to resume.
Project-specific rules in this file take precedence.
```

The [railway history](profiles/research.md#writing-a-railway-history) shows how to resume work directly from a summary. The [energy billing service](profiles/software.md#maintaining-an-energy-billing-service) shows a summary that leads to a plan.

## From one file to several

The [core](lode-working.md#organise-the-lode-as-it-grows) tells the assistant to maintain the summary, map and terminology. Start with a few lines in the summary. A **Map** section can point to the first useful subject notes. **Terminology** can explain a single term. A short plan can sit beside the next action. Leave empty sections and folders out.

Split out one part at a time. For example, when the map grows long, move it to `memory/map.md` and leave a link in the summary. From `memory/summary.md` that link is `[Map](map.md)`. Update any links that pointed into the old section and check the links you moved. The README and `AGENTS.md` can keep pointing to the summary.

Use `memory/terminology.md` when definitions need their own file. When a plan grows, move it to a file under `memory/plans/`. Leave a brief status and a link in the summary. Keep the next step and the context needed to resume in the plan. Let the assistant choose other names and locations that suit the project, discussing consequential choices with the user.

## Existing repository

Read the current `AGENTS.md`, if present, and find where the project already keeps decisions, plans and source material. Preserve existing instructions and links. An established handover file can serve as the summary. If there’s no equivalent, start a summary with the objective and next action in a location that fits the repo.

Reuse an existing contents page, glossary or plans folder where it serves the same purpose. Link these from the summary and make sure people can find them from the project’s own documentation.

[Copy the core and licence](#what-to-copy) to the root or the project's established home for assistant guidance. If a copy already exists, [compare it first](#updating-the-core). Add the two local links and the precedence rule to the root `AGENTS.md`, creating it if needed.

For example, a project that keeps instructions in `docs/` and already has a handover there could use the following lines. Substitute the project's actual paths.

```markdown
At the start of each session, read and follow [Lode Working](docs/lode-working.md).
Then read the [current handover](docs/handover.md) to find where to resume.
Project-specific rules in this file take precedence.
```

If earlier instructions paraphrase the core, compare them with the full text. Keep deliberate project choices explicit. Discuss any discrepancy with the user before removing duplicate wording or changing a rule.

## Scratch space

Follow the project’s existing convention. Otherwise, use `tmp/` at the project root, choosing another name if that one is taken. Create the directory only when needed. For `tmp/`, add `/tmp/` to the root `.gitignore` so Git still sees directories named `tmp/` elsewhere in the project.

Check that someone with a clean checkout can resume the work and find the evidence for a decision without access to your scratch files.

## Updating the core

Each project chooses when to update. Compare the local core with the proposed revision and explain changes that affect how you work together. If the copy contains local edits, agree where those rules belong before replacing it. Keep them in the project's own instructions. Replace the core and its accompanying licence together, then repeat the checks below.

## Check the handover

Keep `AGENTS.md`, the local core, its licence, the summary and any plans needed to resume under version control. Compare the copied files with their sources. Follow the links from `AGENTS.md` to the core and summary, then to the relevant plan if there is one. Use only the target project.

Open the target repo in a fresh session and ask, “From `AGENTS.md`, where do I find the current objective, and what should I do next?” Check that the answer is specific to the project. If a plan mixes proposals with agreed work, check that the assistant can tell which steps it may take and which still need discussion.

Ask what the assistant would do if two records disagreed. It should be able to explain the shared default and any relevant local exception.

Once the focus has moved on, start at the README or contents page and look up an earlier decision by subject. Check that a returning assistant can reach the same explanation from the project summary, including any definitions needed to understand it.
