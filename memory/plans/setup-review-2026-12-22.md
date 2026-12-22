# Setup guide review · 22 December 2026

**Ready for discussion.** Start with [finding 19](#19-who-chooses-which-records-the-assistant-maintains). An assistant could treat signed records as plans it may eventually remove. The proposed safeguard is to use them as references until the owner’s choice is clear.

This is a sub-plan of the [repository review](review-2026-12-20.md#discussion-order). Findings 10–13 moved here. Findings 19–23 are new. The walkthroughs are complete. All recommendations below are open for discussion.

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

| Priority | Decision |
| --- | --- |
| High | [19. When can the assistant take over existing records?](#19-who-chooses-which-records-the-assistant-maintains) |
| Medium | [10. Which setup route applies?](#10-choosing-a-setup-route) |
| Medium | [11. How much investigation is enough?](#11-the-cost-of-initial-investigation) |
| Medium | [12. What can a colleague check out?](#12-sharing-the-result) |
| Medium | [20. Who should run the remaining handover checks?](#20-who-checks-the-handover) |
| Medium | [21. Which links need checking after an update?](#21-links-into-the-installed-core) |
| Lower | [13. What identifies an installation?](#13-identifying-an-installation) |
| Lower | [22. What can we promise readers of a packaged README?](#22-where-readers-find-the-summary) |
| Lower | [23. Which instructions belong on the main path?](#23-order-and-length) |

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

## 19. Who chooses which records the assistant maintains?

[Getting started](../../README.md#getting-started) gives the owner the choice. [Existing repository](../../setup.md#existing-repository) requires an explanation before incorporating records and says to record exceptions. The [core](../../lode-working.md#explore-consequential-choices-before-acting) expects the user to decide or delegate consequential choices. Could an agent read the setup step alone, explain its proposal and immediately adopt a whole plans folder? A later assistant could then apply [plan closure](../../lode-working.md#close-plans) to signed records. This is a possible reading. We saw no such loss in the trials.

**Recommendation.** Make the [owner’s choice](../design-decisions.md#who-chooses-what-the-assistant-maintains) explicit at the point of reuse. Honour an existing decision or delegation. Where the scope is unclear, ask which records the assistant may maintain. Use those records only as references in the meantime. Continue the investigation and write new entries. Can the owner authorise upkeep of a handover while signed plans stay outside the Lode?

## 10. Choosing a setup route

[Getting started](../../README.md#getting-started) invites a description of a new project, but the copyable request alone gives no purpose for the [summary](../../setup.md#new-repository). A manuscript outside Git fits neither starting point. An interrupted installation with just the shared files could be mistaken for an [update](../../setup.md#updating-the-core), which assumes a Lode already exists.

**Recommendation.** Choose a route from the work present, the Git boundary and whether the project instructions lead to a usable Lode. Ask for a missing purpose before writing one. Establish which files belong together before initialising Git around existing work. Preserve a partial installation, compare existing copies and finish the missing steps. Try each case with unrelated files or local instructions present.

## 11. The cost of initial investigation

[Build the initial Lode](../../setup.md#build-the-initial-lode) asks for broad reading before giving advice about depth. [Redzen](archive/redzen-field-trial.md#second-setup) grew from about 2,600 to 4,800 words outside plans across two useful setups. The second found additional risks but said little about the limits of its investigation. A substantial [second cartpole investigation](../verification.md#cartpole-physics-setup) still missed reasoning found in the first. Length alone tells us little about coverage.

**Recommendation.** Give the depth guidance before exploration. Once a reader can explain the main parts and check an important claim, concentrate on costly mistakes and significant gaps. Reuse good explanations and offer a narrower scope when much work remains. Summarise sampling and omissions in the report and keep material limits beside the claims. Can a reader tell what the investigation added and what remains unchecked?

## 12. Sharing the result

[Scratch space](../../setup.md#scratch-space) asks whether someone can resume from a clean checkout. [Finish setup](../../setup.md#finish-setup) permits untracked files and leaves committing to the user. A first setup may have no commit at all. Even a tracked summary can point to an untracked entry.

**Earlier Git test.** In a disposable repository all five links in the sample instructions and monthly summary worked with placeholder query and test files. Before staging, the index described the original tree. Selecting just the changed root files left the README and agent links pointing to an absent `memory/summary.md`. Selecting the summary too completed the tree. This established file inclusion only.

**Recommendation.** Keep staging optional and preserve the user’s selections. First check that the local files work without scratch material. Check the selected or committed snapshot when available. Say which was checked and identify files to review and share together. Can the owner tell whether a colleague could use that checkout today?

## 20. Who checks the handover?

The [setup agent](../design-decisions.md#repository-documents-and-audiences) stops after its report. [Check the handover](../../setup.md#check-the-handover) then addresses a reader who can start a new session, challenge an answer and revisit an older decision later. The guide switches back to the agent for updates. The [Redzen comparison](archive/redzen-field-trial.md#fresh-session-comparison) shows the project question has value. A user who reads only the report may never see it, especially when there is no work to resume.

**Recommendation.** Keep the [agreed report suggestion](../verification.md#resuming-the-repository-review) for work in progress. For projects without a next task, consider offering the project question instead. Keep one suggestion per report at most. Move the longer checks on conflicts and later retrieval to the [field trials](field-trials.md#resuming-work), retaining a destination for the [release checks](../verification.md#before-publishing-a-revision). An alternative is to label the whole section as optional reading for users and link to it from the README. Which checks will adopters actually use?

## 21. Links into the installed core

[Updating the core](../../setup.md#updating-the-core) sends the agent back to the file and link checks. Those trace the path from `AGENTS.md` to the core and summary, then on to findings and plans. They do not explicitly cover links from other project documents into sections of the replaced core.

**Observed.** Three Revision 1 headings have changed. In [both sample layouts](../verification.md#links-across-core-revisions), the two startup links still resolved after substituting the candidate core. A sample link from the summary to the former plans heading failed. This demonstrates a possible migration problem. We have no evidence that an adopting project uses that link.

**Recommendation.** During an update, check incoming links to changed headings. Verify that any replacement still answers the reader’s question. For example, a link about archiving a plan may now belong under [Close plans](../../lode-working.md#close-plans). Respect local limits on editing the referring document and report anything unresolved.

## 13. Identifying an installation

The [revision](../verification.md#publishing-a-revision) identifies the core and licence. The guide and profiles can change independently. Only the guide differed among the supplied files in the [cartpole setups](../verification.md#cartpole-physics-setup), yet only the second found the related Lode. Two runs cannot establish why. The candidate and published core still say Revision 1, while the [README request](../../README.md#getting-started) points to `main`. A comparison could use the wrong guide or pair.

**Recommendation.** Keep pair numbering and compare both files even when numbers match. For candidate tests use a local checkout and record its commit and any relevant uncommitted differences. Check how local overrides interact with a proposed update and preserve deliberate exceptions. Can the adopter explain which commit policy will apply afterwards?

## 22. Where readers find the summary

[What to expect](../../README.md#what-to-expect) promises a README link. [Finish setup](../../setup.md#finish-setup) also permits a plain path when the README ships without the Lode. [Redzen](archive/trial-adoption.md#3-redzen) used that exception after a relative link worked in the repository but failed in the package. Someone following the README alone could mistake that successful setup for an omission.

**Recommendation.** Keep the exception. Consider describing the outcome in the README as showing readers where to find the summary. Leave the choice of link or path in the guide. Confirm a reader of the distributed README can locate the record in the source project.

## 23. Order and length

The working guide has about 1,826 words including examples. [Finish setup](../../setup.md#finish-setup) accounts for 366 and serves several purposes. An agent following the opening links directly to a route and then to the finish can miss [customisation](../../setup.md#what-to-customise) and the checkout check under [scratch space](../../setup.md#scratch-space). An agent reading straight through meets the instruction to [copy both files](../../setup.md#what-to-copy) before the instruction to compare an existing copy. There is no recorded overwrite.

**Recommendation.** Use the opening to choose a route. Make the copy table a reference and put the comparison before the first instruction to write. Group shared completion steps by what to verify, what to tell the owner and where to stop. [Build the initial Lode](../../setup.md#build-the-initial-lode) already covers recording findings, so the final check can simply ask whether readers can find them without the proposals. Keep occasional tasks such as [splitting the map](../../setup.md#from-one-file-to-several) available by link. Try following just the indicated route for an empty folder and for an existing project with local changes.

## Decisions and next steps

**Agreed.** Review the guide separately from implementation. [Earlier decisions](review-2026-12-20.md#decisions-so-far) cover the owner’s control of existing records, early warnings, protection of uncommitted work and the fresh-session question.

**Pending.** Discuss the [findings in order](#discussion-order) before editing guidance. Record each outcome and reason here, preserve lasting decisions in the [maintainer Lode](../summary.md#map) and verify agreed changes against the relevant scenarios. Include the two sample layouts and the [monthly report](../../setup.md#build-the-initial-lode), where setup can finish with a disagreement still open. Return to [findings 16 and 18](review-2026-12-20.md#discussion-order) after this review.
