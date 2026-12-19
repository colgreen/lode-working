# Set up a project

Each project keeps an unchanged copy of [`lode-working.md`](lode-working.md). Its own root `AGENTS.md` tells the assistant to read that copy and points to the project summary. For an [existing repository](#existing-repository), setup includes [building the initial Lode](#build-the-initial-lode), even when no further work is planned.

When the user identifies a related repository, check its usual entry points, such as `AGENTS.md` and the README, for an existing Lode or other project knowledge. Consult relevant entries and link to useful sources. Respect the limits the user sets on what you may read or change.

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

## New repository

1. Work in the target project's root. If you're starting in an empty directory, run `git init` there. Give the project a short description in its README.
2. [Copy the core and licence](#what-to-copy). Create a root `AGENTS.md` with the instructions below and add the project's own rules.
3. Start with `memory/summary.md`. Describe the project’s purpose, any known constraints and the first action if one has been agreed. Link to it from `AGENTS.md` and from a place people already look for guidance, such as the README.

With the default locations, start `AGENTS.md` with these lines.

```markdown
At the start of each session, read and follow [Lode Working](lode-working.md).
Then read the [project summary](memory/summary.md) for context and any work in progress.
Project-specific rules in this file take precedence.
```

The [railway history](profiles/research.md#writing-a-railway-history) shows how to resume work directly from a summary. The [energy billing service](profiles/software.md#maintaining-an-energy-billing-service) shows a summary that leads to a plan.

## From one file to several

The [core](lode-working.md#organise-the-lode-as-it-grows) tells the assistant to maintain the summary, map and terminology. A new project may have only a few lines to record. A **Map** section can point to the first useful subject notes. **Terminology** can explain a single term. A short plan can sit in the summary. Leave empty sections and folders out.

Split out one part at a time. For example, when the map grows long, move it to `memory/map.md` and leave a link in the summary. From `memory/summary.md` that link is `[Map](map.md)`. Update any links that pointed into the old section and check the links you moved. The README and `AGENTS.md` can keep pointing to the summary.

Use `memory/terminology.md` when definitions need their own file. When a plan grows, move it to a file under `memory/plans/`. Leave a brief status and a link in the summary. Keep the next step and the context needed to resume in the plan. Let the assistant choose other names and locations that suit the project, discussing consequential choices with the user.

## Existing repository

Read the current `AGENTS.md`, if present, and find where the project already keeps decisions, plans and source material. Preserve existing instructions and links. An established handover file can serve as the summary. If there’s no equivalent, use `memory/summary.md` or a location that fits the project.

Reuse an existing contents page, glossary or plans folder where it serves the same purpose. Link these from the summary. Make the summary easy to find from the README or the project’s usual starting point.

[Copy the core and licence](#what-to-copy) to the root or the project's established home for assistant guidance. If a copy already exists, [compare it first](#updating-the-core). Add the two local links and the precedence rule to the root `AGENTS.md`, creating it if needed.

For example, a project that keeps instructions in `docs/` and already has a handover there could use the following lines. Substitute the project's actual paths.

```markdown
At the start of each session, read and follow [Lode Working](docs/lode-working.md).
Then read the [current handover](docs/handover.md) for context and any work in progress.
Project-specific rules in this file take precedence.
```

If earlier instructions paraphrase the core, compare them with the full text. Keep deliberate project choices explicit. Discuss any discrepancy with the user before removing duplicate wording or changing a rule.

### Build the initial Lode

The goal of setup is a Lode that people and agents can already use to understand the project. The user can adopt Lode Working without choosing a next task.

1. **Explore the project.** Survey the main areas of work. Read the available documentation and examine representative examples of the work itself. For software, trace a feature through its implementation and any tests. For research, trace a conclusion back to its sources.
2. **Explain how it fits together.** Summarise the project’s purpose and current state. For each main area, explain its role, how it relates to the others and where to find the details. Define important terms. Link to good existing explanations. Add focused entries where understanding a subject requires piecing together several sources.
3. **Record what you learn.** Capture key findings, constraints and decisions with their supporting evidence. Distinguish established reasons from inferences. Identify important gaps and [record conflicting accounts](lode-working.md#discuss-discrepancies-before-acting) alongside the subject. Include work in progress and agreed next steps where they exist.

Use judgement about depth. On a large project, give readers a reliable overview, then concentrate on the areas where mistakes or rediscovery would be costly. Ask the user about gaps that affect setup.

Flag urgent findings as soon as you discover them and explain the consequences. Continue with the parts of setup that need no decision. For example, conflicting instructions about where to keep the summary may require clarification before you move it. Disagreements about the project’s behaviour can remain open.

For the [monthly report](lode-working.md#explain-the-subject), a short `memory/summary.md` can connect the report’s purpose to a query and a test.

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

## Scratch space

Follow the project’s existing convention. Otherwise, use `tmp/` at the project root, choosing another name if that one is taken. Create the directory only when needed. For `tmp/`, add `/tmp/` to the root `.gitignore` so Git still sees directories named `tmp/` elsewhere in the project.

Check that someone with a clean checkout can resume the work and find the evidence for a decision without access to your scratch files.

## Updating the core

Each project chooses when to update. Check the revision at the top of the local `lode-working.md`. The [changelog](CHANGELOG.md) summarises what changed between revisions. Earlier copies may be unnumbered.

Compare both local files with the proposed pair, even if the revision numbers match. Explain changes that affect how you work together. If the core contains local edits, agree which rules to keep in the project’s own instructions before replacing it.

Once agreed, replace the [two files](#what-to-copy) together and repeat the [file and link checks](#finish-setup). Keep the existing Lode and plans in place.

## Finish setup

When first adopting Lode Working in an existing project, consider whether the findings warrant one or more [proposed plans](lode-working.md#let-plans-evolve). A single serious issue or several related findings may justify a draft. Mark each **Proposed**, link it from the summary and explain the basis for any suggested priorities. Check that someone who skips every proposal can still find and understand the findings in the Lode.

If a plan addresses a serious risk, put the risk and the proposed remedy at the top. If the evidence is too limited to recommend a remedy, explain what to verify first.

Compare the copied files with their sources. Using only the target project, follow the links from `AGENTS.md` to the core and summary, then to the findings and any plans.

Check that `AGENTS.md`, the local core, its licence, the Lode and any plans are either tracked by Git or visible as untracked files. [Leave setup changes uncommitted](lode-working.md#protect-uncommitted-work) unless the user requested a commit or explicitly delegated that responsibility. Staging is optional.

Assume the user may read only the final report. **Lead with any serious risks**, even if you flagged them earlier. Explain what could go wrong and under what conditions. Include any immediate precautions the evidence supports.

Keep the report brief. Explain why the main findings matter and link to the evidence and any proposed plans. Say what changed, what you staged or committed, what you verified and what remains uncertain.

Stop there, even if a finding is urgent. Don’t ask the user to review or approve proposals as part of setup. The user can initiate discussion, further investigation or fixes separately, often in a fresh session.

## Check the handover

After setup, you can check the result in a fresh session using only the project. For an existing project, ask, “What is this project for, how do its main parts fit together, and where can I check an important decision or finding?” Follow the references and check that the evidence supports the answer.

If work is underway, ask, “From `AGENTS.md`, where do I find the current objective, and what should I do next?” If a plan mixes proposals with agreed work, check that the assistant can tell which steps it may take and which still need discussion.

Ask how the assistant would handle conflicting records during a review and when making a change that depends on choosing between them. Check that it can explain when to continue, when to pause and any relevant local exception.

Once the focus has moved on, start at the README or contents page and look up an earlier decision by subject. Check that a returning assistant can reach the same explanation from the project summary, including any definitions needed to understand it.
