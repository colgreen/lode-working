# Set up a project

Keep the Lode in the project’s Git repository alongside the work it describes. Read the [shared instructions](lode-working.md) and the project’s own `AGENTS.md`, if present, before making changes.

Clarify the project boundaries with the user if necessary. If the project isn’t already under Git version control, initialise a repository in the project root.

Follow the steps for a [new project](#new-project) or an [existing project](#existing-project), then [finish setup](#finish-setup). If the project already uses Lode Working, see [Updating the core](#updating-the-core).

When the user identifies a related repository, check its usual entry points, such as `AGENTS.md` and the README, for an existing Lode or other project knowledge. Consult relevant entries and link to useful sources. Respect the limits the user sets on what you may read or change. If the repositories have different audiences, raise any concerns with the user before including sensitive information in the Lode.

## What to copy

Use the two files from the same revision of this repository. The number and date at the top of `lode-working.md` identify the pair. Copy both files unchanged into the target project, normally beside its root `AGENTS.md`.

| Source in Lode Working | Copy to the target project as |
| --- | --- |
| [Shared instructions](lode-working.md) | `lode-working.md` |
| [Licence and attribution](LICENSE) | `lode-working.LICENSE` |

Keep the project's own licence intact. Include the Lode Working licence and attribution with any substantial excerpts you copy elsewhere. The `AGENTS.md` in this repository is for maintaining Lode Working. Write or adapt the target project's own instructions using the examples below.

## What to customise

Put the project's conventions, exceptions and any explicit delegation of decisions in its `AGENTS.md`. Keep the shared file intact so each project gets the full method and local differences are easy to identify.

Consult the [software profile](profiles/software.md) for projects that produce software and the [research profile](profiles/research.md) for work that depends on interpreting evidence. Use either, both or neither. Draw on them to write specific local rules, such as which tests to run or where to cite sources. The profiles stay here.

## New project

1. Give the project a short description in its README.
2. [Copy the core and licence](#what-to-copy). Create a root `AGENTS.md` with the instructions below and add the project's own rules.
3. Start with `memory/summary.md`. Describe the project’s purpose, any known constraints and the first action if one has been agreed.

With the default locations, start `AGENTS.md` with these lines.

```markdown
At the start of each session, read and follow [Lode Working](lode-working.md).
Then read the [project summary](memory/summary.md) for context and any work in progress.
Project-specific rules in this file take precedence.
```

The [railway history](profiles/research.md#writing-a-railway-history) shows how to resume work directly from a summary. The [energy billing service](profiles/software.md#maintaining-an-energy-billing-service) shows a summary that leads to a plan.

## Existing project

Take a preliminary look at the project. Find where it keeps decisions, plans and source material. Preserve existing instructions and links.

Unless the user has already specified the scope, recommend an approach and agree with them how much to investigate during setup. Consider a brief overview and a [plan](lode-working.md#working-with-plans) for more detailed work over later sessions.

If the project has existing documentation, discuss with the user where to keep it, which records you should maintain as part of the Lode and how existing update and review procedures apply. Explain how you can [revise, move or remove Lode material](lode-working.md#authority-within-the-lode) and [when you archive or delete closed plans](lode-working.md#close-plans).

Treat existing records as references by default. Move them or take on their upkeep only with the user’s agreement or within the scope of an explicit delegation. Record the agreed responsibilities and exceptions in the project’s `AGENTS.md`.

An established handover file can serve as the summary. If there’s no equivalent, use `memory/summary.md` or a location that fits the project. Where appropriate, reuse an existing contents page, glossary or plans folder and link to it from the summary.

[Copy the core and licence](#what-to-copy) to the root or the project's established home for assistant guidance. If a copy already exists, [compare it first](#updating-the-core). Link the local core and summary from the root `AGENTS.md`, creating it if needed. State that project-specific rules take precedence.

For example, a project that keeps instructions in `docs/` and already has a handover there could use the following lines. Substitute the project's actual paths.

```markdown
At the start of each session, read and follow [Lode Working](docs/lode-working.md).
Then read the [current handover](docs/handover.md) for context and any work in progress.
Project-specific rules in this file take precedence.
```

If earlier instructions paraphrase the core, compare them with the full text. Keep deliberate project choices explicit. Discuss any discrepancy with the user before removing duplicate wording or changing a rule.

Then [build the initial Lode](#build-the-initial-lode), even when no further work is planned.

## Build the initial Lode

Adapt the following steps to the agreed scope. Even a brief overview should show readers where to find the main parts of the work, how to check important findings and what remains unexplored.

1. **Explore the project.** Survey the main areas of work. Read relevant documentation and examine a representative sample of the work itself. For software, you might trace a feature through its implementation and any tests. For research, you might trace a conclusion back to its sources.
2. **Explain how it fits together.** Summarise the project’s purpose and current state. For each area you cover, explain its role, how it relates to the others and where to find the details. Define important terms. Link to good existing explanations. Add focused entries where understanding a subject requires piecing together several sources.
3. **Record what you learn.** Capture key findings, constraints and decisions with their supporting evidence. Distinguish established reasons from inferences. Identify important gaps and [record conflicting accounts](lode-working.md#discuss-discrepancies-before-acting) alongside the subject. Include work in progress and agreed next steps where they exist.

Focus deeper investigation on areas where mistakes or rediscovery would be costly. Ask the user about gaps that affect setup.

Flag urgent findings as soon as you discover them and explain the consequences. Continue with the parts of setup that need no decision. For example, conflicting instructions about where to keep the summary may require clarification before you move it. Disagreements about the project’s behaviour can remain open.

For the [monthly report](lode-working.md#explain-the-topic), a short `memory/summary.md` can connect the report’s purpose to a query and a test.

```markdown
The monthly report measures incoming demand for support. Each request
counts once, in the month it first arrived.

## Map

- The [report query](../reports/demand.sql) groups requests by opening date.
- The [reopening test](../tests/test_demand.py) checks that a request
  opened in March and reopened in April counts only in March.

## Terminology

Incoming demand counts new requests. Workload also includes work on
requests from earlier months.
```

Suppose an older handbook says reopened requests count again. In the summary, attribute the counting rule above to the current query. Link to the handbook and explain that its rule would also count the request in April. You can finish setup with the intended rule still open.

## From one file to several

Use the [core’s layout guidance](lode-working.md#organise-the-lode-as-it-grows) to decide what belongs in the summary. Leave empty sections and folders out.

Split out one part at a time. For example, when the map grows long, move it to `memory/map.md` and link to it from `memory/summary.md` with `[Map](map.md)`. Update links to the old section and check the links you moved. The README and `AGENTS.md` can keep pointing to the summary.

## Scratch space

Create [scratch space](lode-working.md#decide-what-to-keep) only when needed. If you use `tmp/` at the project root, add `/tmp/` to the root `.gitignore` so Git still sees directories named `tmp/` elsewhere in the project.

Check that the Lode contains everything needed to resume work and verify findings without access to scratch files.

## Finish setup

Link to the project summary from the README and explain what readers will find there. Check the link wherever the README appears. If a package includes the README without the Lode, link to the summary in the source repository or give its path in plain text.

For an existing project, record the findings in the wider Lode first so readers can find and understand them even if they skip every proposal. If further investigation would help or the findings are significant or complex, you may [draft a plan](lode-working.md#working-with-plans) without asking. Link to the findings, highlight any serious risk and explain any suggested priorities. Mark each draft **Proposed** in both the plan and the summary.

Compare the copied files with their originals, disregarding only differences between LF and CRLF line endings. Using only the target project, follow the links from `AGENTS.md` to the core and summary, then to the findings and any plans.

Check that `AGENTS.md`, the README, the local core, its licence, the Lode and any plans are either tracked by Git or visible as untracked files. [Leave setup changes uncommitted](lode-working.md#protect-uncommitted-work) unless the user requested a commit or explicitly delegated that responsibility. Staging is optional.

Assume the user may read only the final report. **Lead with any serious risks**, even if you flagged them earlier. Explain what could go wrong and under what conditions. Include any immediate precautions the evidence supports. If adding a [warning](lode-working.md#keep-the-lode-current-as-you-work) to existing instructions needs the user’s agreement, recommend where to put it and leave the instructions unchanged.

Keep the report brief. Summarise what you covered and any important gaps. Explain why the main findings matter and link to the evidence and any proposed plans. Say what changed, what you staged or committed, what you verified and what remains uncertain. Identify any files that need to be committed together to share the setup.

If work is underway, suggest in the report that the user start a fresh session and ask “Where were we up to?” They can then check that the assistant understands what’s been decided, what remains outstanding and which steps still need discussion.

Stop there, even if a finding is urgent. Don’t ask the user to review or approve proposals as part of setup. The user can initiate discussion, further investigation or fixes separately, often in a fresh session.

## Check the handover

After setup, you can check the result in a fresh session using only the project. For an existing project, ask, “What is this project for, how do its main parts fit together, and where can I check an important decision or finding?” Follow the references and check that the evidence supports the answer.

Ask how the assistant would handle conflicting records during a review and when making a change that depends on choosing between them. Check that it can explain when to continue, when to pause and any relevant local exception.

Once the focus has moved on, start at the README or contents page and look up an earlier decision by subject. Check that a returning assistant can reach the same explanation from the project summary, including any definitions needed to understand it.

## Updating the core

Each project chooses when to update. Check the revision at the top of the local `lode-working.md`. The [changelog](CHANGELOG.md) summarises what changed between revisions. Earlier copies may be unnumbered.

Compare both local files with the proposed pair, even if the revision numbers match. Explain changes that affect how you work together.

If you’re unsure whether a difference reflects a deliberate project-specific change, discuss it with the user before replacing the file. If the core contains local edits, agree which rules to keep in the project’s own instructions.

Once agreed, replace the [two files](#what-to-copy) together and repeat the [file and link checks](#finish-setup). Keep the existing Lode and plans in place.
