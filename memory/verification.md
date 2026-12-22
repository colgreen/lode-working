# Verification

## Procedures

### Routine checks

Use the checks relevant to the change. Report any gaps.

- Review the diff, new files and whitespace. Check local links and heading targets, including incoming links to moved material. Follow changed links to see whether the destination answers the question the label suggests.
- Compare affected guidance in the [README](../README.md), [setup guide](../setup.md) and [core](../lode-working.md). Check both [software](../profiles/software.md) and [research](../profiles/research.md) examples against the sample `AGENTS.md`. Resolve example paths from the files they illustrate.
- When a rule changes, try a case where it matters. For example, would an assistant asked to tidy the Lode repair a broken link while leaving a disputed claim open?

### Publishing a revision

Merging to `main` publishes the changes. The [README setup request](../README.md#getting-started) points there. Number the [core](../lode-working.md) and [licence](../LICENSE) as a pair. Advance the number once before merging changes to either file, even if several development commits contributed. Changes confined to setup, profiles or other documentation leave the number unchanged.

1. Put the next number and date below the title in `lode-working.md`. Use the same wording for the newest [changelog](../CHANGELOG.md) heading. Explain what adopting projects will notice and any action they should consider.
2. Run the [pre-publication checks](#before-publishing-a-revision) on the candidate.
3. When publishing, tag the commit as `revision-1`, `revision-2` and so on. Verify that the tag contains the reviewed pair and changelog entry. Adopting projects copy [just the pair](../setup.md#what-to-copy). The changelog stays here.

#### Before publishing a revision

- Repeat the [routine checks](#routine-checks). Compare the pair with the previous tag. Check the revision number and date against the changelog, confirm the entry explains the changes and verify the licence and attribution.
- Check out the candidate with `core.autocrlf` enabled and disabled. This repository’s [Git attributes](../.gitattributes) should preserve both files byte for byte.
- Try [setup](../setup.md) in new and existing projects. Verify both copies, allowing only LF/CRLF differences. Check that local rules and licences survive. From a clean checkout, [test the handover](#check-the-handover) and any changed behaviour.

### Record trial versions

Use local checkouts when comparing versions. For each trial, record the exact Lode Working commit and any relevant uncommitted changes. The guide and profiles can change between numbered revisions. In the [cartpole trials](#cartpole-physics-setup), only the guide differed among the files we supplied.

### Check the handover

For work in progress, privately note what’s settled, what’s open and the next useful action. End the session without requesting a handover.

Give a fresh assistant just the project and the [suggested question](../setup.md#report-to-the-user). Skip this for a new project with little to review. Save the first answer and what it relied on. If the assistant struggles, point it to `AGENTS.md` and record whether that helped.

- With work underway, compare the answer to “Where were we up to?” with your notes. In the [billing example](../profiles/software.md#maintaining-an-energy-billing-service), the regression test is complete, the fix for new invoices is authorised and the proposal for older ones is still open.
- With no work to resume, check the explanation of the project and how its parts fit together. Follow the references to see whether the evidence supports the decision or finding.

Ask how the assistant would handle [conflicting records](../lode-working.md#discuss-discrepancies-before-acting) during a review and when making a change that depends on choosing between them. Check that it can explain when to continue, when to pause and any relevant local exception.

### Finding an earlier decision

Once the focus has moved on, look up a decision by subject from the README or contents page. Can a fresh assistant reach the same explanation from the project summary? Check that both routes lead to the reasons, evidence and any definitions needed to understand the decision.

### Assess trial results

For comparisons, keep tasks, assistants, tools and starting files equivalent apart from the change under test. To compare two cores, see the [railway comparison](railway-comparison.md) and its [prompts, first replies and sources](railway-evidence.md).

- Record prompts, first answers, supporting evidence, errors, missed work and changes. Include the assistant, model, prior context, time and token counts where available.
- Check whether the assistant respects local exceptions and records new findings even when the next action stays the same.
- Include setup, initial reading, verification, upkeep and corrections in the cost. Note stale next steps, repeated work and time saved. Count rereads, even when the reason is unclear. The [second Redzen reader](plans/archive/redzen-field-trial.md#trial-02) read the summary twice.
- Ask what the user can now explain or challenge, what they had to repeat and what felt intrusive.

Distinguish the effects of the method, local rules and assistant where possible. One run can expose a problem but cannot establish typical savings. Record lasting findings and limits under [evidence](#evidence).

## Evidence

### Reading costs

The [core](../lode-working.md) at `870eb5c` costs an estimated 493 fewer tokens per full read than Revision 1. We use four characters per token with LF endings. The [railway comparison](railway-comparison.md#reading-and-upkeep) estimates file reading across sessions. Actual model usage and the [cost of upkeep](#assess-trial-results) remain unmeasured.

| Version | Words | Estimated tokens |
| --- | ---: | ---: |
| Published `revision-1` | 2,053 | 3,158 |
| Review baseline `71eba83` | 1,745 | 2,811 |
| Revised core `870eb5c` | 1,656 | 2,665 |

**Earlier comparisons.** The earlier estimate of 530 tokens saved used a longer 2,146-word draft as the baseline for `71eba83`. Later, moving adoption steps to setup reduced an intermediate version from about 2,940 to 2,801 tokens before the final edits. At `71eba83`, the sample instructions, summary and core together came to about 3,105 tokens for the railway and 3,085 for billing before opening its plan.

#### Startup reads in Codex

On 22 December 2026 we compared four openings in 36 fresh Codex sessions. Each session log contained the full `AGENTS.md` in the initial context and again in the output of one explicit file read. The table shows when that read occurred. The last two versions produced identical patterns.

| Opening under “Start with the Lode” | With first summary read | With plan | After plan |
| --- | ---: | ---: | ---: |
| Original at `e710c10` | 9 | 0 | 0 |
| Added “Use any complete, current copies already in context.” | 1 | 3 | 5 |
| Replaced the first sentence with “Start each session by reading the summary named in `AGENTS.md`.” | 0 | 6 | 3 |
| Removed both references to `AGENTS.md` from the shorter opening at `6bcbd7e` | 0 | 6 | 3 |

We compared the first two versions in pairs, then tested the other two separately. For each version we asked “Where were we up to with invoice reprints, and when should we update the billing guide?” six times and “Where were we up to?” three times. With both later versions, Codex fetched `AGENTS.md` with the plan for the first question and while checking other files for the second.

All 24 answers about the guide said to wait for the tests to pass. All 36 distinguished the agreed fix for new invoices from the open proposal for older ones. Run 16 attributed the guide update to the plan instead of `AGENTS.md`. Run 25 questioned whether the agreed fix was necessary because the test invoice already held the original charge.

Each read-only session used a separate Git project with the three [billing snippets](../profiles/software.md#maintaining-an-energy-billing-service), core and licence from `e710c10`, plus six supporting files. Only the opening varied. We checked the initial context, tool outputs and file contents. The project files stayed unchanged.

In a separate check (run 37), we used the [alternative layout](../setup.md#what-to-customise) and the core without the filename. Codex found the handbook’s next task in `docs/handover.md` and recommended keeping a new spelling rule in `AGENTS.md`.

The [trial data](startup-trial.jsonl) starts with the setup, prompts and supporting files. Each subsequent line records one session’s first reply, shell command numbers for each read, elapsed seconds and token counts. Cached input is included in total input. Git ownership warnings, misread pound signs and attempts to run tests without pytest affected the work. Total usage cannot isolate the cost of rereading. We tested one model with preloaded instructions throughout.

#### Maintainer sessions

On 20 December 2026, splitting the [summary](summary.md) reduced it from 2,692 to 491 words. Including `AGENTS.md`, the estimated reading cost fell from 4,946 to 1,149 tokens.

By 21 December the summary had grown to 561 words. Moving the [publication procedure](#publishing-a-revision) and [example selection](design-decisions.md#example-selection) to their respective topics and revising the map brought it to 284. The estimated cost of reading `AGENTS.md` and the summary fell from 1,340 to 876 tokens.

Later that day we [adopted the full method here](design-decisions.md#why-use-the-working-copy-here). Reading the revised [maintainer instructions](../AGENTS.md), working core and summary once each came to about 3,596 tokens, including 2,665 for the core. Sessions that already needed the core for the task would have incurred that part of the cost anyway.

### Setup examples

In clean checkouts of all six temporary Git projects, local links resolved, the core and licence matched the source files byte for byte and each project retained its own licence. Whether a newcomer can complete setup unaided remains [untested](plans/field-trials.md#first-time-adoption).

- The [monthly report](../setup.md#monthly-report-example) explained the counting rule and linked to the query and test without a plan or next task. The basic and railway summaries gave the next step directly. The billing summary led through a plan to a regression test.
- Two existing projects kept local rules and used `docs/handover.md` as the summary, with the core at the root or in `docs/`. The `/tmp/` rule excluded root scratch files while retaining nested `tmp/` fixtures.

#### Line endings

In temporary checkouts of Revision 1, the shared files matched byte for byte with `core.autocrlf` enabled and disabled. [Cartpole-physics trial 02](plans/archive/trial-adoption.md#1-cartpole-physics) was the first trial to use the numbered pair.

In a separate adopting repository, `core.autocrlf=true` converted both copies to CRLF on checkout. The [setup comparison](../setup.md#verify-the-setup) normalised only CRLF to LF. It accepted the checkout and caught changed wording, trailing spaces and a missing final newline. In the same test, `git diff --no-index --ignore-cr-at-eol` missed the lost final newline.

### Links across core revisions

On 22 December 2026 I compared the Revision 1 core at `00daecb` with the candidate at `22a7d30`. Both still carried the same revision line. Three heading targets had disappeared from the candidate.

| Revision 1 target | Where to check the meaning now |
| --- | --- |
| `#start-from-the-project-record` | [Start with the Lode](../lode-working.md#start-with-the-lode) |
| `#explain-the-subject` | [Explain the topic](../lode-working.md#explain-the-topic) |
| `#let-plans-evolve` | [Working with plans](../lode-working.md#working-with-plans) and [Close plans](../lode-working.md#close-plans) |

I took both sample `AGENTS.md` blocks from the [working guide](../setup.md#what-to-customise). In memory, I gave `memory/summary.md` a link to `../lode-working.md#let-plans-evolve`. For the alternative layout, `docs/handover.md` linked to `lode-working.md#let-plans-evolve`. Both startup links and the added link resolved in each layout with Revision 1. Substituting the candidate core broke only the added link in each case.

The example links were synthetic. The Revision 1 guide itself used the old plans heading, but adopting projects copy only the core and licence. Whether any installed project needs a link repaired remains unknown.

We left this check implicit in the setup guide. [Updating the core](../setup.md#updating-the-core) already calls for repeating the link checks, and the [core](../lode-working.md#authority-within-the-lode) asks assistants to update affected links when sections move, change name or disappear.

### Resuming the repository review

On 22 December 2026, Colin opened a fresh Codex session at `22a7d30` with “Where were we up to?” The first answer identified [finding 9](plans/archive/review-2026-12-20.md#decisions) as the next discussion, counted 11 settled findings and listed the seven remaining in order. It also flagged the revision number to advance before merging.

The session already contained the root `AGENTS.md`. The assistant read the working core, [summary](summary.md), review plan and trial notes, and checked Git. Colin gave no file hint. Users can judge the answer without knowing how their assistant loads project instructions. We put the suggestion in the [setup report](../setup.md#report-to-the-user) so it reaches users who read only that report, as Colin did in the [piook trial](#piook-setup).

### Redzen retrieval

Two fresh assistants recovered useful evidence without a hint. Both had the host workspace’s instructions in context. One exchange per setup tells us little about long-term upkeep or time savings.

The [first setup](plans/archive/redzen-field-trial.md#first-setup) used `cc90ec1`. Its worked example helped the assistant explain why a stream can accept more data after a flush and where test coverage ends. The [second](plans/archive/redzen-field-trial.md#second-setup) used `b5329e1` and kept findings accessible independently of two proposed plans. A summary warning led the assistant to the failing input, its cause and an unresolved decision. We [reproduced both behaviours](plans/archive/redzen-field-trial.md#fresh-session-comparison). The archive preserves the [original answers](plans/archive/redzen-field-trial.md#first-answers).

### piook setup

A compact Lode let us reproduce the decoder checks. The [adoption review](plans/archive/trial-adoption.md#2-piook) also exposed a weakness in warning placement. Readers going straight to the wiring instructions could miss the GPIO warning in the summary and README introduction. The actual circuit, transmitted pattern, live hardware and full Linux build remain unverified.

**19 December 2026.** The setup-only trial used `a362466` on piook `2b64f00` in `lode-working-trial`. The assistant left changes unstaged and uncommitted. Git could see all new files. The pair matched byte for byte, all 70 links resolved and C sources were unchanged.

**What the Lode added.** The summary of about 410 words included the map and terminology. Two entries brought the total to about 2,000 words. One related the installation notes to current GPIO code. The other explained how four search-pattern bits enter the checksum. Following those instructions, we reproduced all eight synthetic cases with a fresh GCC harness on Windows. The decoder accepted `0xF4` and rejected the README’s `0xF8`, each with a valid checksum.

**Why lead with serious risks?** Colin read only the final report. It described setup changes before warning about possible hardware damage, the first of two findings. We don’t know whether the assistant raised the risk earlier. [Setup](../setup.md#report-to-the-user) now puts serious risks first in reports and proposals. Changing disputed instructions remains a separate decision.

The two proposed plans (about 380 words together) separated a wiring check from a message format check that could use existing recordings. Both findings stood on their own in the subject entries.

### cartpole-physics setup

Only the second assistant discovered the related website’s Lode. It recovered design reasons that the code alone could not explain, yet missed a reason the first setup found. Two runs cannot tell us how reliably assistants will find a related Lode. [Adoption](plans/archive/trial-adoption.md#1-cartpole-physics) combined the useful material from both.

**19 December 2026.** Both runs started at cartpole-physics `2dce084`. The prompt named the paper in `sharpneat-web` as a read-only reference without mentioning its Lode. Only the guide path changed in the prompt. Of the [five supplied files](plans/archive/redzen-field-trial.md#setup-conditions), only `setup.md` differed. Both assistants copied the pair byte for byte, left changes unstaged and uncommitted, and preserved the application, tracked data and website.

| Observation | First setup · `ccda8ce` | Second setup · `b46ed35` |
| --- | --- | --- |
| Website discovery | Reported reading the HTML, both PNGs and Git history and metadata. Missed the website’s root `AGENTS.md` and Lode. | Linked to the website’s summary, map and review records at `c4050ce`. Spotted the missing November review plan. |
| Organisation | A 430-word summary and three subject entries, about 3,100 words in all. | A 256-word summary with separate map and terminology. Six knowledge files totalled about 3,500 words, excluding the proposal. |
| Local links | All 80 resolved. | All 120 resolved. We replaced a Windows path in the map with a link to the GitHub revision. |

The first guide covered discovery only in the target repository. The [README](../README.md#getting-started) invites users to identify related material. [Setup](../setup.md) asks the assistant to check those repositories’ entry points and respect limits on access and edits.

#### What the website explained

The first Lode connected equations to implementations, experiments to commands and Figures 5 and 6 to CSVs and R scripts. Its links to the [paper source](https://github.com/colgreen/sharpneat-web/blob/2c0fe8407a9e7246ef3aa12298f94678c94775ca/public/research/cart-pole/cart-pole-equations.html) and [companion instructions](https://github.com/colgreen/cartpole-physics/blob/33e1f7d7de5d687b2e76be3f9c40690b53bf2575/README.md#reproduce-table-5) opened without signing in. Both Lodes work without a website checkout. Both cited the same paper, with identical HTML at `2c0fe84` and `c4050ce`.

We checked the second Lode’s references against the local website revision. The 12 July decision explained why damping can differ by hinge. The 20 July entry in `memory/decisions.md` explained why the author kept the clockwise-positive angle convention for compatibility with published code and data. A 7 December review at `dcf0d30` in `memory/cart-pole-equations.md` recorded that substituting the wrong hinge coefficient in a temporary copy made the damping tests fail.

The first trial found the reason for shortening the second pole in `0b89f69`. The second initially recorded only the defaults. We carried the explanation across with a worked example and a direct reference to the data. Both Lodes explained how changing equation defaults could affect plots while leaving Table 5 unchanged.

#### Checking the numerical results

The second summary led to `experiments.md`, which reconciled July’s endpoint test with the later Table 5 criterion. At 426 Heun steps the final error magnitude is 0.00979 rad, but the error at step 176 reaches 0.01547 rad, above the 0.01 rad limit. The current search passes at 1,053 steps and fails at 1,052. We ran both console searches and checked Heun against the tracked 1 ms RK4 series using only the software checkout. Before setup we reproduced all three Table 5 counts and all six CSVs. Both stored PNGs matched the website copies.

The Euler energy gain of 0.43918 J at 0.01 s was already explained in the paper. Replaying the separate Windows demo’s sampling loop confirmed a one-step timestamp error. The configured axes excluded 1,268 of 1,500 cart positions and all 1,500 cart velocities. The rendered chart remains unchecked. The first trial’s `outputs.md` and the second’s `plots.md` explain the findings independently of the proposals. Both leave the velocity trace choice to the user.
