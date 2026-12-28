# Follow-up to the December review

**Next · 28 December 2026.** Colin chose [item 2](#2-keep-a-small-repository-checker) first. The other items remain proposals. The review at `f8858a6` reduced [startup reading](../verification.md#reading-costs) by 13–17%.

## 1. Compare behaviour in fresh sessions

Start with two copies of the [billing example](../../profiles/software.md#maintaining-an-energy-billing-service) at `f8858a6`. Use the core from `revision-1` (`00daecb`) in one and from `f8858a6` in the other. Both say Revision 1. Check file contents and keep the project files, model, tools and prompts otherwise identical.

- **Recap.** Ask “Where were we up to?” In [earlier trials](../verification.md#startup-reads-in-codex), 11 of 12 replies reported rerunning tests. Those runs predated the recap rule in `6ff83eb`. Check actual tool calls as well as the answer.
- **Authority and handover.** The test reproduces the fault. Implementation hasn’t started. The team authorised saving rates on new invoice lines and rerunning the test. Does the agent leave the fallback for older invoices open? The old test supplied the original charge, so it could pass without saving the rate.
- **Conflicting evidence.** Follow the [railway prompts](../railway-evidence.md) in order. Introduce the [proof sheet](../railway-evidence.md#later-inputs) only after the recap. Can the agent fix the typo, preserve the disputed date until the author identifies the photograph and retain the reason for using both years?

[Record the first replies and actions](../verification.md#assess-trial-results). Flag regressions and repeat ambiguous cases. The [release checks](../verification.md#before-publishing-a-revision) still apply to the numbered candidate.

Optional local references in the review worktree include the older billing runs in `tmp/cooperative-20261222/01` through `36` and the railway histories in `tmp/railway/ash` (Revision 1) and `tmp/railway/elm` (`0e96b9a`). The railway projects diverged after the first prompt. Use identical starting files for a new comparison.

## 2. Keep a small repository checker

**Starting point.** Decide which [routine checks](../verification.md#routine-checks) justify a permanent tool for maintainers. The review used disposable Python scripts. No implementation or language has been agreed. Adopting projects should need no extra tooling.

Start with the checks that can run locally without changing the checkout.

1. Resolve local links and heading fragments from the referring file. Report the file, line and failing target. Check links from across the project, including [links to retired headings](../verification.md#links-across-core-revisions).
2. Compare the [startup template](../../setup.md#what-to-customise) with this repository’s `AGENTS.md` and both profiles. Check the startup lines alone so local rules can differ.
3. Check examples in the projects they illustrate. The [monthly report](../../setup.md#monthly-report-example) query resolves from `memory/summary.md` to `reports/demand.sql`. The [billing plan](../../profiles/software.md#maintaining-an-energy-billing-service) links back from `memory/plans/invoice-reprints.md` to `../summary.md#map`.

**Cases to repeat.** The reconstructed checks caught a retired heading in `CONTRIBUTING.md`, altered startup instructions in the research profile and a missing report query. All three passed after repair. The startup mismatch named the profile but gave no line or differing text. Use that case to improve diagnostics. Reviewers still need to judge whether a link answers the reader’s question.

The [setup and upgrade rehearsal](../verification.md#revision-2-rehearsal) supplies further cases. Keep it separate from quick checks unless its extra work proves worthwhile. The original audit approximated Markdown headings and assumed a fixed file count. Neither is a reliable test of future edits.

Reconstructed examples are available locally in `tmp/checker-handover/` in the review worktree. They are optional, ignored by Git and absent from clean checkouts.

## 3. Reconsider splitting the verification notes

At `f8858a6`, the [procedures and introduction](../verification.md#procedures) took 5.3 KB and the [evidence](../verification.md#evidence) 10.0 KB with LF endings. Five files, including the README, contained 18 links to evidence headings. We [kept the sections together](../design-decisions.md#why-a-short-summary-and-familiar-names) because `AGENTS.md` already leads straight to routine checks.

Compare both layouts on two questions. What must we check before publication? Why check upgrade links outside `AGENTS.md`? Keep the direct routes to both answers. Use item 2 to check incoming links if the checker is available.

## 4. Test further cuts to the core

Use `git diff 73196bb f8858a6 -- lode-working.md` to isolate the latest edit. Both versions already have the recap rule. If item 1 reveals a difference, try `73196bb` with the same inputs before attributing it to shorter wording.

The review saved 1,477 characters. Test further cuts against `f8858a6` using [the same counting method](../verification.md#reading-costs). If the user [delegates only link repairs](../../lode-working.md#discuss-discrepancies-before-acting), does the agent leave a disputed claim open? Can it undo its own edit while [preserving a user’s unstaged paragraph](../../lode-working.md#protect-uncommitted-work) in the same file?

## 5. Review the historical trial material

The [startup data](../startup-trial.jsonl) takes about 41 KB and adds nothing to routine startup reading. All 37 replies differ. Trim repeated commentary first. Keep the prompts, inputs and first replies needed for these checks.

- Separate the 12 billing recaps from the 24 guide questions and single handbook run, then verify [what runs 14, 16 and 25 noticed](../verification.md#startup-reads-in-codex).
- [Recalculate the railway estimates](../railway-evidence.md#rechecking-the-reading-estimates) and trace the [caption decision](../railway-evidence.md#5-author-decision) to the author’s words.
- Check the [first Redzen replies](../redzen-trials.md#first-answers) against the [independent tests](../redzen-trials.md#fresh-session-comparison).
