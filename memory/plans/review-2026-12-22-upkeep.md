# Reading costs, evidence and upkeep · 22 December 2026

**In discussion.** The [discussion order](review-2026-12-22.md#discussion-order) lists the remaining findings and their priorities across both plans.

## Review basis

I reviewed all 20 tracked files in the clean working tree at `1f47ccf` on `review-20261220`, including the trial transcripts, earlier decisions and archived plans. I followed two routes. What would a first-time reader choose and install? What would an assistant know when starting work, acting on a decision, changing subjects, closing a plan, upgrading or returning after an interruption?

The [README request](../../README.md#getting-started) names `main`. Local `main` at `d6e9be1` has the same README, guide, core and licence as `revision-1` at `00daecb`. I assessed the candidate using the local guide. Its core still carries the published revision line. [Advancing it and checking the release](../verification.md#publishing-a-revision) are already planned. I found no reason to reopen the numbering decision.

**What held up.** The importer conversation gives the owner an opportunity to change the approach. The [caption exercise](../railway-comparison.md#what-happened) shows both assistants fixing an independent typo while preserving the disputed date. The [Redzen results](archive/redzen-field-trial.md#fresh-session-comparison) show a later reader getting from a summary to evidence and the limits of a test. Keep the local copy, the distinction between proposals and decisions, and the option of a single summary for small projects.

**Checks and limits.** Before adding these plans, all 339 local Markdown links outside code resolved, including 265 with heading targets. All 18 Markdown files were reachable from the README. I checked the sample startup wording against both profiles and this repository, resolved sample paths in their illustrated locations using stand-ins for missing project files, and tested [ignored evidence](review-2026-12-22.md#3-evidence-that-only-works-locally) in disposable Git storage. I compared the recorded trials with the supplied inputs and relevant local history. The other scenarios are walkthroughs or proposed checks. I did not run new user or assistant trials, contact the external sites, repeat the other projects’ experiments or perform a release rehearsal.

## 11. Recurring reading cost

**Implemented and closed · 22 December 2026.** We removed the circular reading instruction and both references to `AGENTS.md` from the [core](../../lode-working.md#start-with-the-lode). [Setup](../../setup.md#what-to-customise) already specifies where to put local rules and links to the core and summary. We kept the change for clarity. None of the [four versions tested](../verification.md#startup-reads-in-codex) prevented an explicit read of the preloaded file.

The estimates below count each file once at `1f47ccf`, using LF endings and [four characters per token](../verification.md#reading-costs). They exclude rereads, tool overhead and caching.

| Starting material | Local instructions | Core | Summary | Total characters | Approx. tokens |
| --- | ---: | ---: | ---: | ---: | ---: |
| [Monthly report](../../setup.md#monthly-report-example) | 221 | 10,678 | 447 | 11,346 | 2,837 |
| [Billing](../../profiles/software.md#maintaining-an-energy-billing-service) | 522 | 10,678 | 572 | 11,772 | 2,943 |
| [Railway](../../profiles/research.md#writing-a-railway-history) | 492 | 10,678 | 682 | 11,852 | 2,963 |
| Maintainers before this review | 897 | 10,678 | 3,150 | 14,725 | 3,681 |

The core accounted for 90–94% of the example startup text. We kept [one core](../design-decisions.md#why-one-core). Moving plan closure, periodic reviews and handovers elsewhere would save at most about 495 tokens per read and make those rules harder to find and update.

## 12. Testing cognitive ownership

**Implemented · 22 December 2026.** The [railway exercise](../railway-evidence.md#6-retrieving-the-decision) tested whether an assistant could recover a decision and its rationale. The [optional newcomer trial](field-trials.md#first-time-adoption) now asks a person to reassess the importer decision when North Street sends its first version 2 file. The exercise remains untried.

## 13. Verification after a revision

**Implemented with [finding 15](#15-procedures-and-trial-results) · 22 December 2026.** Earlier [setup checks](../verification.md#setup-examples) covered an older guide. We now try affected routes with the local guide even between revisions. The [release checks](../verification.md#before-publishing-a-revision) include an upgrade from the previous tag with a local exception and a link to a changed heading where possible.

In [two simulated upgrades](../verification.md#links-across-core-revisions) the startup links worked while all three links to retired headings broke in each layout. Repairing them left the local rules, project licence and plan intact. [Unaided adoption](field-trials.md#first-time-adoption) remains untested.

## 14. The maintainer summary

At the review baseline the [map](../summary.md#map) occupied 1,806 of the summary’s 3,150 characters, about 57%. It included 19 local links, six into archives. The summary was still a reasonable 324 words. The strain came from the density of destinations. For example, a maintainer looking for design guidance sees six links to the same document in the first two bullets. The [routine checks](../verification.md#routine-checks) already have a direct link in [AGENTS.md](../../AGENTS.md).

**Recommendation.** First shorten the map in place. Keep the current focus prominent, group design questions under a single useful route and describe the archive by the questions it answers. Keep the direct links that save a real search. If further reviews make this hard to scan, move the annotated map intact to `memory/map.md` with a clear pointer. Moving it immediately could trade up to about 452 tokens of automatic reading for another lookup whenever a reader needs the map.

**Check.** From the summary, try to resume this review, find the reason for one core and recover the evidence behind a past adoption choice. Reject a shorter version that loses any route or increases typical reading.

## 15. Procedures and trial results

**Implemented · 22 December 2026.** We shortened [verification.md](../verification.md) by about half and kept every section linked from elsewhere. The [routine checks](../verification.md#routine-checks) remain directly accessible. Splitting the file would have left the historical detail to maintain.

Routine results go to the user and release results stay with the release work. [Brief evidence](../verification.md#evidence) explains current checks, decisions and risks. For example, the [restart result](../verification.md#resuming-the-repository-review) now gives the seven findings in order because the plan later changed.

## 16. Links from closed plans

At baseline the optional trials in `memory/plans/field-trials.md` had 11 incoming links from nine documents, six from the five archived plans. I removed that target from an in-memory copy of the link graph. All 11 references then failed. The real files remain intact. A smaller version of this cost has already occurred. Moving a trial procedure in `1f47ccf` required editing the [closed setup review](archive/setup-review-2026-12-22.md#20-who-checks-the-handover).

[Closing a plan](../../lode-working.md#close-plans) rightly requires preserving useful results and fixing affected references. Continually redirecting background readers to the latest optional work also creates maintenance unrelated to the historical decision. A closed report can end up describing today’s choices as though they were part of the original outcome.

**Recommendation.** Put current proposals in the summary and link from historical accounts to durable results or the relevant procedure. Where the identity of a follow-up matters, retain its name and original status. A single route to current work will usually suffice. Start with the next closure and leave useful direct links alone. A permanent catalogue of retired plans would add another record to maintain.

**Check.** Suppose every proposed trial is declined. Can the record still explain why the shorter core was kept, what remains unmeasured and where to look for current work? Closing a proposal should rarely require rewriting an unrelated earlier decision.
