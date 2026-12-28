# Design decisions

The [original Lode Coding prompt](https://github.com/fjzeit/lode/blob/main/prompts/SystemPrompt.txt) gives the assistant responsibility for maintaining project knowledge. Lode Working extends [FJ Zeit’s method](https://fjzeit.github.io/lode) to other fields while keeping responsibility for judgement with the user.

## Repository documents and audiences

| Document | Purpose | Primary audience |
| --- | --- | --- |
| [`README.md`](../README.md) | Introduce Lode Working, explain its benefits and limitations, and help readers decide whether to adopt it and how to get started. | Prospective and existing users |
| [`lode-working.md`](../lode-working.md) | Define the method and how to apply it throughout a project. | Agents in projects using Lode Working |
| [`setup.md`](../setup.md) | Explain how to introduce Lode Working into a project and update an existing installation. | Agents setting up or updating Lode Working |
| [`AGENTS.md`](../AGENTS.md) | Set the rules and conventions for maintaining this repository. | Agents maintaining Lode Working |
| [`memory/`](summary.md) | Preserve project knowledge, design decisions, their rationale, supporting evidence and ongoing plans. | People and agents maintaining Lode Working |

### How the README introduces Lode Working

The [README](../README.md) opens with shared project knowledge. Leading with “pick up where you left off” would overlook how people check evidence and question assumptions while a decision is still open. Even a mature library with no roadmap may need a record of which behaviours callers rely on and why.

Use “AI agent” where readers might start reading or see the words in isolation, such as the link to the instructions and the speaker label in the dialogue. Once the context is clear, “agent” suffices and matches the [core](../lode-working.md).

Using decisions as the only example made the Lode sound like a decision log. The introduction shows how [explanations at different levels of detail](../lode-working.md#explain-the-topic), including a system’s theory of operation, fit alongside specifications, trials, findings and reasons for decisions.

The optimisation example shows why gaining knowledge is valuable in its own right. An investigation can explain why the current approach is worth keeping. The [core asks the agent to record what it learns](../lode-working.md#revise-entries-as-you-learn) even when the next step stays the same.

Leave the details of using existing documentation to the [setup guide](../setup.md#existing-project). The Lode can include or link to existing records. The owner [chooses which documents the agent maintains](#who-chooses-what-the-assistant-maintains).

The [suitability section](../README.md#would-lode-working-help-your-project) helps readers judge how easily they can find and use what they already know. Readers can recognise the problems in the four examples before learning how the agent addresses them. The last example shows how even a well-documented decision can go unnoticed.

An earlier decision can matter months later on a different task. Explaining [how each session starts](../lode-working.md#start-with-the-lode) shows how the agent can draw on that knowledge without reading the whole Lode each time.

Explain who maintains the record and what the owner needs to review. Leave operating instructions to the core and setup guide. Readers can infer that reading and updating the Lode consumes tokens. Keep [reading estimates](verification.md#reading-costs) here for maintainers.

### Example selection

Use a few accessible fictional examples where an earlier decision or source matters when work resumes. Keep setup snippets general and put specialised examples in the profiles. The [monthly report](../lode-working.md#explain-the-topic) illustrates a rule and its rationale in one entry.

Both worked examples in the README concern software. The introduction shows how writers and researchers can trace conclusions back to evidence. Keep the railway history example in the [research profile](../profiles/research.md#writing-a-railway-history).

The [shop importer example](../README.md#how-it-works-in-practice) starts with a feature request so the agent has to raise the migration plan itself. Two teams with identical code could extend different versions if one intends to support both and the other plans to retire version 1.

The owner demonstrates cognitive ownership by explaining why the deadline justifies maintaining the feature twice. The [core](../lode-working.md#explore-consequential-choices-before-acting) already asks agents to discuss trade-offs while the owner can influence the decision. Revisit that guidance if ordinary use shows owners struggling to explain or challenge earlier choices.

The updated entry needs to stand on its own. It preserves the [original objective](../lode-working.md#explain-the-topic) of maintaining one importer, names the last shop on version 1 and explains why both versions needed delivery dates. The [newcomer exercise](plans/field-trials.md#first-time-adoption) asks a person to reassess that decision when new evidence arrives.

## Shared instructions and revisions

### Why use the working copy here?

Following the [standard startup instructions](../setup.md#what-to-customise) lets us experience the reading cost and spot problems before publication. A separate, abbreviated copy could mask them.

We use the working copy, so an unpublished edit can affect the next session. Our [local rules](../AGENTS.md) allow agreed changes to the canonical source. Adopting projects usually leave their copies unchanged.

### Why one core?

Software and research projects share the same ways of resuming work and keeping knowledge current. Profiles explain what to record and verify in each domain. A single core avoids duplicating the shared practices.

The [cost of reading the core](verification.md#reading-costs) recurs in every session. We moved adoption steps to [setup](../setup.md) but kept the exception for drafting a plan during setup beside the [usual permission rule](../lode-working.md#working-with-plans). Reviews, plan closure and handovers recur throughout a project. Moving these short instructions to another file would complicate installation and updates. An assistant overlooking the link could miss a rule.

### Why a local copy?

An early setup guide paraphrased the core and omitted the duty to record discoveries when the next action stayed the same. The full core works offline. The [setup guide](../setup.md) needs its companion files, so we link to it in the repository. Local rules in `AGENTS.md` survive [updates](../setup.md#updating-the-core). Explain the effect locally because an explicit delegation may still apply when a default changes. Comparing the installed and proposed files can reveal deliberate edits even if the original revision is unavailable.

### Why sequential revisions?

We had to compare files to establish that the [Redzen trials](redzen-trials.md#setup-conditions) predated the default to leave changes uncommitted. A number identifies the installed instructions and licence offline and leads to the [changelog](../CHANGELOG.md). Several revisions can share a date. See [publishing a revision](verification.md#publishing-a-revision).

### Why spell out the licence scope?

In the cartpole-physics trial, `lode-working.LICENSE` was the only licence at the repository root. Our [notice](../LICENSE) credits both projects of origin and leaves the host project and its knowledge under their own terms. We checked the [Lode Coding notice](https://github.com/fjzeit/lode/blob/main/LICENSE) on 17 December 2026.

## Adoption and setup

### Why two routes through setup?

A [new project](../setup.md#new-project) can start with its purpose and a few constraints. An [existing project](../setup.md#existing-project) needs an agreed scope and a decision about which records the assistant may maintain. Only that route includes the initial investigation and the option to draft plans without asking.

Both routes lead to [installation](../setup.md#install-the-shared-files). In the earlier guide, following links could skip local rules and the check for scratch files. Reading straight through could lead to copying before comparison. The guide now puts comparison first. [Updates](../setup.md#updating-the-core) reuse verification without repeating the investigation.

We kept the two routes brief and left unusual cases such as interrupted installations to the assistant’s judgement.

### Who chooses what the assistant maintains?

The project owner decides where to keep existing documentation and which records the assistant may maintain as part of the Lode. A team can use [`docs/handover.md` as its summary](../setup.md#what-to-customise) while keeping signed plans alongside it as evidence of approval. An assistant that assumes it maintains the whole folder could [delete a signed plan](../lode-working.md#close-plans) when the work ends.

[Getting started](../README.md#getting-started) asks owners about existing procedures. [Setup](../setup.md#existing-project) calls for agreement on responsibilities and a [record in `AGENTS.md`](../setup.md#what-to-customise). A duty to document a rule after the [billing tests](../profiles/software.md#maintaining-an-energy-billing-service) pass gives no general authority to reorganise the guide.

The agent can reorganise the Lode and delete completed plans in both new and existing projects. [What to expect](../README.md#what-to-expect) explains this authority and the owner’s option to set exceptions where readers on either route will see it.

### Who decides what sensitive information to keep?

The user does. Financial records may be the point of a private project. A private interview used in a public history raises a different concern. [Raise such questions](../lode-working.md#decide-what-to-keep) while the user can act.

### Why investigate during setup and stop at a report?

[An initial investigation](../setup.md#build-the-initial-lode) can make years of work understandable even if nobody acts on the findings. We dropped the idea of recording only findings that led to action.

The [second Redzen setup](redzen-trials.md#second-setup) found additional risks. The [second cartpole investigation](verification.md#cartpole-physics-setup) found design decisions in a related repository but missed one the first trial found. We check related repositories early and let the agreed scope govern how far to follow a lead.

The assistant takes a preliminary look and [agrees the scope](../setup.md#existing-project) unless the owner already specified it. A large project can start with an overview and a [proposed plan](../setup.md#build-the-initial-lode) for deeper work.

The [first Redzen setup](redzen-trials.md#first-setup) exposed problems that could each require a decision. Users can adopt the method and [decide separately what to pursue](../setup.md#report-to-the-user). Findings need to stand on their own if every proposal is discarded.

### Why rely on automatic discovery?

We chose `AGENTS.md` because automatic discovery is widespread. On 22 December 2026 we checked the defaults. [Codex](https://learn.chatgpt.com/docs/agent-configuration/agents-md), [Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions) and [OpenCode](https://opencode.ai/docs/instructions/) look for it automatically. [Gemini CLI](https://geminicli.com/docs/cli/gemini-md/) defaults to `GEMINI.md`. [Claude Code](https://code.claude.com/docs/en/memory) normally gives a project’s `CLAUDE.md` precedence and skips `AGENTS.md`.

The [restart tests](verification.md#resuming-the-repository-review) began with instructions in context. They tell us little about discovery. A [Gemini CLI user](https://github.com/google-gemini/gemini-cli/issues/28227) reported a missed file on v0.49.0.

The [README](../README.md#what-to-expect) makes the dependency on automatic loading explicit. The [setup report](../setup.md#report-to-the-user) already suggests an unaided restart. A poor answer alone cannot tell us whether the assistant missed the instructions or the Lode lacked the information. Reconsider adding troubleshooting advice if a newcomer misses known work and pointing the assistant to `AGENTS.md` recovers it.

### Why suggest a question in the setup report?

The [report](../setup.md#report-to-the-user) may be [all the user reads](verification.md#piook-setup). One question lets them check [where work stands](verification.md#resuming-the-repository-review) or [trace a finding](verification.md#redzen-retrieval). A new project may have little to check. We keep [full handover tests](verification.md#check-the-handover) with the maintainer procedures.

## Organising project knowledge

### Why call the folder `memory/`?

When using Lode Coding at work, Colin was reluctant to ask colleagues to adopt its `lode/` folder name. We chose the more generic `memory/` so the name would make sense to people unfamiliar with the method. It’s the [default location](../lode-working.md#organise-the-lode-as-it-grows). A project can also use an [existing handover in `docs/`](../setup.md#what-to-customise).

### Why Git and Markdown?

Keeping knowledge alongside the work in Git lets people review changes together and recover earlier versions. Readers should still be able to understand decisions without searching Git history.

[Setup](../setup.md) can initialise Git for any project. The work already present determines which steps apply. A manuscript still needs the [existing project investigation](../setup.md#build-the-initial-lode) even if its first Git repository was created moments ago.

Markdown works with ordinary text tools. When another format serves the material better, such as a CSV for filtering a large table, [link to it and explain it](../lode-working.md#explain-the-topic) to avoid duplication.

### Why link to the Lode from the README?

People browsing a project need a route to its decisions and evidence. Requiring a link everywhere the README appeared ruled out a solution we had already used.

In [Redzen](redzen-trials.md#the-readme-in-the-nuget-package) the relative link worked in the repository but failed in the package, which omitted the Lode. One README giving the source path served both audiences. [Setup](../setup.md#finish-setup) now prefers a link and checks that readers can find the summary.

Projects can also ship a separate README for package users. [NuGet’s `PackageReadmeFile`](https://learn.microsoft.com/en-us/nuget/reference/msbuild-targets#packagereadmefile) names the file inside the package. The project chooses which Markdown file to include.

### When does a link suffice?

Copying a good explanation gives readers a second version to keep current. [Keep a separate entry](../lode-working.md#decide-what-to-keep) when it adds something important. The [longer Redzen Lode](redzen-trials.md#second-setup) recorded how a failed operation could empty an existing file. A link to the constructor alone would leave readers to rediscover that risk.

### Why a short summary and familiar names?

A previous summary led straight to the next trial while the reason for [one core](#why-one-core) was buried in a retired review. Resuming work can succeed even when earlier decisions are hard to find. A [map](../lode-working.md#start-with-the-lode) gives readers a route by subject. Familiar names help across projects. [Split the summary](../setup.md#from-one-file-to-several) when it becomes hard to scan.

### Why keep scratch space separate?

A clean checkout must work without [scratch files](../setup.md#scratch-space). We once put a draft of the core among plans and risked losing it when the plan closed. Keep [deliverables](../lode-working.md#decide-what-to-keep) in their usual locations, including drafts under review.

## Decisions, risks and review

### When does a discrepancy require a pause?

We rejected automatic corrections even when the evidence looked conclusive. A test can show what happens and still leave open what should happen. Preserve both accounts and continue independent work. [Pause work that depends on the choice](../lode-working.md#discuss-discrepancies-before-acting) unless the user has decided or delegated it. Check the scope of any temporary delegation when resuming work.

Agreeing on a remedy and authorising work are separate decisions. The [billing team](../profiles/software.md#maintaining-an-energy-billing-service) authorised saving the tariff rate on new invoice lines only. The summary preserves the test and remedy after the plan closes.

Record [limits on authority](../lode-working.md#leave-the-next-session-a-starting-point) with the permission. A link to the “agreed fix” can still work after someone replaces the proposal. Naming the approved action or linking to a [specific revision](../profiles/research.md) lets the next session proceed within scope without asking again.

### Where should serious warnings appear?

In [piook](verification.md#piook-setup), someone following a link straight to the wiring instructions could miss a warning in the summary or README introduction. A [brief warning beside the instructions](../lode-working.md#keep-the-lode-current-as-you-work) reaches that reader while the evidence stays in one place.

### Why leave changes uncommitted?

Two [Redzen setups](redzen-trials.md#second-setup) interpreted “under version control” differently. One assistant staged the changes and the other committed them. Leaving changes uncommitted gives the user a chance to review them. Staging is optional. Committing requires a request or explicit delegation.

A README link can work locally while the new summary is [missing from a checkout](verification.md#what-reaches-a-checkout). Setup can finish before staging, so the assistant checks visibility in Git and [reports which files to commit together](../setup.md#report-to-the-user). That project-specific advice makes a general reminder in the [README](../README.md#what-to-expect) unnecessary.

### Why protect uncommitted work?

Git can show a deleted file’s last committed version while hiding the loss of a newly added paragraph. The [safeguard](../lode-working.md#protect-uncommitted-work) covers edits and whole files. An assistant can undo its own changes from the current task when it can isolate them safely.

### Why suggest periodic reviews?

Routine upkeep can leave whole topics untouched. An old entry can still be the only record of a decision. A concrete problem can justify a [wider review](../lode-working.md#review-the-lode-periodically). The user chooses how closely to participate and can [delegate routine repairs](../lode-working.md#explore-consequential-choices-before-acting). Grouping non-urgent questions lets the review continue without assuming authority to settle them.

### Who keeps earlier findings current?

Quick, inexpensive recovery of context is a central benefit of maintaining a Lode. In the [billing trials](verification.md#startup-reads-in-codex), 11 of 12 replies to “Where were we up to?” reported rerunning tests. We made [answering from the Lode alone](../lode-working.md#start-with-the-lode) the shared default for recaps. If the record leaves a gap, say what’s missing. Checking Git history or rerunning tests can wait until a task calls for it.

Owners manage outside changes. Once given a task, the assistant should [check relevant evidence](../lode-working.md#start-with-the-lode) and [update the record](../lode-working.md#revise-entries-as-you-learn) as needed. The Lode explains why the importer stayed. A request to retire it calls for checking whether North Street has since switched. A change over time need not mean the earlier account was wrong.

## Plans and handovers

### Why suggest a plan?

The need often emerges mid-conversation. [Offering to draft a plan](../lode-working.md#working-with-plans) gives both collaborators something to refine and a way to resume later.

### Why keep handover details with the work?

Our summary once pointed to a discussion after the plan had moved on to a trial. The summary changed in 22 of the 34 commits from `d6e9be1` to `4dbd968`. At `2e9577e` we stopped repeating the next review question in the summary and linked to the plan instead. Keep the next step in one place. A [handover](../lode-working.md#handovers) checks whether someone else can pick up the work.

### Why keep some plans?

We dropped the proposal to preserve every plan as first approved. Once decisions, reasons and results are recorded by topic, keep a [closed plan](../lode-working.md#close-plans) only if the whole account still helps. On 23 December 2026 we retired seven archived plans in `4dbd968`. The [README review](plans/archive/shorten-readme.md#what-changed) preserves the before-and-after comparison across sections. The [Redzen trials](redzen-trials.md) warranted a permanent record because readers can check the original answers.

We lost the [reason for leaving an upgrade check implicit](verification.md#links-across-core-revisions) when we retired the setup review. We recovered it from Git and kept the core unchanged. Its [guidance on lasting decisions](../lode-working.md#working-with-plans) already covers decisions to leave things as they are.

A closed plan can still link to an open one. For example, by 23 December 2026 we had written the [newcomer exercise](plans/field-trials.md#first-time-adoption) but had yet to try it. The date preserves that distinction. The link lets readers inspect the exercise. [Update affected links](../lode-working.md#authority-within-the-lode) if it moves.
