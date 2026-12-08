# Project setup and profiles

**Status** — All five documentation changes implemented on the working branch and ready for review. [Original review and rationale](../repository-review.md)

**Goal** — A person or agent can start with an intended outcome, set up a Git repository with appropriate local instructions, and resume useful work in a fresh session.

## Work sequence

1. **Walk through two setups.** Use a household tariff decision and a maintainable tariff calculator. For each, write down the first objective, the smallest useful set of files, and one fact worth retrieving next time. The shared subject makes it clear which differences arise from the deliverable. Use these walkthroughs to settle where the target project keeps its local instructions.
2. **Revise the shared core in `lode-working.md`.** Broaden its scope to include software. Keep the common rules for reading current state, capturing decisions, updating memory, and handing over. Add the continuity test from the review. Move research-specific detail into its profile and retain drafting guidance for projects that use the core alone.
3. **Write the setup path.** Link a short `setup.md` from the README. Start with “What will this project produce?” and offer a core-only route alongside the profiles. Show what to copy and where, a copyable project `AGENTS.md` entry, a human-facing README, and a populated `memory/summary.md` with a first objective and next action. Show how to fit these into an existing layout. Introduce further folders as the work calls for them.
4. **Add the first profiles.** In `profiles/software.md`, credit Lode Coding and show when to record a contract, its rationale, and how to verify it against the code. In `profiles/research.md`, show how to retain the research question, decision criteria, evidence, sources and uncertainty. Keep each profile usable with the same tool-agnostic core.
5. **Publish a two-session example.** Under `examples/`, follow a purchasing decision across a handover. Show the measured space limit that ruled out the first candidate, the few lines saved, and how a later session evaluates a new candidate using that measurement.

## Acceptance checks

- Follow the README from an empty project directory for both walkthroughs. A person and an agent should each be able to identify the applicable instructions, their exact destinations, and the first task. A project outside both profiles should have a complete route through the core.
- Start a fresh session with only the target repo. From its `AGENTS.md`, locate the current objective and next action. For the worked example, check that the saved measurement explains the decision without asking the user again.
- Check that shared rules have one canonical home, profile links work inside the target repo, and the examples use `AGENTS.md` and `memory/`. Consider another profile when a real project surfaces a recurring setup or workflow the existing files cannot express clearly.

## Outcome and verification

The two tariff walkthroughs share the same entry points. They differ in what the returning agent needs to know. The household decision needs the consumption figure and its source. The calculator needs the unit convention and an executable example of the expected result. The [setup guide](../../setup.md) uses a local `lode-working/` directory for the shared file, its license and the selected profile. The folder name identifies the source of the guidance and avoids claiming a generic directory in the target project. A core-only project has the same resume path.

Temporary Git repositories exercised the research, software and core-only routes and the [purchasing handover](../../examples/purchasing-handover.md). Each used the guide's copy table and entry-point snippets. A fresh process opened a clean copy of each project's tracked files, followed the links from `AGENTS.md`, and recovered the expected objective, constraint, and next action. The tray figures reproduced both 7 mm differences. Relative document links were checked in the guide repository and the target examples.

These checks establish that the information is available from the target repo alone. Independent assistant behaviour and first-time human usability still need a field trial.

**Resume prompt** — Review the [setup guide](../../setup.md). In a new assistant session with just a target repository, ask what to do next and why. Record any missing fact or ambiguous instruction before expanding the profiles.
