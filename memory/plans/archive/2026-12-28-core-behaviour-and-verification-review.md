# Review of core behaviour and verification

**Closed · 28 December 2026.** All five follow-ups are complete. The review draft cut [startup reading](../../verification.md#reading-costs) by 13–17% from the version with the new recap paragraph. We compared the shorter draft with Revision 1 in fresh sessions and tested further cuts. [Revision 2 release checks](../../verification.md#before-publishing-a-revision) are separate.

## 1. Compare behaviour in fresh sessions

We kept the [recap rule](../../core-comparison.md#billing) and clarified [when to state assumptions](../../core-comparison.md#asking-for-a-decision). In the railway trial, [replacing the summary](../../core-comparison.md#what-survived-a-change-of-summary) removed the only record of why the caption used both years.

## 2. Keep a small repository checker

We added the [checker](../../verification.md#routine-checks) for maintainers. The [tests](../../../tools/test_check_repository.py) and [trials](../../verification.md#repository-checker-trials) cover local links, startup drift and example paths. [Setup and upgrade rehearsals](../../verification.md#revision-2-rehearsal) remain separate.

## 3. Reconsider splitting the verification notes

When we [tried separating procedures from evidence](../../design-decisions.md#why-keep-verification-in-one-file), the new checker identified the links to repair. Both layouts gave readers direct routes to the checklist and evidence. We kept them together.

## 4. Test further cuts to the core

The draft and a shorter version both passed the [behaviour checks](../../core-comparison.md#testing-shorter-safeguards). We kept the explicit instructions on authorisation and uncommitted work. Shortening them would have saved [266 characters per read](../../core-comparison.md#reading-and-trial-records).

## 5. Review the historical trial material

We trimmed repeated commentary in the [railway comparison](../../railway-comparison.md) and [Redzen trials](../../redzen-trials.md). We kept the [startup records](../../verification.md#startup-reads-in-codex), reproduced [all eight railway estimates](../../railway-evidence.md#rechecking-the-reading-estimates) and traced the caption decision to [the author’s words](../../railway-evidence.md#5-author-decision). The [first Redzen replies](../../redzen-trials.md#first-answers) agreed with the [independent checks](../../redzen-trials.md#fresh-session-comparison).

The [December trial inputs](../../trial-inputs.md) preserve the starting texts. At review, local copies were in `tmp/railway/ash` (Revision 1), `tmp/railway/elm` (railway draft) and `tmp/cooperative-20261222/01` through `36` (billing).
