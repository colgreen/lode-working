# Verification

## Routine checks

Use the checks relevant to the change. Note any gaps when reporting the result.

- Review the diff, new files and whitespace. Check local links and headings, including links into moved material. Follow changed links to see whether the destination answers the question the label suggests.
- Compare affected guidance in the [README](../README.md), [setup guide](../setup.md) and [core](../lode-working.md). Check both [software](../profiles/software.md) and [research](../profiles/research.md) examples against the sample `AGENTS.md`. Resolve example paths from the files they illustrate.
- When a rule changes, try a case where it matters. For example, would an assistant asked to tidy the Lode repair a broken link while leaving a disputed claim open?

## Before publishing a revision

- Repeat the routine checks. Compare the core and licence with the previous tag. Match the core’s revision number and date to the newest [changelog](../CHANGELOG.md) heading. Check that the entry explains the changes and that the [licence and attribution](../LICENSE) are intact.
- Check out the release candidate with `core.autocrlf` enabled and disabled. This repository’s [Git attributes](../.gitattributes) should preserve both files byte for byte.
- Try [setup](../setup.md) in new and existing projects. Verify both copies, allowing only LF/CRLF differences. Check that local rules and licences survive. From a clean checkout, [test the handover](../setup.md#check-the-handover) and any changed behaviour.

## Reading costs

**20 December 2026.** Splitting the [maintainer summary](summary.md) reduced it from 2,692 to 491 words at the time of the split. Including `AGENTS.md`, the estimated reading cost fell from 4,946 to 1,149 tokens.

In adopting projects, each session reads the [core](../lode-working.md). Revision 1 contained 2,053 words. The December draft grew to 2,146 words before editing brought it down to 1,745, saving roughly 530 tokens per full read. These estimates use four characters per token with LF endings. The [fresh-session exercises](lode-method-review-plan.md#later-checks) can test whether the shorter wording affects retrieval, upkeep or user effort.

## Setup examples

**Revision 1.** We checked out the shared files in temporary repositories with `core.autocrlf` both enabled and disabled. Both files matched the originals byte for byte in each case. [Cartpole-physics trial 02](plans/archive/trial-adoption.md#1-cartpole-physics) is the first trial to use the numbered pair.

**Line endings in adopting projects.** In a temporary repository with `core.autocrlf=true`, checkout converted both copied files to CRLF. The [setup check](../setup.md#finish-setup) compares the text after converting only CRLF to LF. This accepted the checkout and caught changed wording, trailing spaces and a missing final newline. In the same test, `git diff --no-index --ignore-cr-at-eol` overlooked the loss of the final newline.

Six temporary Git repositories exercised the setup examples. The [monthly report](../setup.md#build-the-initial-lode) summary explained the counting rule and linked to the query and test without a plan or next task. The basic and railway summaries gave the next step directly. The billing summary linked to the plan and the plan to the regression test file. Two existing projects kept their own rules and used `docs/handover.md` as the summary, with the core at the root or in `docs/`.

In clean copies of the tracked files, all local links resolved, the core and licence matched the source files byte for byte, and each project’s own licence was preserved. The `/tmp/` rule excluded root scratch files while retaining nested `tmp/` fixtures. The [first Redzen setup](plans/redzen-field-trial.md#first-setup) used `cc90ec1`. The [second](plans/redzen-field-trial.md#second-setup) used `b5329e1` and kept its findings accessible independently of two proposed plans.

## Redzen retrieval

The [two fresh sessions](plans/redzen-field-trial.md#first-answers) illustrate different uses of a Lode. A small worked example helped the first assistant explain why a stream can accept more data after a flush and where test coverage ends. The second assistant followed a warning in the summary to the exact failing input, the cause in the code and an unresolved decision in a proposed plan. We reproduced both behaviours independently. One exchange per setup gives us examples of useful retrieval, with no measure yet of long-term upkeep or time saved.

## piook setup

**19 December 2026.** The setup-only trial used Lode Working `a362466` on piook `2b64f00` in the `lode-working-trial` worktree. The assistant left all changes unstaged and uncommitted. Git could see the new files. The shared instructions and licence matched byte for byte, all 70 internal links resolved and the C sources were unchanged.

**What the Lode added.** The summary kept the map and terminology together in about 410 words. Two subject entries brought the total to about 2,000 words. The receiver entry relates the original installation notes to the current GPIO code. The decoder entry explains how four bits of the search pattern also enter the checksum. We used its instructions to reproduce all eight synthetic cases with a fresh GCC harness on Windows. The decoder accepted the `0xF4` example and rejected the README’s `0xF8` example, each with a valid checksum. The transmitted pattern, live hardware and full Linux build remain unverified.

**Proposals and warnings.** The two proposed plans (about 380 words together) separate a wiring check from a message format check that could use existing recordings. Both findings stand on their own in the subject entries. The summary and README introduction point to the GPIO warning. The [adoption review](plans/archive/trial-adoption.md#2-piook) found that readers going directly to the wiring section could miss it. The final report listed possible hardware damage as the first of two findings, after the setup changes.

**Why lead with serious risks?** Colin read only the final report. We don’t know whether the assistant raised the risk earlier. The [setup guide](../setup.md#finish-setup) now asks the assistant to make the danger clear at the start of the report, even if the user skips every update and link. A proposed plan should highlight the risk and remedy, or explain what evidence is needed to recommend one. Changing the disputed wiring instructions remains a separate decision.

## cartpole-physics setup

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
