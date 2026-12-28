# Set up a project

Before making changes, read the [shared instructions](lode-working.md) (the **core**) and the project’s own `AGENTS.md`, if present. [Protect uncommitted work](lode-working.md#protect-uncommitted-work).

Choose the route that fits the work.

- **[Already using Lode Working](#updating-the-core)** — compare the files before updating.
- **[New project](#new-project)** — start with the user’s goals.
- **[Existing project](#existing-project)** — investigate the work already there, even if the Git repository is new.

For a first installation, confirm the project boundaries if unclear. Keep the Lode alongside the work in Git. Initialise a repository at the project root if needed. Use [scratch space](#scratch-space) only when needed.

If the user identifies related repositories, check their `AGENTS.md`, README and other entry points. Respect access and editing limits. Consult and link to relevant sources within scope. Raise concerns about sharing sensitive material across audiences before recording it.

## New project

1. Ask about the purpose if unclear. Describe the project briefly in its README.
2. Start `memory/summary.md` with the purpose, known constraints and first agreed action, if any. Omit empty sections and folders.
3. [Install the shared files](#install-the-shared-files).

## Existing project

Survey the work, decisions, plans and sources. Preserve existing instructions and links. Unless the user has set the scope, recommend an approach and agree how far to investigate. An overview may be enough to plan a deeper investigation.

**Treat existing records as references by default.** Ask which records you should maintain, where to keep them and how to follow existing review procedures. Explain your authority to [revise, move or remove material](lode-working.md#authority-within-the-lode) and [archive or delete closed plans](lode-working.md#close-plans). Move records or take on their upkeep only with the user’s agreement or explicit delegation.

An existing handover can serve as the summary. Otherwise use `memory/summary.md` or a suitable project location. Link to any contents page, glossary or plans you reuse. [Split the summary](#from-one-file-to-several) if it becomes hard to scan.

### Build the initial Lode

Work within scope, even if nobody plans further work. Prioritise areas where mistakes or rediscovery would be costly. Ask about gaps that affect setup.

1. **Explore the main areas.** Read the relevant documentation and examine a representative sample. For example, trace a feature through its implementation and tests or a conclusion back to its sources.
2. **Explain how the parts fit together.** Summarise the purpose, current state, work in progress and agreed next steps. Define key terms, link to details and identify unexplored areas.
3. **Record findings, constraints and decisions.** Give evidence and distinguish known reasons from inferences. Link to good explanations. Add an entry where readers would otherwise have to piece together several sources.

Flag urgent findings immediately and explain the consequences. [Record conflicting accounts](lode-working.md#discuss-discrepancies-before-acting) and continue independent work. For example, if instructions disagree about the summary’s location, clarify that with the user before moving it. A dispute over [which requests a report should count](#monthly-report-example) can remain open after setup.

If further investigation would help or findings are significant or complex, you may [draft a plan](lode-working.md#working-with-plans) without asking. Link to the findings, highlight serious risks and explain priorities. Mark each draft **Proposed** in both the plan and the summary.

Continue to [installation](#install-the-shared-files).

## Install the shared files

### What to copy

Take both files from the same revision of this repository. Put them in the project root or the project’s usual location for agent guidance.

| Source | Name in the project |
| --- | --- |
| [Shared instructions](lode-working.md) | `lode-working.md` |
| [Licence and attribution](LICENSE) | `lode-working.LICENSE` |

Before copying either file, [compare any existing copies](#updating-the-core) and preserve deliberate local rules. Copy both files unchanged. Keep the project’s own licence intact. Include the Lode Working licence and attribution with any substantial excerpts you copy elsewhere.

### What to customise

Create or update the project’s root `AGENTS.md`. This repository’s own `AGENTS.md` is for maintainers. If the project paraphrases the core, compare the two and discuss discrepancies before removing duplication or changing a rule.

Record local conventions, agreed responsibilities for existing records, exceptions and explicit delegations in `AGENTS.md`. Draw on the [software](profiles/software.md) and [research](profiles/research.md) profiles for local rules, such as which tests to run or where to cite sources. Leave the profiles here and the core unchanged.

Link to the installed core and summary. State that local rules take precedence. With the default paths, use these lines.

```markdown
At the start of each session, read and follow [Lode Working](lode-working.md).
Then read the [project summary](memory/summary.md).
Local rules in this file take precedence.
```

If the core and an existing handover are in `docs/`, use `[Lode Working](docs/lode-working.md)` and `[current handover](docs/handover.md)` instead.

## Finish setup

Explain in the README what the summary covers and where to find it. Prefer a link. If the README also appears in a package without the Lode, give the path in the source repository.

### Verify the setup

- Compare both installed files with their originals, allowing only LF/CRLF differences.
- Check that readers can find the summary wherever the README appears. From the project’s `AGENTS.md`, follow local links to the core and summary, then to findings and plans.
- Check that readers can resume work and verify findings without scratch files. Findings should make sense even if readers skip every proposal.
- Check that the README, `AGENTS.md`, core, licence, Lode and plans are tracked or visible as untracked files in Git. Look for ignored files a fresh checkout would need.

[Leave changes uncommitted](lode-working.md#protect-uncommitted-work) unless the user requested or explicitly delegated a commit. Staging is optional.

### Report to the user

Assume the user may read only this report. **Lead with any serious risks**, even if raised earlier. Explain what could go wrong, when and what precautions the evidence supports. If adding a [warning](lode-working.md#keep-the-lode-current-as-you-work) to existing instructions needs agreement, recommend a location and leave those instructions unchanged.

Briefly describe what you investigated, what you found, why it matters and any gaps. Link to evidence and proposals. Say what you changed, staged or committed, what you verified and what remains uncertain. Identify files to commit together.

Suggest one question for a fresh session. Skip this for a new project with little to review.

- For work in progress, suggest “Where were we up to?”
- Otherwise, suggest “What is this project for, how do its main parts fit together, and where can I check an important decision or finding?”

Stop after the report, even for urgent findings. Leave the user to initiate discussion, investigation or fixes separately. Don’t ask the user to review or approve proposals during setup.

## Updating the core

Each project chooses when to update. Check the number and date at the top of the installed `lode-working.md` and read the [changelog](CHANGELOG.md). Earlier copies may be unnumbered.

1. Compare both local files with the [proposed pair](#what-to-copy), even if the numbers match. Explain the effect on your work together, taking local rules into account.
2. Discuss any differences that might be deliberate local edits. Agree which rules to keep in the project’s own instructions before replacing the files.
3. Once agreed, replace both files together. Keep the Lode and plans in place. Repeat the [file and link checks](#verify-the-setup). Check links to the updated files **from elsewhere in the project**. Repair links to renamed or removed headings.

## Examples and reference

### Monthly report example

A short `memory/summary.md` can connect the [monthly report’s purpose](lode-working.md#explain-the-topic) to a query and a test.

```markdown
The monthly report measures incoming demand for support. Count each
request once, in the month it was first opened.

## Map

- The [query](../reports/demand.sql) groups requests by opening date.
- The [test](../tests/test_demand.py) checks that a request opened
  in March and reopened in April counts only in March.

## Terminology

Incoming demand counts new requests. Workload also includes work on
requests from earlier months.
```

If an older handbook says reopened requests count again, attribute the rule above to the query. Link to the handbook and explain that its rule also counts the request in April. You can finish setup while the intended rule remains open.

### From one file to several

The [railway history](profiles/research.md#writing-a-railway-history) shows how to resume from a summary. The [billing service](profiles/software.md#maintaining-an-energy-billing-service) uses a separate plan.

Follow the [core’s layout guidance](lode-working.md#organise-the-lode-as-it-grows). For example, move a long map to `memory/map.md` and add `[Map](map.md)` to `memory/summary.md`. Check links in the map and update links to the old section. The README and `AGENTS.md` can still point to the summary.

### Scratch space

Keep [disposable files](lode-working.md#decide-what-to-keep) outside the Lode. For a new `tmp/` at the project root, add `/tmp/` to the root `.gitignore` so Git still sees directories named `tmp/` elsewhere.
