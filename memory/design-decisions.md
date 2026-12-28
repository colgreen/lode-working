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

The [README](../README.md) opens with shared project knowledge. People need to check evidence and question proposals while decisions are still open. Even a mature library with no roadmap may need [an explanation of how it works](../lode-working.md#explain-the-topic), including the behaviours callers rely on. Using decisions as the only example made the Lode sound like a decision log.

In the optimisation example, the proposed change helps with large datasets and hurts with small ones. [Recording that finding](../lode-working.md#revise-entries-as-you-learn) tells readers when to reconsider the optimisation even though the code stayed the same.

The four [first-person examples](../README.md#would-lode-working-help-your-project) let readers recognise problems before judging whether the method would help. The last shows how a documented decision can still go unnoticed. Explain [how the agent finds relevant knowledge](../lode-working.md#start-with-the-lode), who maintains it and what the owner reviews.

Use “AI agent” at entry points such as the instructions link and the dialogue label. Once the context is clear, “agent” matches the [core](../lode-working.md).

Leave operating instructions to the core and [setup guide](../setup.md#existing-project), including how to reuse existing records and [agree who maintains them](#who-chooses-what-the-assistant-maintains). Keep [reading estimates](verification.md#reading-costs) here for maintainers.

### Example selection

Use simple fictional examples where earlier knowledge matters. The [monthly report](../lode-working.md#explain-the-topic) illustrates a rule and its rationale in one entry. Keep setup examples general and specialised examples in the profiles.

Both worked examples in the README concern software, so the introduction also shows how writers can trace conclusions to sources. The [research profile](../profiles/research.md#writing-a-railway-history) develops the railway example.

The [shop importer dialogue](../README.md#how-it-works-in-practice) starts with a feature request so the agent has to raise the migration plan itself. Two teams with identical code might extend different versions if only one plans to retire version 1.

The owner demonstrates cognitive ownership by explaining why the deadline justifies maintaining the feature twice. The updated entry stands on its own. It explains why both versions needed delivery dates, names the last shop on version 1 and [records the objective](../lode-working.md#explain-the-topic) of maintaining one importer.

The [newcomer exercise](plans/field-trials.md#first-time-adoption) asks readers to reassess that choice when new evidence arrives. Revisit the core’s [guidance on discussing trade-offs](../lode-working.md#explore-consequential-choices-before-acting) if owners struggle to explain or challenge decisions in practice.

## Shared instructions and revisions

### Why use the working copy here?

Our [local rules](../AGENTS.md) allow agreed edits to the canonical core. Because we read the working copy [at startup](../setup.md#what-to-customise), even unpublished edits affect the next session. An abbreviated copy could hide problems and understate the reading cost.

### Why one core?

Software and research projects share the same ways of resuming work and keeping knowledge current. A single core avoids duplicating those rules. Profiles explain what to record and verify in each field.

Every session incurs the [cost of reading the core](verification.md#reading-costs), so we put adoption steps in [setup](../setup.md). The exception for drafting a plan during setup stays beside the [usual permission rule](../lode-working.md#working-with-plans). Reviews, plan closure and handovers recur throughout a project. A separate file for those rules would complicate updates and make them easier to miss.

### Why a local copy?

The full core works offline. An early setup guide paraphrased it and omitted the duty to record discoveries when the next action stayed the same. We link to the [guide](../setup.md) in the repository because it needs its companion files.

Local rules in `AGENTS.md` survive [updates](../setup.md#updating-the-core). An explicit delegation may still apply when a default changes. Compare the files even if the original revision is unavailable. [Matching revision numbers can conceal a local rule](verification.md#setup-examples).

### Why sequential revisions?

We had to compare files to establish that the [Redzen trials](redzen-trials.md#setup-conditions) predated the default to leave changes uncommitted. A number identifies the installed instructions and licence offline and leads to the [changelog](../CHANGELOG.md). Several revisions can share a date. See [publishing a revision](verification.md#publishing-a-revision).

### Why spell out the licence scope?

In the cartpole-physics trial, `lode-working.LICENSE` was the only licence at the repository root. Our [notice](../LICENSE) credits both projects of origin and leaves the host project and its knowledge under their own terms. We checked the [Lode Coding notice](https://github.com/fjzeit/lode/blob/main/LICENSE) on 17 December 2026.

## Adoption and setup

### Why two routes through setup?

A [new project](../setup.md#new-project) can start with its purpose and a few constraints. An [existing project](../setup.md#existing-project) needs an agreed scope and a decision about which records the agent may maintain. Only that route includes an initial investigation and permission to draft plans without asking.

Both routes share one [installation sequence](../setup.md#install-the-shared-files) so readers compare files before copying and reach the local rules and scratch file checks. [Updates](../setup.md#updating-the-core) reuse verification without repeating the investigation. Unusual cases such as interrupted installations call for judgement.

### Who chooses what the assistant maintains?

The owner [chooses which existing records the agent maintains](../setup.md#existing-project). Using [`docs/handover.md` as the summary](../setup.md#what-to-customise) gives no authority to [delete a signed plan](../lode-working.md#close-plans) stored beside it. Permission to update the [billing guide](../profiles/software.md#maintaining-an-energy-billing-service) after tests pass covers that change alone.

[What to tell your agent](../README.md#what-to-tell-your-agent) asks about existing review procedures. Record agreed responsibilities in [`AGENTS.md`](../setup.md#what-to-customise). Both setup routes allow the agent to reorganise the Lode and delete completed plans, so [What to expect](../README.md#what-to-expect) explains this authority and the owner’s option to set exceptions.

### Who decides what sensitive information to keep?

The user does. Financial records may be the point of a private project. A private interview used in a public history raises a different concern. [Raise such questions](../lode-working.md#decide-what-to-keep) while the user can act.

### Why investigate during setup and stop at a report?

[An initial investigation](../setup.md#build-the-initial-lode) can make years of work understandable even if nobody acts on the findings. After a preliminary look, [agree the scope](../setup.md#existing-project) unless the owner already specified it. A large project can start with an overview and a proposal for deeper work.

The [second Redzen setup](redzen-trials.md#second-setup) found additional risks. The [second cartpole investigation](verification.md#cartpole-physics-setup) found design decisions in a related repository but missed one the first trial found. Check related repositories early and follow leads within scope.

The [first Redzen setup](redzen-trials.md#first-setup) exposed several problems. A report lets owners [decide separately what to pursue](../setup.md#report-to-the-user). Findings must make sense even if the owner discards every proposal.

### Why rely on automatic discovery?

We chose `AGENTS.md` because automatic discovery is widespread. On 22 December 2026 we checked the defaults. [Codex](https://learn.chatgpt.com/docs/agent-configuration/agents-md), [Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions) and [OpenCode](https://opencode.ai/docs/instructions/) look for it automatically. [Gemini CLI](https://geminicli.com/docs/cli/gemini-md/) defaults to `GEMINI.md`. [Claude Code](https://code.claude.com/docs/en/memory) normally gives a project’s `CLAUDE.md` precedence and skips `AGENTS.md`.

The [restart tests](verification.md#resuming-the-repository-review) tell us little about discovery because the instructions were already in context. A [Gemini CLI user](https://github.com/google-gemini/gemini-cli/issues/28227) reported a missed file on v0.49.0.

The [README](../README.md#what-to-expect) explains the dependency on automatic loading. A poor answer to the [setup report’s question](../setup.md#report-to-the-user) could also reflect a gap in the Lode. Reconsider troubleshooting advice if a newcomer misses known work and pointing the agent to `AGENTS.md` recovers it.

### Why suggest a question in the setup report?

The [report](../setup.md#report-to-the-user) may be [all the user reads](verification.md#piook-setup). One question lets them check [where work stands](verification.md#resuming-the-repository-review) or [trace a finding](redzen-trials.md#fresh-session-comparison). A new project may have little to check. We keep [full handover tests](verification.md#check-the-handover) with the maintainer procedures.

## Organising project knowledge

### Why call the folder `memory/`?

Colin hesitated to ask colleagues to adopt Lode Coding’s `lode/` folder name. We chose [`memory/`](../lode-working.md#organise-the-lode-as-it-grows) so the name would make sense to people unfamiliar with the method. Projects can also reuse an [existing handover in `docs/`](../setup.md#what-to-customise).

### Why Git and Markdown?

Keeping knowledge alongside the work in Git lets people review changes together and recover earlier versions. Decisions should still make sense without Git history.

The work already present determines the [setup route](../setup.md). A manuscript needs an [existing project investigation](../setup.md#build-the-initial-lode) even if setup just created its first Git repository.

Markdown works with ordinary text tools. When another format helps, such as a CSV for filtering a large table, [link to it and explain it](../lode-working.md#explain-the-topic) to avoid duplication.

### Why link to the Lode from the README?

People browsing a project need a route to its decisions and evidence. [Setup](../setup.md#finish-setup) prefers a link and checks that readers can find the summary wherever the README appears. In [Redzen](redzen-trials.md#the-readme-in-the-nuget-package) the link worked in the repository but failed in the package, which omitted the Lode. Giving the source path served both audiences.

Projects can also ship a separate README. The project chooses which Markdown file to include and [NuGet’s `PackageReadmeFile`](https://learn.microsoft.com/en-us/nuget/reference/msbuild-targets#packagereadmefile) names it inside the package.

### When does a link suffice?

Copying a good explanation gives readers a second version to keep current. [Keep a separate entry](../lode-working.md#decide-what-to-keep) when it adds something important. The [longer Redzen Lode](redzen-trials.md#second-setup) recorded how a failed operation could empty an existing file. A link to the constructor alone would leave readers to rediscover that risk.

### Why a short summary and familiar names?

Our summary once led straight to the next trial while the reason for [one core](#why-one-core) was buried in a retired review. A [map](../lode-working.md#start-with-the-lode) gives readers a route by subject. Familiar names help across projects. [Split the summary](../setup.md#from-one-file-to-several) when it becomes hard to scan.

Consider how much readers need at once. We kept [verification procedures](verification.md#procedures) and evidence together because [`AGENTS.md`](../AGENTS.md) leads straight to the routine checks and readers can consult the findings as needed.

### Why keep scratch space separate?

A clean checkout must work without [scratch files](../setup.md#scratch-space). We once put a draft of the core among plans and risked losing it when the plan closed. Keep [deliverables](../lode-working.md#decide-what-to-keep) in their usual locations, including drafts under review.

## Decisions, risks and review

### When does a discrepancy require a pause?

A test can show what happens and still leave open what should happen. Preserve both accounts and continue independent work. [Pause work that depends on the choice](../lode-working.md#discuss-discrepancies-before-acting) unless the user has decided or explicitly delegated it.

Agreeing on a remedy and authorising work are separate decisions. The [billing team](../profiles/software.md#maintaining-an-energy-billing-service) authorised saving rates on new invoice lines. A fallback for older invoices remains open.

A link to the “agreed fix” can still work after the proposal changes. Record the [approved action and its limits](../lode-working.md#leave-the-next-session-a-starting-point) or link to the [approved revision](../profiles/research.md). Recheck temporary delegations when resuming work.

### Where should serious warnings appear?

In [piook](verification.md#piook-setup), someone following a link straight to the wiring instructions could miss a warning in the summary or README introduction. A [brief warning beside the instructions](../lode-working.md#keep-the-lode-current-as-you-work) reaches that reader while the evidence stays in one place.

### Why leave changes uncommitted?

Two [Redzen setups](redzen-trials.md#second-setup) interpreted “under version control” differently. One assistant staged the changes and the other committed them. To give the user time to review, [commits require a request or explicit delegation](../lode-working.md#protect-uncommitted-work). Staging is optional.

A README link can work locally while the summary is [missing from a checkout](verification.md#what-reaches-a-checkout). Setup can finish before staging, so the agent checks visibility in Git. The [setup report](../setup.md#report-to-the-user) can name the exact files to commit together, making a general [README](../README.md#what-to-expect) reminder unnecessary.

### Why protect uncommitted work?

Git can show a deleted file’s last committed version while hiding the loss of a newly added paragraph. The [safeguard](../lode-working.md#protect-uncommitted-work) covers edits and whole files. An assistant can undo its own changes from the current task when it can isolate them safely.

### Why suggest periodic reviews?

Routine upkeep can miss whole topics. A [wider review](../lode-working.md#review-the-lode-periodically) should include rarely visited entries, which may hold the only record of a decision. The user can [delegate routine repairs](../lode-working.md#explore-consequential-choices-before-acting). Group non-urgent questions so independent work can continue.

### Who keeps earlier findings current?

In the [billing trials](verification.md#startup-reads-in-codex), assistants routinely reported rerunning tests when asked for a recap. To keep recaps quick, [answer from the Lode alone](../lode-working.md#start-with-the-lode) and flag gaps.

Owners manage outside changes. When given a task, the assistant [checks relevant evidence](../lode-working.md#start-with-the-lode) and [updates the record](../lode-working.md#revise-entries-as-you-learn). The Lode explains [why the team kept version 1](../README.md#how-it-works-in-practice). Before retiring it, check whether North Street has since switched. A later change can leave the original reasoning sound.

## Plans and handovers

### Why suggest a plan?

The need often emerges mid-conversation. [Offering to draft a plan](../lode-working.md#working-with-plans) gives both collaborators something to refine and a way to resume later.

### Why keep handover details with the work?

Our summary once pointed to a discussion after the plan had moved on to a trial. When there’s a plan, keep the [next step](../lode-working.md#leave-the-next-session-a-starting-point) there and link to it from the summary. A [handover](../lode-working.md#handovers) checks whether someone else can pick up the work.

### Why keep some plans?

Once decisions, reasons and results are recorded by topic, keep a [closed plan](../lode-working.md#close-plans) only if the whole account still helps. The [README review](plans/archive/shorten-readme.md#what-changed) preserves the before-and-after comparison across sections. Its [checks](plans/archive/shorten-readme.md#checks) distinguish completed work from the proposed newcomer exercise. We kept the [original Redzen answers](redzen-trials.md#first-answers) so readers can check our conclusions.

We lost the [reason for leaving an upgrade check implicit](verification.md#links-across-core-revisions) when we retired the setup review. We recovered it from Git. The core’s [guidance on lasting decisions](../lode-working.md#working-with-plans) already covers decisions to leave things as they are.
