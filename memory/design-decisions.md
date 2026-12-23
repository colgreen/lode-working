# Design decisions

The [original Lode Coding prompt](https://github.com/fjzeit/lode/blob/main/prompts/SystemPrompt.txt) gives the assistant responsibility for maintaining project knowledge as work proceeds. Lode Working extends this to other kinds of work, including projects where dated events and sources form part of the deliverable.

## Repository documents and audiences

| Document | Purpose | Primary audience |
| --- | --- | --- |
| [`README.md`](../README.md) | Introduce Lode Working, explain its benefits and limitations, and help readers decide whether to adopt it and how to get started. | Prospective and existing users |
| [`lode-working.md`](../lode-working.md) | Define the method and how to apply it throughout a project. | Agents in projects using Lode Working |
| [`setup.md`](../setup.md) | Explain how to introduce Lode Working into a project and update an existing installation. | Agents setting up or updating Lode Working |
| [`AGENTS.md`](../AGENTS.md) | Set the rules and conventions for maintaining this repository. | Agents maintaining Lode Working |
| [`memory/`](summary.md) | Preserve project knowledge, design decisions, their rationale, supporting evidence and ongoing plans. | People and agents maintaining Lode Working |

The README should give readers enough understanding to assess Lode Working and get started. Leave detailed operating instructions to the core and setup guide.

### Example selection

Use a few fictional examples with broad appeal. Choose situations where an earlier decision or source matters when work resumes. Keep setup snippets general and put specialised examples in the relevant profile. The [monthly report](../lode-working.md#explain-the-topic) illustrates a decision and its rationale in a single entry. Use [field trials](plans/field-trials.md) to identify where readers need more help.

The [shop importer example](../README.md#how-it-works-in-practice) starts with a feature request so the assistant has to raise the migration plan itself. Two teams with identical code could extend different versions if one intends to support both and the other plans to retire version 1.

The [core](../lode-working.md#explain-the-topic) names objectives alongside decisions. The updated entry shows why version 1 gained a feature and when the team still plans to retire it.

## Shared instructions and revisions

### Why use the working copy here?

People considering Lode Working can see how we use it to maintain this repository. Following the [standard startup instructions](../setup.md#what-to-customise) gives us first-hand experience of reading the core and keeping a Lode current. A separate set of abbreviated instructions could drift from the method and hide problems users encounter.

We follow the working copy so we can try changes before publication. An unpublished edit can therefore affect the next session. Our [local rules](../AGENTS.md) allow agreed edits to the canonical source. The usual advice to leave the shared file unchanged applies to copies in adopting projects.

### Why one core?

Software and research projects share the same ways of resuming work and keeping knowledge current. Profiles explain what to record and verify in each domain. A single core avoids duplicating the shared practices.

The [cost of reading the core](verification.md#reading-costs) recurs in every session. We moved adoption steps to [setup](../setup.md) but kept the exception for drafting a plan during setup beside the [usual permission rule](../lode-working.md#working-with-plans). Reviews, plan closure and handovers recur throughout a project. Moving these short instructions to another file would complicate installation and updates. An assistant overlooking the link could miss a rule.

### Why a local copy?

An [earlier paraphrase](plans/archive/repository-review-plan.md#6-does-the-method-survive-setup) omitted the duty to record discoveries when the next action stayed the same. A complete copy travels with the project and works offline. Keeping exceptions in `AGENTS.md` lets them survive [updates](../setup.md#updating-the-core). Even if the original revision is unavailable, comparing the installed and proposed files can reveal deliberate local changes.

### Why sequential revisions?

We had to compare files to establish that the [Redzen trials](plans/archive/redzen-field-trial.md#setup-conditions) predated the default to leave changes uncommitted. A number identifies the installed instructions and licence offline and leads to the [changelog](../CHANGELOG.md). Several revisions can share a date. See [publishing a revision](verification.md#publishing-a-revision).

### Why spell out the licence scope?

In the cartpole-physics trial, `lode-working.LICENSE` was the only licence file at the repository root. The [notice](../LICENSE) credits both projects of origin and makes clear that adoption leaves the licensing of the host project and its accumulated knowledge unchanged.

## Adoption and setup

### Why two routes through setup?

A [new project](../setup.md#new-project) can start with its purpose and a few constraints. An [existing project](../setup.md#existing-project) needs an agreed scope and a decision about which records the assistant may maintain. Only that route includes the initial investigation and the option to draft plans without asking.

Both routes lead to [the same installation steps](../setup.md#install-the-shared-files). In the earlier guide, an assistant following the links could skip local rules and the check for scratch files. An assistant reading straight through could start copying before learning how to handle existing files. The guide now puts comparison first. [Updates](../setup.md#updating-the-core) reuse the verification steps without repeating the initial investigation.

### Who chooses what the assistant maintains?

The project owner decides where to keep existing documentation and which records the assistant may maintain as part of the Lode. A team can use [`docs/handover.md` as its summary](../setup.md#what-to-customise) while keeping signed plans alongside it as evidence of approval. An assistant that assumes it maintains the whole folder could [delete a signed plan](../lode-working.md#close-plans) when the work ends.

[Getting started](../README.md#getting-started) asks owners to explain their update and review procedures. [Setup](../setup.md#existing-project) asks the assistant to discuss the choices and [record the agreement](../setup.md#what-to-customise) in `AGENTS.md`. Existing responsibilities still apply. In the [billing example](../profiles/software.md#maintaining-an-energy-billing-service), the assistant must document a change to a billing rule once the tests pass. That duty gives it no general authority to reorganise the billing guide.

### Who decides what sensitive information to keep?

The user does. Personal financial records may be the whole purpose of a private project. A blanket exclusion or an assumption of future publication could defeat that purpose. [Raise concrete concerns](../lode-working.md#decide-what-to-keep) while the user can act on them.

### Why investigate during setup and stop at a report?

[An initial investigation](../setup.md#build-the-initial-lode) can make years of work understandable even when no further changes are planned. A new project can start with what little is known.

The [second Redzen setup](plans/archive/redzen-field-trial.md#second-setup) uncovered additional risks. The [second cartpole investigation](verification.md#cartpole-physics-setup) recovered design reasons but missed one found in the first. These trials show why investigation can be valuable, but they tell us little about how much to do in one session.

The assistant takes a quick look and [agrees the scope](../setup.md#existing-project) with the owner unless they have already specified it. A small project may fit in one session. A large project can start with an overview and a [proposed plan](../setup.md#build-the-initial-lode) for deeper work. Later sessions can use the Lode to track progress and preserve findings as they go.

The [first Redzen setup](plans/archive/redzen-field-trial.md#first-setup) exposed problems that could each require a decision. Users can adopt the method and [decide separately what to pursue](../setup.md#report-to-the-user). Findings need to stand on their own if every proposal is discarded.

### Why rely on automatic discovery?

We chose `AGENTS.md` because automatic discovery is widespread. On 22 December 2026 we checked the defaults. [Codex](https://learn.chatgpt.com/docs/agent-configuration/agents-md), [Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions) and [OpenCode](https://opencode.ai/docs/instructions/) look for it automatically. [Gemini CLI](https://geminicli.com/docs/cli/gemini-md/) defaults to `GEMINI.md`. [Claude Code](https://code.claude.com/docs/en/memory) normally gives a project’s `CLAUDE.md` precedence and skips `AGENTS.md`.

### Why suggest a question in the setup report?

The [report](../setup.md#report-to-the-user) may be [all the user reads](verification.md#piook-setup). One question lets them try a fresh session on something they can judge. They can check [where work stands](verification.md#resuming-the-repository-review) or, with no work to resume, [trace a finding to its source](verification.md#redzen-retrieval). A new project may have too little to check. We keep the [full handover checks](verification.md#check-the-handover) with our own tests.

## Organising project knowledge

### Why Git and Markdown?

Keeping knowledge alongside the work in Git lets people review changes together and recover earlier versions. Readers should still be able to understand decisions without searching Git history.

[Setup](../setup.md) can initialise Git for any project. The work already present determines which steps apply. A manuscript still needs the [existing project investigation](../setup.md#build-the-initial-lode) even if its first Git repository was created moments ago.

Markdown works with ordinary text tools. When another format serves the material better, such as a CSV for filtering a large table, [link to it and explain it](../lode-working.md#explain-the-topic) to avoid duplication.

### Why link to the Lode from the README?

People browsing a project need a route to its decisions and evidence. [Setup](../setup.md#finish-setup) favours a direct link and asks the assistant to check that readers can find the summary wherever the project README appears.

In [both Redzen trials](plans/archive/trial-adoption.md#3-redzen), the relative link worked in the repository but failed in the NuGet package, which omitted the Lode. Redzen kept one README and gave the path to `memory/summary.md` in the source checkout. The direct link remains in `AGENTS.md`.

When package users and contributors need different introductions, a project can keep the link in the repository README and ship a separate README for package users. For example, [NuGet’s `PackageReadmeFile`](https://learn.microsoft.com/en-us/nuget/reference/msbuild-targets#packagereadmefile) names the file inside the package. The project chooses which Markdown file to include there. Maintaining a second file is a local choice.

### Why a short summary and familiar names?

Every session reads the summary. A few hundred words and a [map](../lode-working.md#start-with-the-lode) let the assistant follow a question to the details worth reading. Familiar names for the map, terminology and plans help readers move between projects. A small project can [start with one file](../setup.md#from-one-file-to-several) and organise topics around its own work as it grows.

### Why keep scratch space separate?

A clean checkout must work without disposable files. Keeping [scratch space](../setup.md#scratch-space) outside the Lode lets the assistant discard rough notes and one-off scripts while preserving the safeguards for maintained entries.

## Decisions, risks and review

### When does a discrepancy require a pause?

A test can establish what happens today while leaving open what should happen. That’s why we [rejected automatic corrections](plans/archive/repository-review-plan.md#3-when-can-the-assistant-correct-the-record). Recording both accounts and explaining the consequences lets independent work continue. [Work that depends on choosing an account](../lode-working.md#discuss-discrepancies-before-acting) waits for the user unless they delegated the choice.

Agreeing on the outcome and authorising a change are separate decisions. The [billing example](../profiles/software.md#maintaining-an-energy-billing-service) records both so the next assistant knows which work it can resume.

### Where should serious warnings appear?

The summary reaches assistants and the README reaches people exploring a project. In [piook](plans/archive/trial-adoption.md#2-piook), someone following a direct link to the wiring instructions could miss both. A [brief warning](../lode-working.md#keep-the-lode-current-as-you-work) beside the instructions reaches them before they act while the full evidence stays in one place.

### Why leave changes uncommitted?

The user can review the work before it enters project history. Staging can help without disturbing existing selections. A commit requires a request or explicit delegation.

Setup may finish before the first commit. The assistant [checks that the Lode works without scratch files](../setup.md#verify-the-setup) and [reports which files to commit together](../setup.md#report-to-the-user). For example, a README link may work locally while the new summary it points to is still untracked.

### Why protect uncommitted work?

Git can show a deleted file’s last committed version while hiding the loss of a newly added paragraph. The [safeguard](../lode-working.md#protect-uncommitted-work) covers edits and whole files. An assistant can undo its own changes from the current task when it can isolate them safely.

### Why suggest periodic reviews?

Routine upkeep can leave whole topics untouched. An old entry can still be the only record of a decision. A concrete problem can justify a [wider review](../lode-working.md#review-the-lode-periodically). The user chooses how closely to participate and can [delegate routine repairs](../lode-working.md#explore-consequential-choices-before-acting). Grouping non-urgent questions lets the review continue without assuming authority to settle them.

### Who keeps earlier findings current?

Repository owners decide how to handle changes outside the assistant’s work. Rechecking every earlier finding would waste much of the effort the Lode saves. The assistant [checks relevant evidence](../lode-working.md#start-with-the-lode), such as the current API contract before changing a caller, and [records what it learns](../lode-working.md#revise-entries-as-you-learn).

## Plans and handovers

### Why suggest a plan?

The need often emerges mid-conversation. [Offering to draft a plan](../lode-working.md#working-with-plans) gives both collaborators something to refine and a way to resume later.

### Why keep handover details with the work?

A session can cover several workstreams and each can span many sessions. During one review our summary still pointed to a discussion when the plan had already moved on to a field trial. Keeping the detailed next step in one place avoids conflicting instructions. The summary links to the plan or holds the details itself when there is no plan. A [handover](../lode-working.md#handovers) checks whether someone else can pick up the work.

### Why keep some plans?

We dropped the idea of preserving every plan as it stood on approval. Once the reasoning and results are recorded by topic, most [closed plans](../lode-working.md#close-plans) have served their purpose. An account of how the work fitted together can still help readers. Archiving it in `memory/plans/archive/` keeps current work easy to find. The [map](summary.md#map) links back to those accounts.
