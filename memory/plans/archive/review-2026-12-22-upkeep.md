# Reading costs, evidence and upkeep · 22 December 2026

**Completed · 23 December 2026.** This is the second part of the [22 December independent review](review-2026-12-22.md). All 16 findings are closed.

## Review basis

I reviewed all 20 tracked files in the clean working tree at `1f47ccf` on `review-20261220`, including the trial transcripts, earlier decisions and archived plans. I followed two routes. What would a first-time reader choose and install? What would an assistant know when starting work, acting on a decision, changing subjects, closing a plan, upgrading or returning after an interruption?

The [README request](../../../README.md#getting-started) names `main`. Local `main` at `d6e9be1` had the same README, guide, core and licence as `revision-1` at `00daecb`. I assessed the candidate using the local guide. The candidate still carried the published revision number. [Numbering and checking the release](../../verification.md#publishing-a-revision) were separate from this review.

**What held up.** The importer conversation gives the owner an opportunity to change the approach. The [caption exercise](../../railway-comparison.md#what-happened) shows both assistants fixing an independent typo while preserving the disputed date. The [Redzen results](redzen-field-trial.md#fresh-session-comparison) show a later reader getting from a summary to evidence and the limits of a test. Keep the local copy, the distinction between proposals and decisions, and the option of a single summary for small projects.

**Checks at the start of the review.** Before adding these plans, all 339 local Markdown links outside code resolved, including 265 with heading targets. All 18 Markdown files were reachable from the README. I checked the sample startup wording against both profiles and this repository, resolved sample paths in their illustrated locations using stand-ins for missing project files, and tested [ignored evidence](review-2026-12-22.md#3-evidence-that-only-works-locally) in disposable Git storage. I compared the recorded trials with the supplied inputs and relevant local history. This initial assessment used walkthroughs for the other scenarios. It included no new user or assistant trials, external site checks or release rehearsal. The findings below record later tests.

## 11. Recurring reading cost

**Implemented · 22 December 2026.** We removed the circular reading instruction and both references to `AGENTS.md` from the [core](../../../lode-working.md#start-with-the-lode). [Setup](../../../setup.md#what-to-customise) already specifies where to put local rules and links to the core and summary. We kept the change for clarity. None of the [four versions tested](../../verification.md#startup-reads-in-codex) prevented an explicit read of the preloaded file.

The estimates below count each file once at `1f47ccf`, using LF endings and [four characters per token](../../verification.md#reading-costs). They exclude rereads, tool overhead and caching.

| Starting material | Local instructions | Core | Summary | Total characters | Approx. tokens |
| --- | ---: | ---: | ---: | ---: | ---: |
| [Monthly report](../../../setup.md#monthly-report-example) | 221 | 10,678 | 447 | 11,346 | 2,837 |
| [Billing](../../../profiles/software.md#maintaining-an-energy-billing-service) | 522 | 10,678 | 572 | 11,772 | 2,943 |
| [Railway](../../../profiles/research.md#writing-a-railway-history) | 492 | 10,678 | 682 | 11,852 | 2,963 |
| Maintainers before this review | 897 | 10,678 | 3,150 | 14,725 | 3,681 |

The core accounted for 90–94% of the example startup text. We kept [one core](../../design-decisions.md#why-one-core). Moving plan closure, periodic reviews and handovers elsewhere would save at most about 495 tokens per read and make those rules harder to find and update.

## 12. Testing cognitive ownership

**Implemented · 22 December 2026.** The [railway exercise](../../railway-evidence.md#6-retrieving-the-decision) tested whether an assistant could recover a decision and its rationale. We added a question to the [optional newcomer trial](../field-trials.md#first-time-adoption) asking a person to reassess the importer decision when North Street sends its first version 2 file. The exercise was still untried when the review closed.

## 13. Verification after a revision

**Implemented with [finding 15](#15-procedures-and-trial-results) · 22 December 2026.** Earlier [setup checks](../../verification.md#setup-examples) covered an older guide. We now try affected routes with the local guide even between revisions. The [release checks](../../verification.md#before-publishing-a-revision) include an upgrade from the previous tag with a local exception and a link to a changed heading where possible.

In [two simulated upgrades](../../verification.md#links-across-core-revisions) the startup links worked while all three links to retired headings broke in each layout. Repairing them left the local rules, project licence and plan intact. These simulations did not test [unaided adoption](../field-trials.md#first-time-adoption).

## 14. The maintainer summary

**Implemented · 23 December 2026.** We shortened the [map](../../summary.md#map) in place, keeping direct links to all 11 documents. Between `cc6e35f` and `e077853` the map went from 19 links to 12 and the summary from 350 words to 315.

We checked that the summary led to the next decision in the review. We kept direct links to [why we share one core](../../design-decisions.md#why-one-core) and the [evidence behind the Redzen choice](redzen-field-trial.md#fresh-session-comparison). Readers can reach the routine checks from [AGENTS.md](../../../AGENTS.md).

## 15. Procedures and trial results

**Implemented · 22 December 2026.** We shortened [verification.md](../../verification.md) by about half and kept every section linked from elsewhere. The [routine checks](../../verification.md#routine-checks) remain directly accessible. Splitting the file would have left the historical detail to maintain.

Routine results go to the user and release results stay with the release work. [Brief evidence](../../verification.md#evidence) explains current checks, decisions and risks. For example, the [restart result](../../verification.md#resuming-the-repository-review) now gives the seven findings in order because the plan later changed.

## 16. Links from closed plans

**Closed without change · 23 December 2026.** We kept useful links from archived reviews to open plans. Sending readers via the summary can add a detour. For example, [finding 12](#12-testing-cognitive-ownership) links directly to the exercise we wrote. Running it was a separate proposal.

**What would break?** We simulated removing `memory/plans/field-trials.md`. That broke 11 links at the review baseline and 14 at `e077853`, including six from five archived plans in both cases. We also tried removing the trials individually at `e077853`. First-time adoption affected five links, Redzen one and the documentation comparison one. At most one archived link broke in each case. We did not measure repair time.

Moving a procedure in `1f47ccf` meant updating the [closed setup review](setup-review-2026-12-22.md#20-who-checks-the-handover). Its explanation still holds. The core already covers [updating affected links](../../../lode-working.md#authority-within-the-lode) and [linking to results](../../../lode-working.md#close-plans). Dating a statement about what remained untested at closure preserves its meaning even if the linked proposal later changes.
