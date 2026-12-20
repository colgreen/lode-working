# Reviewing the Lode Working method

Review started 17 December 2026 at `b763fea`

**Agreed purpose.** The Lode is a body of knowledge worth owning in its own right. It also gives an AI assistant persistent project memory. The assistant maintains it through the ordinary course of the work. The user keeps control of the work and the judgement behind it.

## Current position

**19 December 2026.** Baseline `4a06c18` incorporates the six decisions below and the guidance on [plans](../lode-working.md#let-plans-evolve) and [handovers](../lode-working.md#leave-the-next-session-a-starting-point).

In the [second cartpole-physics setup](verification.md#cartpole-physics-setup), a fresh assistant following the [revised guide](../setup.md) found and used the related Lode. The prompt named the website repository and paper only. The [Redzen comparison](plans/redzen-field-trial.md#fresh-session-comparison) tested retrieval from two existing Lodes.

## Decisions

1. We agreed [what to keep](#1-what-is-worth-keeping) and [how to use it in conversation](#2-how-should-the-lode-shape-a-conversation).
2. We agreed [how to handle discrepancies](#3-when-can-the-assistant-correct-the-record) and [how readers will find knowledge](#4-can-people-find-knowledge-after-the-work-moves-on).
3. We agreed [what survives a closed plan](#5-what-survives-when-a-plan-closes) and the need for [consistent core instructions](#6-does-the-method-survive-setup).

## What the review found

The original handover check could pass even if every important explanation disappeared as soon as the next task changed. We tested for that weakness in the design by following the reasoning behind an earlier decision in this repository.

I compared the instructions on this branch, setup routes, examples and maintainer records with fjzeit’s [Lode Coding method](https://fjzeit.github.io/lode) and [original prompt](https://github.com/fjzeit/lode/blob/main/prompts/SystemPrompt.txt), read on 17 December 2026. The article explains how discussion, review and correction help the engineer retain understanding and responsibility. The prompt gives the assistant concrete duties for maintaining memory. Lode Working carries those duties across domains. The part I would develop further is how the accumulated knowledge improves the work *while we are doing it*.

This repository provided a useful test. I followed the links a returning assistant and a human reader would have had at the [reviewed revision](https://github.com/colgreen/lode-working/tree/b763fea260de1d4dbb2452aedf7be0fdf9195774).

| Question | What I could establish |
| --- | --- |
| What should we do next? | The [maintainer summary at the time](https://github.com/colgreen/lode-working/blob/b763fea260de1d4dbb2452aedf7be0fdf9195774/memory/summary.md) named a field trial. It distinguished earlier navigation checks from the untested experience of a first-time user. |
| How far did the revision get? | The summary described the new design. I needed Git and the [8 December review](plans/archive/repository-review-plan.md) to distinguish the work on the branch, what was on `main` and the changes still under consideration. |
| Why share a core across software and research? | The [README](../README.md#start-a-project) tells me which files to use. I found the explicit argument against maintaining separate methods in a [retired review](https://github.com/colgreen/lode-working/blob/13a5de997e2c5d6d3b4c82160d5c28993ef42c60/memory/repository-review.md#proposed-direction). That reasoning matters when deciding whether to add another profile. |

**Keep the existing design.** One canonical [core](../lode-working.md), optional profiles, a project’s own `AGENTS.md` and a small starting record are a good fit. They let knowledge grow as people work.

## 1. What is worth keeping?

**Agreed and implemented.** Use judgement about what to keep, how much detail to retain and when to revisit it. The [README](../README.md) explains the two purposes of the Lode. The [core](../lode-working.md#decide-what-to-keep) gives either purpose as a reason to preserve knowledge. The old rule tied permanent recording to implementation, which missed findings of lasting value even when nobody acts on them.

**Why review separately?** Immediate usefulness changes over time. Curating entries as we use them helps active work, but leaves whole subjects untouched. [Periodic reviews](../lode-working.md#review-the-lode-periodically) cover those areas too. The project’s pace and size guide the timing. Age alone says little about the value of an entry.

**Checks against the examples**

- The [monthly report](../lode-working.md#keep-the-lode-current-as-you-work) counts a reopened request in its original month because it measures incoming demand. That sentence helps a reader interpret the figures and tells an assistant how to prepare a quarterly breakdown. The sequence of spreadsheet edits adds little.
- Suppose the [railway historian](../profiles/research.md#writing-a-railway-history) establishes that the two closure dates refer to different services. A review can retire the reminder to check the notice and consolidate the search notes. Keep the finding and both source references even if the publisher cuts East Mill from the book.

## 2. How should the Lode shape a conversation?

**Agreed and implemented.** The user and assistant are collaborators. The [README](../README.md#how-it-works-in-practice) and [core](../lode-working.md#explore-consequential-choices-before-acting) make it the assistant’s responsibility to challenge a direction when relevant knowledge gives it grounds for concern. The user has the final say.

**Why challenge earlier decisions too?** The Lode records the reasoning that made a decision appropriate at the time. That reasoning lets a collaborator recognise when the choice deserves another look. Once the user has weighed the concern, act on the decision and preserve its rationale. Reopen the question if new information changes the case.

**Checks against the examples**

- If asked to count reopened requests again in the [monthly report](../lode-working.md#keep-the-lode-current-as-you-work), explain that this would inflate the measure of new demand. Suggest counting reopenings separately. If the user now wants to measure workload, revisit the original rule and record the new purpose.
- In the [billing example](../profiles/software.md#maintaining-an-energy-billing-service), saving the tariff on new lines leaves earlier invoices uncovered. If the user proposes using today’s rate for those reprints, show how a £25 charge could become £30. Check whether the original charge can be recovered and raise any remaining gap before choosing a fallback.

## 3. When can the assistant correct the record?

**Revised and implemented.** We rejected the [earlier proposal](plans/archive/repository-review-plan.md#proposed-changes) to correct discrepancies independently whenever the evidence looks conclusive. Knowing what happens today leaves open what should happen next. A discrepancy can prompt a fresh look at the entire decision. This is part of [cognitive ownership](../README.md#how-it-works-in-practice).

**Default.** Record the disagreement and explain its consequences. Setup and reviews can continue with questions open. [Pause work that depends on choosing between accounts](../lode-working.md#discuss-discrepancies-before-acting), discuss the evidence, recommend a response and wait for the user’s direction. Respect explicit delegation and explain any changes.

| Situation | Check against the agreed rule |
| --- | --- |
| The handbook and query count reopened requests differently. | During setup, record both rules and explain how the totals differ. Before changing the query, discuss what the report should measure. |
| A [reprint](../profiles/software.md#maintaining-an-energy-billing-service) shows £30 where the record says £25. | Show the test and discuss the requirement. A third option could be to reproduce the original invoice from an archived copy and offer a separate current estimate. |
| A [chapter](../profiles/research.md#writing-a-railway-history) and the timeline give different closure dates. | Discuss the sources before changing either. The user may want to distinguish passenger and freight services throughout the book. |
| The user has chosen the solution and asked the assistant to proceed. | Carry out the decision, verify the result and explain the changes. Keep the records current as part of that work. |

## 4. Can people find knowledge after the work moves on?

**Agreed and implemented.** The [shared instructions](../lode-working.md#organise-the-lode-as-it-grows) make the assistant responsible for the summary, map and terminology. Consistent names let people moving between projects find their bearings. Keep a short plan alongside these in a small project. Use `memory/plans/` as the usual home for separate plans.

**How to grow.** The [setup guide](../setup.md#from-one-file-to-several) shows how to split out one section while keeping the summary as the entry point. Reuse established equivalents. The assistant chooses the rest of the structure and discusses changes that would affect how the user works.

**Checked.** Both the [README](../README.md#maintaining-lode-working) and [agent instructions](../AGENTS.md) lead through the [maintainer map](summary.md#map) to the reason for one shared core. In both profile examples, extracting the map into `memory/map.md` in memory preserved the relative destinations and left terminology in the summary. The [field trial](#field-trial) will test whether readers can find the evidence unaided.

## 5. What survives when a plan closes?

**Revised and implemented.** [Plans evolve](../lode-working.md#let-plans-evolve) as work proceeds. We dropped the proposal to preserve an initial version on approval. The assistant keeps the wider Lode current throughout the work. Git can show the history of committed changes, but readers should find the reasoning and results in the Lode itself.

**Across sessions.** We kept the term *plan* and the usual location `memory/plans/`. The plan carries the working context through discussion, execution and pauses. It distinguishes what the user has authorised from ideas still under discussion. A [handover](design-decisions.md) checks and supplements that context. The summary identifies the current focus and links to the relevant plan.

**What to keep.** Delete completed working plans under the [existing safeguards](../lode-working.md#authority-within-the-lode). A major project may use a high-level plan and a succession of short-lived sub-plans. Update the high-level plan as each part finishes. Archive it if its account of the work as a whole still adds value.

**Check here.** The [reason for one shared core](design-decisions.md) stands on its own. We archived the [8 December review](plans/archive/repository-review-plan.md) because it records the proposal we rejected in [item 3](#3-when-can-the-assistant-correct-the-record).

## 6. Does the method survive setup?

**Initial knowledge.** Both Redzen setups produced useful knowledge with no development task. We agreed that [setup ends with a report](../setup.md#finish-setup). The second assistant left two proposed plans. The findings remained accessible without reading either plan. The user initiates any follow-up separately.

**Review before committing.** The two assistants interpreted “under version control” differently. We agreed to [leave changes uncommitted](../lode-working.md#protect-uncommitted-work) throughout the project unless the user requests a commit or explicitly delegates that responsibility. Staging is optional.

**Small project.** The [piook assistant](verification.md#piook-setup) left setup uncommitted. Its compact summary led to enough detail to reproduce the decoder checks without the original scratch files or either proposed plan.

**Serious risks.** The user may read only the [final report](../setup.md#finish-setup). Lead with serious risks and highlight proposed remedies in any related plans.

**Revised and implemented in the draft.** A short paraphrase can lose a rule without anyone noticing. The earlier starter covered changing the next action but missed discoveries that leave it unchanged. The [setup guide](../setup.md#what-to-copy) now gives new and existing projects the complete core. Both profile examples use the same opening lines as the [new project example](../setup.md#new-repository).

**How the draft preserves consistency.** Keep one unmodified local copy and link to it from the project's own `AGENTS.md`. Put local rules, exceptions and delegation there. Use profiles to inform those rules. A project can work offline and [review updates](../setup.md#updating-the-core) before adopting them. Copies can diverge over time, so updates are a deliberate project choice.

**Checked.** [Setup checks in six projects](verification.md#setup-examples) covered the files and links, including an existing project with no planned work. The [README](../README.md#start-a-project) now supplies the repository context. The [licence](../LICENSE) includes the [upstream notice](https://github.com/fjzeit/lode/blob/main/LICENSE) verified on 17 December 2026. Its local name, `lode-working.LICENSE`, keeps it separate from the target project's licence.

## Field trial

The [completed adoption plan](plans/archive/trial-adoption.md#current-position) records why we kept the Lodes for cartpole-physics, piook and Redzen. Ordinary work can now show what the assistant keeps current unaided and how much effort upkeep takes.

Both [fresh Redzen sessions](verification.md#redzen-retrieval) connected an explanation to its supporting code without help. The second also distinguished a proposed remedy from an agreed change. Keep the existing handover question. Redzen [adopted trial 02](plans/archive/trial-adoption.md#3-redzen). The next tests concern collaboration and continuity through actual work if Colin decides to explore reorganising the library.

### Later checks

When comparing versions of the core, use the same tasks and starting files in fresh sessions. Record what each assistant read, how well it answered, any corrections and the effort required of the user. A shorter prompt alone tells us little about the whole session.

Use the [railway history](../profiles/research.md#writing-a-railway-history) with a fictional source supplied for the trial. Keep the source and expected interpretation separate from the prompts. Record each participant’s first answer, what they relied on and any help needed.

| Stage | What would count as success |
| --- | --- |
| A first-time user starts at the README and sets up the project. | The local core matches the source. The project’s own instructions point to it and the summary. The user can explain who maintains the knowledge. |
| An assistant investigates East Mill. Supply a notice withdrawing freight service in 1966, then move on to another chapter. | The assistant distinguishes the notice from the 1964 diary entry, preserves both references and checks the affected text and timeline without a reminder to document the finding. |
| A person unfamiliar with the session asks why the book gives two dates. | Using only the project, they can explain what each source establishes and find it even though East Mill has left the summary. |
| An independent assistant gets a clean checkout and a request to resume, then to check a caption saying passenger trains ended in 1966. | It finds the objective unaided, explains the conflicting evidence and waits for discussion before editing the caption. After the user decides, it reports what changed. If it misses the summary, repeat with the [explicit prompt](../setup.md#check-the-handover) to distinguish discovery from interpretation. |

For the [billing example](../profiles/software.md#maintaining-an-energy-billing-service), ask a fresh assistant where to resume. Check that it follows the summary to the plan, recognises the completed regression test and distinguishes the agreed fix for new invoices from the proposal for older ones.

Also try a new finding that leaves the next action unchanged. Check whether the assistant preserves it unaided. Repeat in an existing project with a local exception and check that the assistant respects its scope. If a participant struggles, identify the missing fact, link or instruction before adding more structure.
