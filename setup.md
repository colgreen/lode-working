# Set up a project

Use this guide to write or adapt the instructions in your project's root `AGENTS.md`. Start with the project's purpose and what a fresh session will need to know when work resumes.

Read the [shared working practices](lode-working.md). If the project produces software, consult the [software profile](profiles/software.md) for guidance on behaviour, design decisions, and verification. For an investigation or evidence-based decision, consult the [research profile](profiles/research.md). The shared practices alone are a useful starting point for other work.

## New repository

1. Work in the target project's root. If you're starting in an empty directory, run `git init` there. Give the project a short description in its README.
2. Write a root `AGENTS.md` in the project's own terms. Choose the relevant practices from the shared guidance and any profile. Tell the assistant where to start a session, how to handle the work, and what to record for next time. Write these instructions so they can be followed from the target repo alone.
3. Create a short current-state file with the actual objective, any known constraints, and the first concrete action. A useful default is `memory/summary.md`. Link to it from `AGENTS.md`. Let the rest of the layout grow with the work.

For example, a project to choose a document tray might start with this `AGENTS.md`. It incorporates the research practice of distinguishing observations from supplier claims.

```markdown
# Choosing a document tray

At the start of a session, read the [project summary](memory/summary.md).
When comparing trays, distinguish measurements taken on the shelf from
dimensions supplied by the manufacturer. Record why a candidate was ruled
out and where its dimensions came from. When the shortlist changes, update
the summary with the decision and the next check.
```

The first entry in `memory/summary.md` can be short.

```markdown
Choose a document tray that fits the study shelf.
Next, measure the clear width between the uprights before comparing trays.
```

## Existing repository

Read the current `AGENTS.md`, if present, and find where the project already keeps decisions, handovers, and source material. If a handover already contains the next action but a returning agent rarely finds it, adding one link from `AGENTS.md` may be enough. If there is no current-state file, start one with the objective and next action in a location that fits the repo.

You can incorporate the relevant practices directly into the existing instructions. To adopt them gradually, copy `lode-working.md` beside the project's root `AGENTS.md`, or into its established home for agent guidance. Add a link from `AGENTS.md` to the local copy and identify which rules take precedence. Keep the existing instructions and their links when making this addition. If the repo has no `AGENTS.md`, create one that points to its existing guidance and current state.

For a repo with a root-level copy and an existing handover at `docs/handover.md`, the addition could read as follows. Substitute the project's actual paths.

```markdown
Start with the [current handover](docs/handover.md).
Follow the [shared working practices](lode-working.md). If they conflict
with a project-specific rule, the rule in this AGENTS.md takes precedence.
```

If an earlier setup already linked to a local copy elsewhere, that location works too. Consolidate duplicated guidance into `AGENTS.md` when doing so makes the instructions easier to maintain.

## Check the handover

Keep the entry point and the files it references with the project. When copying instruction files or substantial portions of their text, include the Lode Working copyright, license, and attribution notice with that material, preserving the project's own license. [License and attribution](LICENSE)

Open the target repo in a fresh session and ask, “From `AGENTS.md`, where do I find the current objective, and what should I do next?” Check that each local link resolves and the answer is specific to the project.
