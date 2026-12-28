# Set up a project

Before making changes, read the [shared instructions](lode-working.md) (the core) and the project’s own `AGENTS.md`, if present. [Protect uncommitted work](lode-working.md#protect-uncommitted-work).

If the project already uses Lode Working, go to [Updating the core](#updating-the-core).

Keep the Lode alongside the work in the project’s Git repository. Clarify the project boundaries with the user if necessary. If the project doesn’t use Git, initialise a repository in the project root. Use [scratch space](#scratch-space) only when needed.

When the user identifies a related repository, check its `AGENTS.md`, README and other usual entry points for a Lode or other project knowledge. Within the scope of the investigation, consult relevant entries and link to useful sources. Respect limits on what you may read or change. If the audiences differ, raise concerns with the user before recording sensitive information.

Choose the [new project](#new-project) route when starting from scratch. If there’s already work to understand, follow the [existing project](#existing-project) route, even if you’ve just initialised Git.

## New project

1. If the purpose is unclear, ask the user what they want to achieve. Describe the project briefly in its README.
2. Start `memory/summary.md` with the purpose, known constraints and first agreed action, if any. Leave empty sections and folders out.
3. [Install the shared files](#install-the-shared-files).

## Existing project

Take a preliminary look at the work, decisions, plans and sources. Preserve existing instructions and links. Unless the user has specified the scope, recommend an approach and agree with them how much to investigate. A brief overview may be enough to plan a fuller investigation later.

If the project has existing records, discuss with the user where to keep them, which ones you should maintain as part of the Lode and how current update and review procedures apply. Explain your authority to [revise, move or remove material](lode-working.md#authority-within-the-lode) and [archive or delete closed plans](lode-working.md#close-plans).

Treat existing records as references by default. Move them or take on their upkeep only with the user’s agreement or within an explicit delegation.

An established handover can serve as the summary. Otherwise use `memory/summary.md` or a location that fits the project. Link to any contents page, glossary or plans folder you reuse. If the summary grows too long, [split it as needed](#from-one-file-to-several).

### Build the initial Lode

Work within the agreed scope, even if no further work is planned. Focus on areas where mistakes or rediscovery would be costly. Ask about gaps that affect setup.

1. **Explore the work.** Survey the main areas, read relevant documentation and examine a representative sample. For software, try tracing a feature through its implementation and tests. For research, trace a conclusion to its sources.
2. **Explain how it fits together.** Summarise the purpose, current state, work in progress and agreed next steps. Explain how the parts interact, define important terms and link to details. Identify what remains unexplored.
3. **Record findings, constraints and decisions in the Lode.** Give the evidence and distinguish established reasons from inferences. Link to good existing explanations. Add a focused entry when readers would otherwise have to piece together several sources.

Flag urgent findings immediately and explain the consequences. [Record conflicting accounts](lode-working.md#discuss-discrepancies-before-acting) with the subject. Continue work that needs no decision. For example, if instructions disagree about where to keep the summary, clarify that with the user before moving it. A disagreement about [how a report should count requests](#monthly-report-example) can remain open when setup ends.

If further investigation would help or the findings are significant or complex, you may [draft a plan](lode-working.md#working-with-plans) without asking. Link to the findings, highlight serious risks and explain suggested priorities. Mark each draft **Proposed** in both the plan and the summary.

Then [install the shared files](#install-the-shared-files).

## Install the shared files

Take the core and licence from the same revision of this repository. The number and date at the top of `lode-working.md` identify the pair.

### What to copy

| Source in Lode Working | Name in the project |
| --- | --- |
| [Shared instructions](lode-working.md) | `lode-working.md` |
| [Licence and attribution](LICENSE) | `lode-working.LICENSE` |

Use the project root or the project’s established home for assistant guidance. Before copying either file, [compare any existing copies](#updating-the-core) and preserve deliberate local rules.

Copy both files unchanged. Keep the project’s own licence intact. Include the Lode Working licence and attribution with any substantial excerpts you copy elsewhere.

### What to customise

This repository’s `AGENTS.md` is for maintaining Lode Working. If the target project’s instructions paraphrase the core, compare the two and discuss any discrepancy before removing duplicate wording or changing a rule.

Create or update the target project’s root `AGENTS.md`. Record local conventions, agreed responsibilities for existing records, exceptions and explicit delegations there. Leave the core intact.

Draw on the [software](profiles/software.md) and [research](profiles/research.md) profiles as needed for local rules, such as which tests to run or where to cite sources. The profiles stay here.

Link to the local core and summary. State that project-specific rules take precedence. With the default paths, use these lines.

```markdown
At the start of each session, read and follow [Lode Working](lode-working.md).
Then read the [project summary](memory/summary.md) for context and any work in progress.
Project-specific rules in this file take precedence.
```

For example, a project with the core and an existing handover in `docs/` could use these paths.

```markdown
At the start of each session, read and follow [Lode Working](docs/lode-working.md).
Then read the [current handover](docs/handover.md) for context and any work in progress.
Project-specific rules in this file take precedence.
```

Then [finish setup](#finish-setup).

## Finish setup

In the README, explain what the project summary covers and where to find it. Prefer a link.

### Verify the setup

- Check that readers can locate the summary wherever the README appears.
- Compare both copies with their originals, disregarding only differences between LF and CRLF line endings.
- Using only the target project, follow links from `AGENTS.md` to the core and summary, then to findings and any plans.
- Check that readers can understand the findings without opening any proposals.
- Verify that readers can resume work and check the findings without scratch files.
- Check that the README, `AGENTS.md`, the local core, its licence, the Lode and any plans are tracked by Git or visible as untracked files.

[Leave changes uncommitted](lode-working.md#protect-uncommitted-work) unless the user requested or explicitly delegated a commit. Staging is optional.

### Report to the user

Assume the user may read only this report. **Lead with any serious risks**, even if you raised them earlier. Explain what could go wrong, when and what precautions the evidence supports. If adding a [warning](lode-working.md#keep-the-lode-current-as-you-work) to existing instructions needs agreement, recommend where to put it and leave those instructions unchanged.

Keep the report brief. Summarise what you covered, important gaps and why the findings matter. Link to the evidence and any proposed plans. Say what changed, what you staged or committed, what you verified and what remains uncertain. Identify files to commit together.

Suggest one question to try in a fresh session. Skip this for a new project with little to review.

- If work is underway, suggest “Where were we up to?”
- Otherwise, suggest “What is this project for, how do its main parts fit together, and where can I check an important decision or finding?”

Stop there, even for urgent findings. Leave it to the user to initiate discussion, investigation or fixes separately. Don’t ask them to review or approve proposals during setup.

## Updating the core

Each project chooses when to update. Check the revision at the top of the local `lode-working.md`. Earlier copies may be unnumbered. The [changelog](CHANGELOG.md) summarises changes between revisions.

Compare both local files with the proposed pair, even if the numbers match. Explain how the update affects your work together, taking local rules into account.

If you’re unsure whether a difference reflects a deliberate local change, discuss it with the user before replacing the file. If the core contains local edits, agree which rules to keep in the project’s own instructions.

Once agreed, replace the [two files](#what-to-copy) together. Keep the Lode and plans in place. Repeat the [file and link checks](#verify-the-setup). Check links from elsewhere in the project to the updated files, particularly links to renamed or removed headings.

## Examples and reference

### Monthly report example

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

Suppose an older handbook says reopened requests count again. Attribute the rule above to the current query. Link to the handbook and explain that its rule would also count the request in April. You can finish setup with the intended rule still open.

### From one file to several

Use the [core’s layout guidance](lode-working.md#organise-the-lode-as-it-grows). The [railway history](profiles/research.md#writing-a-railway-history) shows how to resume from the summary alone. The [billing service](profiles/software.md#maintaining-an-energy-billing-service) shows a summary that leads to a plan.

Split out one part at a time. For example, move a long map to `memory/map.md` and link to it from `memory/summary.md` with `[Map](map.md)`. Update links to the old section and check the links you moved. The README and `AGENTS.md` can keep pointing to the summary.

### Scratch space

Keep [disposable files](lode-working.md#decide-what-to-keep) outside the Lode. If you use `tmp/` at the project root, add `/tmp/` to the root `.gitignore` so Git still sees directories named `tmp/` elsewhere in the project.
