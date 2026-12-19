# Maintainer summary

Lode Working builds on Lode Coding for software development and extends the method to non-coding projects. The Lode is a body of knowledge that people can consult independently. It also serves as the assistant’s persistent project memory. The assistant maintains it as the work proceeds.

**Current work — 19 December 2026.** [Revision 1](../CHANGELOG.md) is on `main`. The [published tag](https://github.com/colgreen/lode-working/tree/revision-1) matches the local tag at `00daecb`. Cartpole-physics, piook and Redzen have all [adopted the pair locally](plans/trial-adoption.md#current-position). The [method review](lode-method-review-plan.md#field-trial) still has to assess upkeep during ordinary work.

## Map

- [Shared instructions](../lode-working.md) cover collaboration and maintaining the Lode. See [design decisions](#design-decisions) for the reasons behind the guidance.
- [Publishing a revision](#publishing-a-revision) covers numbering, the [changelog](../CHANGELOG.md) and Git tags.
- [Setup](../setup.md) covers adoption. The [billing service](../profiles/software.md#maintaining-an-energy-billing-service) and [railway history](../profiles/research.md#writing-a-railway-history) illustrate the method in different domains.
- [Verification](#verification) covers the setup examples and field trials. The [Redzen trial plan](plans/redzen-field-trial.md#observations) has the detailed comparison of its two setups.
- [Example selection](#example-selection) explains which projects and situations to illustrate.

## Terminology

- **Core** means the shared instructions in `lode-working.md`. A **profile** adds guidance specific to a kind of work.
- **Cognitive ownership** means the user retains the understanding and judgement needed to explain, direct and take responsibility for the work.
- A **workstream** is a body of related work. A **plan** helps us explore, organise and resume that work. A **handover** prepares someone to pick it up.

## Plans

- The [method review](lode-method-review-plan.md#current-position) tracks the setup discussion and the later railway exercise. The [8 December review](repository-review-plan.md) is retained for background.
- The [Redzen field trial](plans/redzen-field-trial.md#current-position) records both first answers. The design and continuity exercises remain open.

## Design decisions

**Who decides whether to adopt Lode Working?** The user needs to weigh the benefit against the upkeep before asking an assistant to set it up. The [README](../README.md#would-lode-working-help-your-project) invites readers to test their existing records against a decision they might revisit. A project may already have a well-maintained knowledge base. The [setup guide](../setup.md#existing-repository) explains how to reuse it if the user chooses to proceed.

**Why one core?** Software and research projects share the same ways of resuming work and keeping knowledge current. Keeping these practices in one place avoids duplication. Profiles explain what to record and how to verify it in each domain.

**Why a local copy?** Rewriting the shared instructions for each project risks losing or distorting important behaviour. An unchanged copy travels with the project and can be compared directly with a newer version. Project rules and explicit exceptions stay in `AGENTS.md` and survive [updates to the core](../setup.md#updating-the-core).

**Why sequential revisions?** The Redzen trials used instructions that predated the default to leave changes uncommitted. Recognising that difference required comparing files. A number lets a reader identify the installed pair offline and find the relevant changes later. A date alone can be ambiguous when several revisions appear on the same day.

**Why spell out the licence scope?** In the cartpole-physics trial, `lode-working.LICENSE` was the only licence file at the repository root. Its [scope and attribution](../LICENSE) identify both projects of origin and clarify that adoption leaves the licensing of the host project and its accumulated knowledge unchanged.

**Why investigate during setup?** An existing project may contain years of useful knowledge even when no further work is planned. [Building the initial Lode](../setup.md#build-the-initial-lode) gives readers an immediate way to understand the project, see how its parts relate and check important claims. A new project can grow from what little is known at the outset.

**Why Markdown by default?** People and assistants can read and edit it with ordinary text tools. Other formats can make particular information easier to use. For example, a large table may be easier to filter as a CSV file. [Link to it and explain it](../lode-working.md#explain-the-subject) so readers can find and interpret it without duplicating the data.

**Why familiar names?** People can move between projects and know where to look for the summary, map, terminology and plans. [Splitting them out individually](../setup.md#from-one-file-to-several) lets a small project start with one file. The assistant can organise subject matter around the work itself.

**Why keep scratch space separate?** A fresh checkout must work without disposable files. [Project-level scratch space](../setup.md#scratch-space) keeps one-off scripts and rough notes outside the Lode so they can be discarded without weakening the safeguards for maintained entries.

**Why leave changes uncommitted?** The user should have the opportunity to review the work before it enters project history. Staging can help with review, so the assistant may stage its own changes while respecting the user’s existing selections. A request to commit or explicit delegation authorises a commit.

**Why protect uncommitted work?** Reviewing a deletion in Git can reveal the last committed version of a file while giving no hint that a newly added paragraph was lost. [The safeguard](../lode-working.md#protect-uncommitted-work) covers edits as well as whole files. An agent can still undo its own changes during a task when it can isolate them safely.

**When does a discrepancy require a pause?** We can describe a disagreement accurately while its resolution remains open. Tell the user what differs and why it matters, drawing attention to urgent findings promptly. [Pause work that depends on a choice](../lode-working.md#discuss-discrepancies-before-acting) so the user can reconsider the underlying decision. Respect explicit delegation and keep changes visible.

**Why suggest periodic reviews?** Routine upkeep can leave whole subjects untouched. An assistant that encounters outdated or duplicated guidance can explain what prompted a [wider review](../lode-working.md#review-the-lode-periodically) and suggest where to start. An old entry may still be the only record of why a decision was made.

**Why suggest a plan?** The need often emerges mid-conversation. A draft gives both collaborators something to refine and a way to resume later. The assistant normally [offers to write one](../lode-working.md#let-plans-evolve) when that benefit becomes apparent.

**Why stop after setup?** The [Redzen findings](plans/redzen-field-trial.md#first-setup) showed how adopting the method could turn into a series of decisions about existing problems. A user should be able to adopt it without taking on any of that work. Initial setup may leave proposals for later consideration. Even if the user discards them all, the Lode should still explain every significant finding.

**Why keep handover details with the work?** A session can cover several workstreams, and each can span many sessions. During this review the summary pointed to a discussion while the plan already pointed to the field trial. Keeping the detailed next step in the plan gives us one place to update it. The summary points there or holds the details itself for work without a plan. A [handover](../lode-working.md#leave-the-next-session-a-starting-point) checks that this is enough for the next person or agent.

**Why keep some plans?** [Plans evolve](../lode-working.md#let-plans-evolve) as we learn. The wider Lode records the reasoning and results throughout, so completed sub-plans can be deleted. A high-level plan can still explain how the parts of a major change fitted together. Git history is supplementary.

The core prompt draws on the original prompt's direct assignment of responsibility and its timing for updates. The non-coding extension preserves dated events when the history is part of the deliverable. [Original Lode Coding prompt](https://github.com/fjzeit/lode/blob/main/prompts/SystemPrompt.txt)

## Publishing a revision

Number the [core](../lode-working.md) and [licence](../LICENSE) as a pair. Advance the number once when publishing changes to either file. Several development commits can contribute to one revision. Changes confined to setup, examples or other documentation leave the number unchanged.

1. Put the next number and date below the title in `lode-working.md`. Use the same wording for the newest heading in the [changelog](../CHANGELOG.md). Explain what adopting projects will notice and any action they should consider.
2. Check both files against a fresh copy. The root [Git attributes](../.gitattributes) keep their line endings at LF so Windows checkout settings preserve the same bytes.
3. When publishing, tag the commit containing the pair and its changelog entry as `revision-1`, `revision-2` and so on. The changelog stays here. Projects copy [just the pair](../setup.md#what-to-copy).

## Verification

**Revision 1.** We checked out the shared files in temporary repositories with `core.autocrlf` both enabled and disabled. Both files matched the originals byte for byte in each case. [Cartpole-physics trial 02](plans/trial-adoption.md#1-cartpole-physics) is the first trial to use the numbered pair.

Six temporary Git repositories exercised the setup examples. The [monthly report](../setup.md#build-the-initial-lode) summary explained the counting rule and linked to the query and test without a plan or next task. The basic and railway summaries gave the next step directly. The billing summary linked to the plan and the plan to the regression test file. Two existing projects kept their own rules and used `docs/handover.md` as the summary, with the core at the root or in `docs/`.

In clean copies of the tracked files, all local links resolved, the core and licence matched the source files byte for byte, and each project’s own licence was preserved. The `/tmp/` rule excluded root scratch files while retaining nested `tmp/` fixtures. The [first Redzen setup](plans/redzen-field-trial.md#first-setup) used `cc90ec1`. The [second](plans/redzen-field-trial.md#second-setup) used `b5329e1` and kept its findings accessible independently of two proposed plans.

### Redzen retrieval

The [two fresh sessions](plans/redzen-field-trial.md#first-answers) illustrate different uses of a Lode. A small worked example helped the first assistant explain why a stream can accept more data after a flush and where test coverage ends. The second assistant followed a warning in the summary to the exact failing input, the cause in the code and an unresolved decision in a proposed plan. We reproduced both behaviours independently. One exchange per setup gives us examples of useful retrieval, with no measure yet of long-term upkeep or time saved.

### piook setup

**19 December 2026.** The setup-only trial used Lode Working `a362466` on piook `2b64f00` in the `lode-working-trial` worktree. The assistant left all changes unstaged and uncommitted. Git could see the new files. The shared instructions and licence matched byte for byte, all 70 internal links resolved and the C sources were unchanged.

**What the Lode added.** The summary kept the map and terminology together in about 410 words. Two subject entries brought the total to about 2,000 words. The receiver entry relates the original installation notes to the current GPIO code. The decoder entry explains how four bits of the search pattern also enter the checksum. We used its instructions to reproduce all eight synthetic cases with a fresh GCC harness on Windows. The decoder accepted the `0xF4` example and rejected the README’s `0xF8` example, each with a valid checksum. The transmitted pattern, live hardware and full Linux build remain unverified.

**Proposals and warnings.** The two proposed plans (about 380 words together) separate a wiring check from a message format check that could use existing recordings. Both findings stand on their own in the subject entries. The summary and README introduction point to the GPIO warning. The [adoption review](plans/trial-adoption.md#2-piook) found that readers going directly to the wiring section could miss it. The final report listed possible hardware damage as the first of two findings, after the setup changes.

**Why lead with serious risks?** Colin read only the final report. We don’t know whether the assistant raised the risk earlier. The [setup guide](../setup.md#finish-setup) now asks the assistant to make the danger clear at the start of the report, even if the user skips every update and link. A proposed plan should highlight the risk and remedy, or explain what evidence is needed to recommend one. Changing the disputed wiring instructions remains a separate decision.

### cartpole-physics setup

**19 December 2026.** Both setups started at cartpole-physics `2dce084`. The same prompt identified the paper in `sharpneat-web` as a read-only reference without mentioning its Lode. Only the guide path changed. Of the [five supplied files](plans/redzen-field-trial.md#what-the-assistant-sees), only `setup.md` differed between `ccda8ce` and `b46ed35`. Both assistants left setup unstaged and uncommitted, copied the shared files byte for byte and left the application, tracked data and website unchanged.

**First setup.** The summary and three subject entries (about 3,100 words) link equations to implementations, experiments to commands and Figures 5 and 6 to their CSVs and R scripts. The notes link to the [paper source](https://github.com/colgreen/sharpneat-web/blob/2c0fe8407a9e7246ef3aa12298f94678c94775ca/public/research/cart-pole/cart-pole-equations.html) and [companion instructions](https://github.com/colgreen/cartpole-physics/blob/33e1f7d7de5d687b2e76be3f9c40690b53bf2575/README.md#reproduce-table-5) at specific revisions. Both links opened without signing in. All 80 local links resolved.

**What the assistant missed.** Asked afterwards, the assistant said it had consulted the HTML, both PNGs and Git history and metadata. It never opened the website’s root `AGENTS.md`, which points to the summary and map. It neither discovered nor used the website’s Lode. The prompt named the repository and directed attention to the paper. The guide at `ccda8ce` covered discovery only in the target repository.

**What changed.** The [README](../README.md#start-a-project) invites users to identify related resources and specify what the assistant may read or change. The [setup guide](../setup.md) asks the assistant to check the entry points of related repositories the user identifies. The assistant uses judgement about which entries to consult and link.

**Second setup.** In `lode-working-trial-02`, the map links to the website’s summary, map and review records at `c4050ce`. The physics entry uses the 12 July decision to explain why hinges may need different damping coefficients. The experiments entry reconciles July’s endpoint test with the later Table 5 criterion. The assistant also spotted the missing November review plan. We checked the cited files, line ranges and headings against the local website revision.

**Comparison.** The second Lode gives the map and terminology their own files. The summary shrank from 430 to 256 words while the six knowledge files total about 3,500 words, excluding the proposed plan. All 120 local links resolved. Both Lodes work without a website checkout. The second map originally included a local Windows path and now uses a link to the GitHub revision. The revised guide worked in this instance. Two runs leave open how consistently assistants will discover a related Lode.

**Why discovery mattered.** The software notes explain the clockwise-positive angle convention. In `sharpneat-web` at `c4050ce`, the 20 July decision in `memory/decisions.md` also explains why the author retained it, including compatibility with published code and data. The 7 December review at `dcf0d30` in `memory/cart-pole-equations.md` records a check on the damping tests. Deliberately substituting the wrong hinge coefficient in a temporary copy made the tests fail as expected. Both records could inform future software changes.

**What the software Lode adds.** The second summary links straight to the explanation in `experiments.md` of why 426 Heun steps pass the older endpoint test but fail the current Table 5 test. We ran both console searches and independently checked Heun against the tracked 1 ms RK4 series. At 426 steps the final error magnitude is 0.00979 rad, but at step 176 the error reaches 0.01547 rad, exceeding the 0.01 rad limit. The current search passes at 1,053 steps and fails at 1,052. The software checkout alone was sufficient for this check. Before setup we reproduced all three Table 5 counts and all six CSVs. Both stored PNGs matched the website copies.

**What a repeat setup can miss.** The first trial found the reason for shortening the second pole in `0b89f69`. The second initially documented the defaults but missed the reason. When preparing the second Lode for adoption, we carried that explanation across along with a worked example and a direct link to the reference data. Both trials explain how changing equation defaults could alter the plots while leaving Table 5 unchanged. The two paper citations also agree. The HTML at `2c0fe84` and `c4050ce` is identical.

**Interpreting the findings.** The Euler energy gain of 0.43918 J at 0.01 s reproduces a limitation already explained in the paper. The Windows demo runs separately. We replayed its sampling loop and confirmed the one-step timestamp error. The configured axes exclude 1,268 of 1,500 cart positions and all 1,500 cart velocities. The rendered chart remains unchecked. The findings stand alone in the first trial’s `outputs.md` and the second’s `plots.md`. Both proposals leave the choice of velocity trace to the user.

## Example selection

Keep examples sparse, fictional and broadly applicable. Choose projects where a decision or source from an earlier stage matters when someone resumes the work. Keep setup snippets usable across projects. Put subject-specific examples in the relevant profile. The core prompt includes one short entry showing a decision and its rationale. Use the field trial to identify where readers need further guidance.
