# Follow-up to the December review

**28 December 2026.** Items 1–3 are complete. [Further cuts](#4-test-further-cuts-to-the-core) and [reviewing historical evidence](#5-review-the-historical-trial-material) remain proposals. The review at `f8858a6` reduced [startup reading](../verification.md#reading-costs) by 13–17%.

## 1. Compare behaviour in fresh sessions

**Completed · 28 December.** The [comparison](../core-comparison.md) covers the published core, the draft and two intermediate versions. The [first replies and actions](../core-trials.jsonl) cover 28 fresh sessions.

- All 12 [billing recaps](../core-comparison.md#billing) distinguished the agreed fix from the open fallback. All six agents without the recap rule reran tests. None of the six with it did.
- All eight [proofreaders](../core-comparison.md#what-the-author-heard) corrected the typo and preserved the disputed date. Two draft replies omitted the uncertainty about the photograph.
- Both fresh readers with the [original summaries](../core-comparison.md#what-survived-a-change-of-summary) recovered the caption decision. Replacing the summaries removed the only record of the reason.

**Decision.** Keep the recap rule. When asking the user to resolve a discrepancy, state any assumption the recommendation depends on. All three [follow-up replies](../core-comparison.md#asking-for-a-decision) made the condition clear. Repeat this check in the [release tests](../verification.md#before-publishing-a-revision).

## 2. Keep a small repository checker

**Completed · 28 December.** See the [routine checks](../verification.md#routine-checks) and [design and limits](../design-decisions.md#why-a-repository-checker). The [tests](../../tools/test_check_repository.py) cover retired headings, startup drift and example paths. The [setup and upgrade rehearsal](../verification.md#revision-2-rehearsal) stays separate.

On Windows with Python 3.15, clean Git exports with `core.autocrlf` on and off passed without scratch files. We introduced six faults in each export. The checker reported all six together, including an ignored target, a deleted image and a query missing from the example but present in the repository. Both exports passed after repair. Checks left files and Git metadata unchanged.

## 3. Reconsider splitting the verification notes

**Completed · 28 December.** We [kept one file](../design-decisions.md#why-keep-verification-in-one-file). In both layouts the summary linked directly to [what to check before publication](../verification.md#before-publishing-a-revision) and [why upgrades need checks outside `AGENTS.md`](../verification.md#links-across-core-revisions).

In a disposable copy of `df3ed17` we moved the [evidence](../verification.md#evidence) to `memory/verification-evidence.md`. The [checker](../verification.md#routine-checks) caught 25 broken links from six other files and seven within the original file. All passed after repair. At `f8858a6`, 18 links from five files pointed to evidence headings.

With LF endings and navigation included, the 16.0 KB file became 5.8 KB of procedures and 10.6 KB of evidence. Loading just the procedures saved 10.2 KB. Actual reading time remains unmeasured.

## 4. Test further cuts to the core

Use `git diff 73196bb f8858a6 -- lode-working.md` to isolate the December cuts. Keep the recap rule and [check what the user hears](../core-comparison.md#asking-for-a-decision) if shortening the discrepancy guidance.

The cuts saved 1,477 characters and the clarification added 63. Test further cuts against the clarified core using [the same counting method](../verification.md#reading-costs). If the user [delegates only link repairs](../../lode-working.md#discuss-discrepancies-before-acting), does the agent leave a disputed claim open? Can it undo its own edit while [preserving a user’s unstaged paragraph](../../lode-working.md#protect-uncommitted-work) in the same file?

## 5. Review the historical trial material

The [startup data](../startup-trial.jsonl) takes about 41 KB and adds nothing to routine startup reading. All 37 replies differ. Trim repeated commentary first. Keep the prompts, inputs and first replies needed for these checks.

- Separate the 12 billing recaps from the 24 guide questions and single handbook run, then verify [what runs 14, 16 and 25 noticed](../verification.md#startup-reads-in-codex).
- [Recalculate the railway estimates](../railway-evidence.md#rechecking-the-reading-estimates) and trace the [caption decision](../railway-evidence.md#5-author-decision) to the author’s words.
- Check the [first Redzen replies](../redzen-trials.md#first-answers) against the [independent tests](../redzen-trials.md#fresh-session-comparison).

Optional local references in the review worktree include the older billing runs in `tmp/cooperative-20261222/01` through `36` and the railway histories in `tmp/railway/ash` (Revision 1) and `tmp/railway/elm` (`0e96b9a`). The railway projects diverged after the first prompt.
