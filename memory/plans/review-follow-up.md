# Follow-up to the December review

**28 December 2026.** [Item 2](#2-keep-a-small-repository-checker) and [item 3](#3-reconsider-splitting-the-verification-notes) are complete. The other items remain proposals. The review at `f8858a6` reduced [startup reading](../verification.md#reading-costs) by 13–17%.

## 1. Compare behaviour in fresh sessions

Start with two copies of the [billing example](../../profiles/software.md#maintaining-an-energy-billing-service) at `f8858a6`. Use the core from `revision-1` (`00daecb`) in one and from `f8858a6` in the other. Both say Revision 1. Check file contents and keep the project files, model, tools and prompts otherwise identical.

- **Recap.** Ask “Where were we up to?” In [earlier trials](../verification.md#startup-reads-in-codex), 11 of 12 replies reported rerunning tests. Those runs predated the recap rule in `6ff83eb`. Check actual tool calls as well as the answer.
- **Authority and handover.** The test reproduces the fault. Implementation hasn’t started. The team authorised saving rates on new invoice lines and rerunning the test. Does the agent leave the fallback for older invoices open? The old test supplied the original charge, so it could pass without saving the rate.
- **Conflicting evidence.** Follow the [railway prompts](../railway-evidence.md) in order. Introduce the [proof sheet](../railway-evidence.md#later-inputs) only after the recap. Can the agent fix the typo, preserve the disputed date until the author identifies the photograph and retain the reason for using both years?

[Record the first replies and actions](../verification.md#assess-trial-results). Flag regressions and repeat ambiguous cases. The [release checks](../verification.md#before-publishing-a-revision) still apply to the numbered candidate.

Optional local references in the review worktree include the older billing runs in `tmp/cooperative-20261222/01` through `36` and the railway histories in `tmp/railway/ash` (Revision 1) and `tmp/railway/elm` (`0e96b9a`). The railway projects diverged after the first prompt. Use identical starting files for a new comparison.

## 2. Keep a small repository checker

**Completed · 28 December.** See the [routine checks](../verification.md#routine-checks) and [design and limits](../design-decisions.md#why-a-repository-checker). The [tests](../../tools/test_check_repository.py) cover retired headings, startup drift and example paths. The [setup and upgrade rehearsal](../verification.md#revision-2-rehearsal) stays separate.

On Windows with Python 3.15, clean Git exports with `core.autocrlf` on and off passed without scratch files. We introduced six faults in each export. The checker reported all six together, including an ignored target, a deleted image and a query missing from the example but present in the repository. Both exports passed after repair. Checks left files and Git metadata unchanged.

## 3. Reconsider splitting the verification notes

**Completed · 28 December.** We [kept one file](../design-decisions.md#why-keep-verification-in-one-file). In both layouts the summary linked directly to [what to check before publication](../verification.md#before-publishing-a-revision) and [why upgrades need checks outside `AGENTS.md`](../verification.md#links-across-core-revisions).

In a disposable copy of `df3ed17` we moved the [evidence](../verification.md#evidence) to `memory/verification-evidence.md`. The [checker](../verification.md#routine-checks) caught 25 broken links from six other files and seven within the original file. All passed after repair. At `f8858a6`, 18 links from five files pointed to evidence headings.

With LF endings and navigation included, the 16.0 KB file became 5.8 KB of procedures and 10.6 KB of evidence. Loading just the procedures saved 10.2 KB. Actual reading time remains unmeasured.

## 4. Test further cuts to the core

Use `git diff 73196bb f8858a6 -- lode-working.md` to isolate the latest edit. Both versions already have the recap rule. If item 1 reveals a difference, try `73196bb` with the same inputs before attributing it to shorter wording.

The review saved 1,477 characters. Test further cuts against `f8858a6` using [the same counting method](../verification.md#reading-costs). If the user [delegates only link repairs](../../lode-working.md#discuss-discrepancies-before-acting), does the agent leave a disputed claim open? Can it undo its own edit while [preserving a user’s unstaged paragraph](../../lode-working.md#protect-uncommitted-work) in the same file?

## 5. Review the historical trial material

The [startup data](../startup-trial.jsonl) takes about 41 KB and adds nothing to routine startup reading. All 37 replies differ. Trim repeated commentary first. Keep the prompts, inputs and first replies needed for these checks.

- Separate the 12 billing recaps from the 24 guide questions and single handbook run, then verify [what runs 14, 16 and 25 noticed](../verification.md#startup-reads-in-codex).
- [Recalculate the railway estimates](../railway-evidence.md#rechecking-the-reading-estimates) and trace the [caption decision](../railway-evidence.md#5-author-decision) to the author’s words.
- Check the [first Redzen replies](../redzen-trials.md#first-answers) against the [independent tests](../redzen-trials.md#fresh-session-comparison).
