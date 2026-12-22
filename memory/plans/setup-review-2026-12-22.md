# Setup guide review · 22 December 2026

**Paused · 22 December.** We closed [finding 22](#22-where-readers-find-the-summary) by simplifying the README link check.

**Next discussion.** [Finding 23](#23-order-and-length) asks how to organise the setup steps and keep the guide concise.

This is a sub-plan of the [repository review](review-2026-12-20.md#discussion-order). Findings 10–13 moved here. The review added findings 19–23. [Decisions so far](#decisions-and-next-steps) cover findings 10–13 and 19–22. One question remains.

## Purpose and scope

Can an agent follow the [setup guide](../../setup.md) from the [README request](../../README.md#getting-started) to a usable project? Can an owner who reads only the README and final report tell what changed, what the assistant may maintain and what still needs a decision?

I traced both perspectives through the working copy at `22a7d30` plus the [agreed change for finding 9](review-2026-12-20.md#decisions-so-far) in `setup.md` (Git blob `885a600`). The request points to `main`. For this review I used the local guide, as the README allows. I checked the core, both profiles, earlier trials and the published Revision 1 files.

### Review criteria

- **Audience.** Does each instruction reach the person or agent who can act on it?
- **Workflow.** Is the next step clear for a new project, existing work, an interrupted setup and an update?
- **Judgement and authority.** Which choices has the owner made? Where can work continue while a decision is open?
- **Proportionality.** How much investigation and documentation does this project need?
- **Completion.** What evidence supports the report, and what can another person use in a fresh checkout?

## Discussion order

Discuss [which instructions belong on the main path](#23-order-and-length), then return to [findings 16 and 18](review-2026-12-20.md#discussion-order) in the repository review.

## Scenarios examined

These are walkthroughs of the instructions. The findings distinguish [earlier setup trials](../verification.md#setup-examples), a previous Git test and a new in-memory link check. No fresh agents, live downloads or installations were used for this review.

| Starting point | What to look for |
| --- | --- |
| Empty folder, with and without a stated purpose | With a brief, the three new-project steps can produce a useful summary. The bare request leaves the purpose unknown. |
| Manuscript beside unrelated files outside Git | The owner knows which material belongs together. The agent needs that boundary before creating a repository. |
| Existing project with a handover, signed plans and a related private archive | A handover can become the summary. The plans can remain evidence. Permission to consult the archive says little about what can be published. |
| Large software library, packaged README, no next task | Can a reader check a substantive claim without opening a proposal? Can someone reading the package find the evidence? |
| Interrupted setup with both shared files but no summary | Matching files settle the copy check while the project still lacks a working entry point. |
| Working installation with local rules and a link to an older core heading | Can the agent update the pair, preserve the rules and identify what will break? |
| Work in progress, with only some new files selected for commit | The owner and a colleague may get different answers to the same handover question. |

## 23. Order and length

At the start of the review the guide had about 1,826 words including examples. [Finish setup](../../setup.md#finish-setup) accounted for 366 and served several purposes. An agent following the opening links directly to a route and then to the finish can miss [customisation](../../setup.md#what-to-customise) and the check for dependencies on [scratch files](../../setup.md#scratch-space). An agent reading straight through meets the instruction to [copy both files](../../setup.md#what-to-copy) before the instruction to compare an existing copy. There is no recorded overwrite.

**Recommendation.** Use the opening to choose a route. Make the copy table a reference and put the comparison before the first instruction to write. Group shared completion steps by what to verify, what to tell the owner and where to stop. [Build the initial Lode](../../setup.md#build-the-initial-lode) already covers recording findings, so the final check can simply ask whether readers can find them without the proposals. Keep occasional tasks such as [splitting the map](../../setup.md#from-one-file-to-several) available by link. Try following just the indicated route for an empty folder and for an existing project with local changes.

## Decisions and next steps

**Agreed.** Review the guide separately from implementation. [Earlier decisions](review-2026-12-20.md#decisions-so-far) cover the owner’s control of existing records, early warnings, protection of uncommitted work and the fresh-session question.

**Pending.** Discuss [finding 23](#23-order-and-length) before editing guidance. Record the outcome and reason here, preserve lasting decisions in the [maintainer Lode](../summary.md#map) and verify agreed changes against the relevant scenarios. Include the two sample layouts and the [monthly report](../../setup.md#build-the-initial-lode), where setup can finish with a disagreement still open.

### 19. Who chooses which records the assistant maintains?

**Implemented · 22 December.** [Getting started](../../README.md#getting-started) makes the owner’s role explicit. [Setup](../../setup.md#existing-project) calls for a conversation about location, upkeep and existing procedures. Existing records remain references by default. The [owner’s decision or delegation](../design-decisions.md#who-chooses-what-the-assistant-maintains) determines which records the assistant may move or maintain. This lets the owner assign responsibility for one document without handing over a whole folder.

### 10. Choosing a setup route

**Implemented · 22 December.** [Getting started](../../README.md#getting-started) now tells users to open their project folder. The assistant can initialise Git for both [new](../../setup.md#new-project) and [existing](../../setup.md#existing-project) projects. The [work already present](../design-decisions.md#why-git-and-markdown) determines which route applies. We kept the guidance brief and left unusual cases such as interrupted installations to the assistant’s judgement.

### 11. The cost of initial investigation

**Implemented · 22 December.** [What to expect](../../README.md#what-to-expect) explains the choice. After a [preliminary look](../../setup.md#existing-project), the assistant recommends an approach and agrees the scope with the owner unless already specified. A brief overview can support a [proposed plan](../../setup.md#finish-setup) for later sessions. The [trials](../design-decisions.md#why-investigate-during-setup-and-stop-at-a-report) gave us no basis for prescribing a fixed depth. The report identifies important gaps.

### 12. Sharing the result

**Implemented · 22 December.** [Scratch space](../../setup.md#scratch-space) asks the assistant to check that the Lode works without scratch files. The [setup report](../../setup.md#finish-setup) identifies files to commit together. Setup can finish [before the first commit](../design-decisions.md#why-leave-changes-uncommitted), so we left staging optional and dropped the proposal to check staged or committed snapshots during setup.

**Earlier Git test.** In a disposable repository all five links in the sample instructions and monthly summary worked with placeholder query and test files. Before staging, the index described the original tree. Selecting just the changed root files left the README and agent links pointing to an absent `memory/summary.md`. Selecting the summary too completed the tree. This established file inclusion only.

### 20. Who checks the handover?

**Implemented · 22 December.** [Finish setup](../../setup.md#finish-setup) now tells the agent [which question to suggest](../design-decisions.md#why-suggest-a-question-in-the-setup-report). We kept the question from finding 9 for work in progress and added the [Redzen question](archive/redzen-field-trial.md#fresh-session-comparison) for existing projects with no work to resume. New projects with little to review get neither. [Verification](../verification.md#check-the-handover) covers evidence and conflicting records. [Field trials](field-trials.md#finding-an-earlier-decision) test whether readers can still find earlier decisions.

### 21. Links into the installed core

**Closed · 22 December.** We kept the [link test](../verification.md#links-across-core-revisions) in the maintainer notes. The existing guidance implies the check, and only a sample link broke. A separate instruction in the setup guide would add little.

### 13. Identifying an installation

**Closed · 22 December.** We kept one [revision number](../verification.md#publishing-a-revision) for the core and licence. Projects keep their own rules in `AGENTS.md`, and [updates](../../setup.md#updating-the-core) already require comparing both files even when the numbers match. To reproduce a trial, we also need to know which guide and profiles we used. We clarified [what maintainers record](../verification.md#record-trial-versions) and left the setup guide unchanged.

### 22. Where readers find the summary

**Implemented · 22 December.** [Finish setup](../../setup.md#finish-setup) now asks the assistant to check that the summary link works wherever the README appears. This matches [What to expect](../../README.md#what-to-expect). We removed the packaging exception because the [Redzen example](../design-decisions.md#why-link-to-the-lode-from-the-readme) illustrates a choice for individual projects.

**Redzen follow-up · 22 December.** At `edd7e19` the repository README and the copy in the local Release package matched. Both include installation steps, three runnable examples and one line pointing to the summary in the source checkout. [NuGet.org](https://www.nuget.org/packages/Redzen) still showed the earlier catalogue for 16.0.0.
