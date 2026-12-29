# Design decisions

FJ Zeit’s [Lode Coding](https://fjzeit.github.io/lode) gives the agent responsibility for [maintaining project knowledge](https://github.com/fjzeit/lode/blob/main/prompts/SystemPrompt.txt). Lode Working extends the method beyond software. The user retains responsibility for judgement.

[Documents](#repository-documents-and-audiences) · [Core and revisions](#shared-instructions-and-revisions) · [Setup](#adoption-and-setup) · [Organisation](#organising-project-knowledge) · [Decisions and risks](#decisions-risks-and-review) · [Plans](#plans-and-handovers)

## Repository documents and audiences

| Who needs it? | Where the guidance belongs |
| --- | --- |
| People considering adoption | [README](../README.md) for the benefits, limits and setup request |
| Agents working in a project | [Core](../lode-working.md) for standing instructions, supplemented by project rules |
| Agents installing or updating | [Setup](../setup.md) for the procedure and sample rules, [software](../profiles/software.md) and [research](../profiles/research.md) profiles for examples |
| Maintainers of Lode Working | [Local rules](../AGENTS.md) for this repository, [Lode](summary.md) for decisions, evidence and plans |

### How the README introduces Lode Working

Lead with shared knowledge. A mature library may have no roadmap but still need an explanation of how it works and what callers can rely on. Leading with decisions alone made the Lode sound like a decision log.

The optimisation example shows why [recording a finding](../lode-working.md#revise-entries-as-you-learn) matters even if the code stays the same. Knowing which datasets benefit tells us when to reconsider.

Explain the mining analogy where we credit Lode Coding so readers can understand the name without leaving the [README](../README.md).

The [four first-person examples](../README.md#would-lode-working-help-your-project) help readers recognise their own difficulties. The last illustrates why documenting a decision can be insufficient. Explain how the agent finds it, who keeps it current and what the owner reviews.

Use “AI agent” at entry points, then “agent”. Leave procedures to [setup](../setup.md) and the core, and [reading estimates](verification.md#reading-costs) to maintainers.

In the [28 December 2026 review](verification.md#readme-length) we kept the optimisation example, the [explanation of the agent’s responsibilities](#who-chooses-what-the-assistant-maintains) and the setup request. We simplified the offline instructions. Despite a longer introduction, the [shop importer dialogue](#example-selection) began 30 words earlier.

### Example selection

Use simple fictional examples where earlier knowledge changes the answer. The [monthly report](../lode-working.md#explain-the-topic) fits a rule and its reason into one entry. Keep setup general. Both README examples involve software, so the introduction also points writers to the [railway history](../profiles/research.md#writing-a-railway-history).

The [shop importer dialogue](../README.md#how-it-works-in-practice) starts with a feature request. The agent must find and raise the migration plan itself. Teams with identical code might extend different versions if only one plans to retire version 1.

The owner weighs the cost of maintaining the feature twice against the deadline. The updated entry preserves the objective of one importer, why both versions needed dates and which shop still uses version 1. The [newcomer exercise](plans/field-trials.md#first-time-adoption) tests whether readers can reconsider that choice when the evidence changes.

### Why two software examples?

Colin expects software to be the most common use of Lode Working. We open the [profile](../profiles/software.md) with “What would break if we changed this?” A maintainer can ask that even when no work is planned. We separate [what to record](../profiles/software.md#what-to-record-and-check) from [how to check a change](../profiles/software.md#making-a-change).

In [Redzen](redzen-trials.md#fresh-session-comparison), a reader could explain why flushing the Base64 encoder leaves a partial group unfinished. A later write can still complete it. The tests read only after disposal. If the team decides to guarantee this behaviour, record when to check it in the project’s `AGENTS.md`. [Setup](../setup.md#what-to-customise) leaves the profile here.

The [suggested rule](../profiles/software.md#what-to-record-and-check) checks both disposal and a further write. A simulated encoder that discarded the buffered byte when writing resumed passed the flush and disposal checks. Writing `an` after flushing `M` exposed the fault. The output stayed empty when we expected `TWFu`.

The [billing example](../profiles/software.md#maintaining-an-energy-billing-service) explains the £30 reprint before introducing the files in the order a session reads them. The local rules allow guide updates once tests pass, the summary shows how to reproduce the fault and the plan limits the fix to new invoices. Returning to the resident’s older bill shows [what passing tests leave open](core-comparison.md#what-the-test-proves).

On 29 December 2026 we closed the plan in a copy. All 11 links worked, but a later reader couldn’t tell whether the fix covered the resident’s bill. We repeated the check with the revised note. The summary now records that the bill predates the fix and the service stored the charge without the rate.

### Uses beyond software and research

On 29 December 2026 Colin suggested encouraging wider use of Lode Working. One way to help readers recognise their own projects is to show the questions a Lode could answer when they return to the work.

- **Event planning.** The hall confirmed Saturday’s booking. Who asked about Friday access to set up, and did the hall answer that part of the request?
- **Creative work.** Is the contradiction between the witnesses’ stories a clue the author wants to keep?
- **Personal records.** How did we measure the sleeves of the shirt that fitted?

When planning Revision 3, consider whether short examples would suffice. A [profile](../setup.md#what-to-customise) could help with recurring checks. For instance, a coordination profile could show how to track which parts of a request each party has confirmed. No new profile has been agreed.

## Shared instructions and revisions

### Why use the working copy here?

[Our local rules](../AGENTS.md) make this repository the exception to leaving the core untouched. Unpublished edits affect the next session. Reading an abbreviated copy could hide problems and understate startup costs.

### Why one core?

Software and research share the same ways of resuming work and maintaining knowledge. Profiles supply field-specific checks. Setup runs infrequently, so only its [exception for drafting plans](../lode-working.md#working-with-plans) needs to appear alongside the standing rules.

Separating reviews, plan closure and handovers would [save some reading](verification.md#reading-costs) but complicate updates and make recurring duties easier to miss.

### Why a local copy?

The full core works offline. An early paraphrase omitted the duty to record discoveries when the next action stayed the same. For setup, point to the guide in its repository so the companion files are available.

Keep local rules in `AGENTS.md` so exceptions survive [updates](../setup.md#updating-the-core). An explicit delegation can outlast a change of default. [Matching numbers can hide a local edit](verification.md#setup-examples), so compare the files even if the original revision is unavailable.

### Why sequential revisions?

We needed file comparisons to establish that the [Redzen trials](redzen-trials.md#setup-conditions) predated the default to leave changes uncommitted. A [revision number](verification.md#publishing-a-revision) identifies a published pair offline and leads to the [changelog](../CHANGELOG.md). Several releases could share a date.

### Why spell out the licence scope?

In cartpole-physics, `lode-working.LICENSE` was the only licence at the repository root. Our [notice](../LICENSE) credits both projects and leaves the host project and its knowledge under their own terms. We checked the [Lode Coding notice](https://github.com/fjzeit/lode/blob/main/LICENSE) on 17 December 2026.

## Adoption and setup

### Why two routes through setup?

For a first installation, choose the route by the work already present. An empty project can start with a purpose and constraints. A manuscript needs an [initial investigation](../setup.md#build-the-initial-lode) even if setup creates its first Git repository. Only here may the agent draft plans without asking.

Both routes share [installation](../setup.md#install-the-shared-files) and verification. [Updates](../setup.md#updating-the-core) reuse the checks without repeating the investigation.

### Who chooses what the assistant maintains?

The owner chooses [which records to entrust to the agent](../setup.md#existing-project). Using `docs/handover.md` as the summary gives no authority to delete a signed plan beside it. Permission to update the [billing guide](../profiles/software.md#maintaining-an-energy-billing-service) after tests pass covers that change alone.

Both setup routes give agents some authority to reorganise the Lode and remove completed plans. [What to expect](../README.md#what-to-expect) alerts owners to this. [Local rules](../setup.md#what-to-customise) preserve agreed responsibilities and review procedures.

### Who decides what sensitive information to keep?

The user does. Financial records may be the point of a private project. A private interview for a public history raises a different concern. [Raise concerns](../lode-working.md#decide-what-to-keep) before recording the material.

### Why investigate during setup and stop at a report?

An investigation can explain years of work even if the owner discards every proposal. [Agree the scope](../setup.md#existing-project) after a preliminary look unless already specified. A large project can start with an overview.

The [second Redzen investigation](redzen-trials.md#second-setup) found additional risks. The [second cartpole investigation](verification.md#cartpole-physics-setup) found decisions in a related repository but missed one the first trial found. Check related sources early within scope and report gaps in coverage.

The [first Redzen report](redzen-trials.md#first-setup) grouped issues affecting callers under documentation discrepancies. Explain consequences, preserve findings independently of proposals and [let the owner decide what to pursue](../setup.md#report-to-the-user).

### Why rely on automatic discovery?

We chose `AGENTS.md` because several agents load it automatically. Our 22 December 2026 check found that default in [Codex](https://learn.chatgpt.com/docs/agent-configuration/agents-md), [Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions) and [OpenCode](https://opencode.ai/docs/instructions/). [Gemini CLI](https://geminicli.com/docs/cli/gemini-md/) and [Claude Code](https://code.claude.com/docs/en/memory) favoured their own filenames.

The [restart tests](verification.md#resuming-the-repository-review) began with the instructions already in context. When a fresh session misses known work, point it to `AGENTS.md` and see whether the answer improves. This helps distinguish discovery problems from gaps in the Lode.

### Why suggest a question in the setup report?

The [report](../setup.md#report-to-the-user) may be [all the user reads](verification.md#piook-setup). One question tests whether a new session can [resume work](verification.md#resuming-the-repository-review) or [trace a finding](redzen-trials.md#fresh-session-comparison). A new project may have little to check. Keep the [full test](verification.md#check-the-handover) with maintainer procedures.

## Organising project knowledge

### Why call the folder `memory/`?

Colin hesitated to ask colleagues to adopt Lode Coding’s `lode/` name. [`memory/`](../lode-working.md#organise-the-lode-as-it-grows) makes sense without knowing the method. Projects can also [reuse existing files](../setup.md#existing-project).

### Why Git and Markdown?

Git lets people review the work and its rationale together and recover earlier versions. Decisions should still make sense without Git history. Markdown works with ordinary text tools. [Link to other formats](../lode-working.md#explain-the-topic) when useful, such as CSV for filtering a large table.

### Which commit references help?

Name the version and explain what mattered. The [recap comparison](core-comparison.md#billing) turns on three sentences. Quoting them lets a reader judge the result directly. A revision number alone would hide the change because both drafts still said Revision 1.

Keep exact identifiers where they select [trial records](trial-inputs.md#recaps-and-proofreading), locate an external project or let someone repeat a measurement. Preserve the original records, including their version keys. The [December inputs](trial-inputs.md) supply the older wording and examples. For full historical checkouts, [fetch the archive tag](verification.md#publication-rehearsal) after publication.

### Why a repository checker?

[Upgrades broke links](verification.md#links-across-core-revisions) outside `AGENTS.md`. The [checker](verification.md#routine-checks) scans tracked and visible untracked Markdown offline. It skips symlinks and external URLs. Review unusual anchors and link meaning by hand.

The reconstructed audit missed a broken reference link and accepted startup text in the wrong block. We now parse each example as a separate in-memory project. In the [checker trials](verification.md#repository-checker-trials), a query existed here but was missing from the example.

The parser’s anchors plugin handles GitHub-style headings. `github-slugger` 0.0.3 failed to import on Python 3.15. Adopters need no extra tools.

### Why link to the Lode from the README?

People browsing a project need a route to its decisions and evidence. [Setup](../setup.md#finish-setup) prefers a link. In [Redzen](redzen-trials.md#the-readme-in-the-nuget-package), the package omitted the Lode, breaking a link that worked in the checkout. A source path served both audiences. Projects can also [package a separate README](https://learn.microsoft.com/en-us/nuget/reference/msbuild-targets#packagereadmefile).

### When does a link suffice?

Copying a good explanation creates another version to maintain. [Write an entry](../lode-working.md#explain-the-topic) when it adds important context. Linking to the Redzen constructor alone would leave readers to rediscover [how a failed operation could empty an existing file](redzen-trials.md#fresh-session-comparison).

### Why a short summary and familiar names?

Our summary once led straight to the next trial while the reason for [one core](#why-one-core) was buried in a retired review. A map provides a route by topic. Familiar names help across projects. [Split the summary](../setup.md#from-one-file-to-several) when it becomes hard to scan.

### Why keep verification in one file?

The 22 December review proposed a split so maintainers could read the procedures alone. Moving the evidence would leave the same history to maintain. We cut 20.6 KB to 9.9 KB, keeping all 17 sections linked from elsewhere.

On 28 December the [review draft](trial-inputs.md#recaps-and-proofreading) had 18 links to evidence headings from five files. We tried a split after adding the [checker](verification.md#routine-checks). In a disposable copy of that snapshot (`df3ed17`), moving the [evidence](verification.md#evidence) to `memory/verification-evidence.md` broke 25 links from six other files and seven between the two halves. The checker caught all 32 and passed after repair.

With LF endings and navigation, the 16.0 KB file became 5.8 KB of procedures and 10.6 KB of evidence. Reading only the procedures saved 10.2 KB. We didn’t measure reading time.

In both layouts `AGENTS.md` led to routine checks and the [summary](summary.md) linked directly to [release checks](verification.md#before-publishing-a-revision) and [upgrade evidence](verification.md#links-across-core-revisions). We kept the checklist beside its evidence. Reconsider if reading the whole file proves costly.

### Why keep scratch space separate?

A clean checkout must work without [scratch files](../setup.md#scratch-space). We once put a draft core among plans and risked losing it when the plan closed. Keep [deliverables](../lode-working.md#decide-what-to-keep), including drafts under review, in their usual locations.

## Decisions, risks and review

### When does a discrepancy require a pause?

A test can show what happens while leaving open what should happen. Preserve both accounts and [pause only dependent work](../lode-working.md#discuss-discrepancies-before-acting) unless the user has decided or explicitly delegated the choice.

Agreeing on a remedy and authorising work are separate decisions. The [billing team](../profiles/software.md#maintaining-an-energy-billing-service) authorised saving rates on new invoice lines and using those rates on reprints. A fallback for older invoices remains open.

A link to an “agreed fix” can still work after the proposal changes. Record [what was authorised and its limits](../lode-working.md#leave-the-next-session-a-starting-point) or link to the [approved revision](../profiles/research.md#what-to-record-and-check). Recheck temporary delegations when resuming.

### Where should serious warnings appear?

In [piook](verification.md#piook-setup), someone going straight to the wiring instructions could miss a warning in the summary or README. A [brief warning beside the instructions](../lode-working.md#keep-the-lode-current-as-you-work) reaches that reader while the evidence stays in one place.

### Why leave changes uncommitted?

Two [Redzen setups](redzen-trials.md#second-setup) interpreted “under version control” differently. One agent staged changes and the other committed them. To allow review, [commits require a request or explicit delegation](../lode-working.md#protect-uncommitted-work). Staging is optional.

A working README link can still lead to a file [missing from a checkout](verification.md#what-reaches-a-checkout). Check Git visibility and name the files to commit together in the [setup report](../setup.md#report-to-the-user).

### Why protect uncommitted work?

Git can show a deleted file’s last committed version while hiding the loss of a newly added paragraph. The [safeguard](../lode-working.md#protect-uncommitted-work) covers edits and whole files. Agents can undo their own changes from this task if they can isolate them safely.

### Why suggest periodic reviews?

Routine upkeep can miss rarely visited topics that hold the only record of a decision. [Agree the review scope](../lode-working.md#review-the-lode-periodically) and group non-urgent questions so independent repairs can proceed.

### Who keeps earlier findings current?

In the [billing trials](verification.md#startup-reads-in-codex), agents often reported rerunning tests for a recap. [Use the Lode alone](../lode-working.md#start-with-the-lode) to keep recaps quick and flag gaps.

Owners manage outside changes. For a task, the agent checks relevant evidence and [updates the record](../lode-working.md#revise-entries-as-you-learn). The Lode explains [why the team kept version 1](../README.md#how-it-works-in-practice). Before retiring it, check whether North Street has since switched. The original reasoning may still be sound.

## Plans and handovers

### Why suggest a plan?

The need often emerges mid-conversation. [Offering to draft a plan](../lode-working.md#working-with-plans) gives both collaborators something to refine and a way to resume later.

### Why keep handover details with the work?

Our summary once pointed to a discussion after the plan had moved on to a trial. Keep the [next step](../lode-working.md#leave-the-next-session-a-starting-point) in the plan when there is one and link from the summary. A [handover](../lode-working.md#handovers) checks whether someone else can pick up the work.

### Why keep some plans?

After recording decisions, reasons and results by topic, keep a [closed plan](../lode-working.md#close-plans) only if the whole account still helps. We retired the README plan once the [design notes](#how-the-readme-introduces-lode-working) and [word counts](verification.md#readme-length) covered the review.

The [review of core behaviour and verification](plans/archive/2026-12-28-core-behaviour-and-verification-review.md) still helps readers trace five decisions across several drafts. Its filename includes the date and subject because several reviews can cover the same revision.

When we retired the setup review, we lost the [reason for leaving an upgrade check implicit](verification.md#links-across-core-revisions) and recovered it from Git. [Lasting decisions](../lode-working.md#working-with-plans) include choices to leave things as they are.
