# Setup guide review · 22 December 2026

**Completed · 22 December 2026.** We resolved findings 10–13 and 19–23 of the [repository review](review-2026-12-20.md). The [guide](../../../setup.md) now takes new and existing projects through separate opening steps, then brings them together for installation, verification and the report.

## Purpose and scope

Can an agent follow the [setup guide](../../../setup.md) from the [README request](../../../README.md#getting-started) to a usable project? Can an owner who reads only the README and final report tell what changed, what the assistant may maintain and what still needs a decision?

I first traced both perspectives through the working copy at `22a7d30` plus the [agreed change for finding 9](review-2026-12-20.md#decisions) in `setup.md` (Git blob `885a600`). The request points to `main`. For this review I used the local guide, as the README allows. I checked the core, both profiles, earlier trials and the published Revision 1 files.

### Review criteria

- **Audience.** Does each instruction reach the person or agent who can act on it?
- **Workflow.** Is the next step clear for a new project, existing work, an interrupted setup and an update?
- **Judgement and authority.** Which choices has the owner made? Where can work continue while a decision is open?
- **Proportionality.** How much investigation and documentation does this project need?
- **Completion.** What evidence supports the report, and what can another person use in a fresh checkout?

## Scenarios examined

These walkthroughs drew on [earlier setup trials](../../verification.md#setup-examples), a Git test and checks in memory. We did not run fresh assistant sessions or use the revised guide to set up a real project.

| Starting point | What to look for |
| --- | --- |
| Empty folder, with and without a stated purpose | With a brief, the assistant can write a useful summary. Without one, it may need to ask what the user wants to achieve. |
| Manuscript beside unrelated files outside Git | The owner knows which material belongs together. The agent needs that boundary before creating a repository. |
| Existing project with a handover, signed plans and a related private archive | A handover can become the summary. The plans can remain evidence. Permission to consult the archive says little about what can be published. |
| Large software library, packaged README, no next task | Can a reader check a substantive claim without opening a proposal? Can someone reading the package find the evidence? |
| Interrupted setup with both shared files but no summary | Matching files settle the copy check while the project still lacks a working entry point. |
| Working installation with local rules and a link to an older core heading | Can the agent update the pair, preserve the rules and identify what will break? |
| Work in progress, with only some new files selected for commit | The owner and a colleague may get different answers to the same handover question. |

## Decisions

[Earlier decisions](review-2026-12-20.md#decisions) cover control of existing records, early warnings, uncommitted work and the fresh-session question. The findings below follow the order in which we discussed them.

### 19. Who chooses which records the assistant maintains?

**Implemented · 22 December.** [Getting started](../../../README.md#getting-started) makes the owner’s role explicit. [Setup](../../../setup.md#existing-project) calls for a conversation about location, upkeep and existing procedures. Existing records remain references by default. The [owner’s decision or delegation](../../design-decisions.md#who-chooses-what-the-assistant-maintains) determines which records the assistant may move or maintain. This lets the owner assign responsibility for one document without handing over a whole folder.

### 10. Choosing a setup route

**Implemented · 22 December.** [Getting started](../../../README.md#getting-started) now tells users to open their project folder. The assistant can initialise Git for both [new](../../../setup.md#new-project) and [existing](../../../setup.md#existing-project) projects. The [work already present](../../design-decisions.md#why-git-and-markdown) determines which route applies. We kept the guidance brief and left unusual cases such as interrupted installations to the assistant’s judgement.

### 11. The cost of initial investigation

**Implemented · 22 December.** [What to expect](../../../README.md#what-to-expect) explains the choice. After a [preliminary look](../../../setup.md#existing-project), the assistant recommends an approach and agrees the scope with the owner unless already specified. A brief overview can support a [proposed plan](../../../setup.md#build-the-initial-lode) for later sessions. The [trials](../../design-decisions.md#why-investigate-during-setup-and-stop-at-a-report) gave us no basis for prescribing a fixed depth. The report identifies important gaps.

### 12. Sharing the result

**Implemented · 22 December.** [Verification](../../../setup.md#verify-the-setup) includes checking that the Lode works without scratch files. The [setup report](../../../setup.md#report-to-the-user) identifies files to commit together. Setup can finish [before the first commit](../../design-decisions.md#why-leave-changes-uncommitted), so we left staging optional and dropped the proposal to check staged or committed snapshots during setup.

**Earlier Git test.** In a disposable repository all five links in the sample instructions and monthly summary worked with placeholder query and test files. Before staging, the index described the original tree. Selecting just the changed root files left the README and agent links pointing to an absent `memory/summary.md`. Selecting the summary too completed the tree. This established file inclusion only.

### 20. Who checks the handover?

**Implemented · 22 December.** [Report to the user](../../../setup.md#report-to-the-user) tells the agent [which question to suggest](../../design-decisions.md#why-suggest-a-question-in-the-setup-report). We kept the question from finding 9 for work in progress and added the [Redzen question](redzen-field-trial.md#fresh-session-comparison) for existing projects with no work to resume. New projects with little to review get neither. [Verification](../../verification.md#check-the-handover) covers evidence, conflicting records and [finding an earlier decision](../../verification.md#finding-an-earlier-decision).

### 21. Links into the installed core

**Closed · 22 December.** We kept the [link test](../../verification.md#links-across-core-revisions) in the maintainer notes. The existing guidance implies the check, and only a sample link broke. A separate instruction in the setup guide would add little.

### 13. Identifying an installation

**Closed · 22 December.** We kept one [revision number](../../verification.md#publishing-a-revision) for the core and licence. Projects keep their own rules in `AGENTS.md`, and [updates](../../../setup.md#updating-the-core) already require comparing both files even when the numbers match. To reproduce a trial, we also need to know which guide and profiles we used. We clarified [what maintainers record](../../verification.md#record-trial-versions) and left the setup guide unchanged.

### 22. Where readers find the summary

**Implemented · 22 December.** We required a working summary link wherever the README appeared. We removed the packaging exception because the [Redzen example](../../design-decisions.md#why-link-to-the-lode-from-the-readme) illustrates a choice for individual projects.

**Redzen follow-up · 22 December.** At `edd7e19` the repository README and the copy in the local Release package matched. Both include installation steps, three runnable examples and one line pointing to the summary in the source checkout. [NuGet.org](https://www.nuget.org/packages/Redzen) still showed the earlier catalogue for 16.0.0.

**Revised · 23 December.** The [independent review](review-2026-12-22.md#10-a-readme-with-several-audiences) found that the link requirement ruled out Redzen’s own solution. [Finish setup](../../../setup.md#finish-setup) and [What to expect](../../../README.md#what-to-expect) now prefer a link and allow a source path.

### 23. Order and length

**Implemented · 22 December.** An assistant following the original links could miss customisation and the check for scratch files. Reading straight through, it encountered the instruction to copy before the instruction to compare. We found no recorded overwrite.

The [two routes](../../design-decisions.md#why-two-routes-through-setup) now meet at [installation](../../../setup.md#install-the-shared-files). The comparison precedes copying. [Verification](../../../setup.md#verify-the-setup) and [reporting](../../../setup.md#report-to-the-user) have separate headings. Only the existing project route covers investigation and proposals. The [monthly report](../../../setup.md#monthly-report-example), [map split](../../../setup.md#from-one-file-to-several) and [scratch directory](../../../setup.md#scratch-space) are available by link.

**Checks.** The guide went from 1,826 words at the start of the review to 1,792 at `16cc98f` and 1,577 after reorganisation, counting whitespace-separated words including examples. Both sample `AGENTS.md` blocks and the monthly summary were unchanged.

We traced the links for an empty project and a project with an existing handover. In an in-memory example, comparing the files exposed a local edit despite a matching revision number. We simulated the owner agreeing to move that rule to `AGENTS.md` and checked that the existing instructions, handover and project licence survived. A separate check caught a link to a missing scratch file. The [monthly report](../../../setup.md#monthly-report-example) still allows setup to finish while the intended counting rule remains open. [First-time adoption](../field-trials.md#first-time-adoption) remains untested.
