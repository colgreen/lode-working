# Maintainer summary

Lode Working builds on Lode Coding for software development and extends the method to non-coding projects. The Lode is a body of knowledge that people can consult independently. It also serves as the assistant’s persistent project memory. The assistant maintains it as the work proceeds.

**Current work — 19 December 2026.** The revised method is on `docs/project-memory-and-plan` and has yet to merge into `main`. The [initial setup guidance](../setup.md#build-the-initial-lode) has changed since `4a06c18`. The [Redzen field trial](plans/redzen-field-trial.md#current-position) will use the revised guidance. Work in Redzen has yet to begin.

## Map

- [Shared instructions](../lode-working.md) cover collaboration and maintaining the Lode. See [design decisions](#design-decisions) for the reasons behind the guidance.
- [Setup](../setup.md) covers adoption. The [billing service](../profiles/software.md#maintaining-an-energy-billing-service) and [railway history](../profiles/research.md#writing-a-railway-history) illustrate the method in different domains.
- [Verification](#verification) covers the setup checks. The [Redzen trial plan](plans/redzen-field-trial.md#observations) is where we’ll record experience using the method.
- [Example selection](#example-selection) explains which projects and situations to illustrate.

## Terminology

- **Core** means the shared instructions in `lode-working.md`. A **profile** adds guidance specific to a kind of work.
- **Cognitive ownership** means the user retains the understanding and judgement needed to explain, direct and take responsibility for the work.
- A **workstream** is a body of related work. A **plan** helps us explore, organise and resume that work. A **handover** prepares someone to pick it up.

## Plans

- [Redzen field trial](plans/redzen-field-trial.md#current-position) is the current focus. Its evaluation stays here while the development work takes place in Redzen.
- The [method review](lode-method-review-plan.md#current-position) tracks the wider evaluation, including the later railway exercise. The [8 December review](repository-review-plan.md) is retained for background.

## Design decisions

**Why one core?** Software and research projects share the same ways of resuming work and keeping knowledge current. Keeping these practices in one place avoids duplication. Profiles explain what to record and how to verify it in each domain.

**Why a local copy?** Rewriting the shared instructions for each project risks losing or distorting important behaviour. An unchanged copy travels with the project and can be compared directly with a newer version. Project rules and explicit exceptions stay in `AGENTS.md` and survive [updates to the core](../setup.md#updating-the-core).

**Why investigate during setup?** An existing project may contain years of useful knowledge even when no further work is planned. [Building the initial Lode](../setup.md#build-the-initial-lode) gives readers an immediate way to understand the project, see how its parts relate and check important claims. A new project can grow from what little is known at the outset.

**Why Markdown by default?** People and assistants can read and edit it with ordinary text tools. Other formats can make particular information easier to use. For example, a large table may be easier to filter as a CSV file. [Link to it and explain it](../lode-working.md#explain-the-subject) so readers can find and interpret it without duplicating the data.

**Why familiar names?** People can move between projects and know where to look for the summary, map, terminology and plans. [Splitting them out individually](../setup.md#from-one-file-to-several) lets a small project start with one file. The assistant can organise subject matter around the work itself.

**Why keep scratch space separate?** A fresh checkout must work without disposable files. [Project-level scratch space](../setup.md#scratch-space) keeps one-off scripts and rough notes outside the Lode so they can be discarded without weakening the safeguards for maintained entries.

**Why protect uncommitted work?** Reviewing a deletion in Git can reveal the last committed version of a file while giving no hint that a newly added paragraph was lost. [The safeguard](../lode-working.md#protect-uncommitted-work) covers edits as well as whole files. An agent can still undo its own changes during a task when it can isolate them safely.

**Why discuss discrepancies?** Even an obvious correction may prompt a better decision. [Raise concerns](../lode-working.md#explore-consequential-choices-before-acting) and [discuss discrepancies](../lode-working.md#discuss-discrepancies-before-acting) before resolving them. Respect explicit delegation and keep changes visible.

**Why suggest periodic reviews?** Routine upkeep can leave whole subjects untouched. An assistant that encounters outdated or duplicated guidance can explain what prompted a [wider review](../lode-working.md#review-the-lode-periodically) and suggest where to start. An old entry may still be the only record of why a decision was made.

**Why suggest a plan?** The need often emerges mid-conversation. A draft gives both collaborators something to refine and a way to resume later. The assistant [offers to write one](../lode-working.md#let-plans-evolve) when that benefit becomes apparent, so the user can decide whether it would help.

**Why keep handover details with the work?** A session can cover several workstreams, and each can span many sessions. During this review the summary pointed to a discussion while the plan already pointed to the field trial. Keeping the detailed next step in the plan gives us one place to update it. The summary points there or holds the details itself for work without a plan. A [handover](../lode-working.md#leave-the-next-session-a-starting-point) checks that this is enough for the next person or agent.

**Why keep some plans?** [Plans evolve](../lode-working.md#let-plans-evolve) as we learn. The wider Lode records the reasoning and results throughout, so completed sub-plans can be deleted. A high-level plan can still explain how the parts of a major change fitted together. Git history is supplementary.

The core prompt draws on the original prompt's direct assignment of responsibility and its timing for updates. The non-coding extension preserves dated events when the history is part of the deliverable. [Original Lode Coding prompt](https://github.com/fjzeit/lode/blob/main/prompts/SystemPrompt.txt)

## Verification

Six temporary Git repositories exercised the setup examples. The [monthly report](../setup.md#build-the-initial-lode) summary explained the counting rule and linked to the query and test without a plan or next task. The basic and railway summaries gave the next step directly. The billing summary linked to the plan and the plan to the regression test file. Two existing projects kept their own rules and used `docs/handover.md` as the summary, with the core at the root or in `docs/`.

In clean copies of the tracked files, all local links resolved, the core and licence matched the source files byte for byte, and each project’s own licence was preserved. The `/tmp/` rule excluded root scratch files while retaining nested `tmp/` fixtures. We checked that the [five setup files](plans/redzen-field-trial.md#what-the-assistant-sees) in the separate trial folder matched the revised working files and that their local links worked in isolation. The field trial will test unaided use.

## Example selection

Keep examples sparse, fictional and broadly applicable. Choose projects where a decision or source from an earlier stage matters when someone resumes the work. Keep setup snippets usable across projects. Put subject-specific examples in the relevant profile. The core prompt includes one short entry showing a decision and its rationale. Use the field trial to identify where readers need further guidance.
