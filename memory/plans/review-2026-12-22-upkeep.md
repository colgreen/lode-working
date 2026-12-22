# Reading costs, evidence and upkeep · 22 December 2026

**For discussion.** Findings 11–13 are medium priority and 14–16 are lower priority. All are open. The [discussion order](review-2026-12-22.md#discussion-order) covers both plans. These proposals can be decided individually.

## Review basis

I reviewed all 20 tracked files in the clean working tree at `1f47ccf` on `review-20261220`, including the trial transcripts, earlier decisions and archived plans. I followed two routes. What would a first-time reader choose and install? What would an assistant know when starting work, acting on a decision, changing subjects, closing a plan, upgrading or returning after an interruption?

The [README request](../../README.md#getting-started) names `main`. Local `main` at `d6e9be1` has the same README, guide, core and licence as `revision-1` at `00daecb`. I assessed the candidate using the local guide. Its core still carries the published revision line. [Advancing it and checking the release](../verification.md#publishing-a-revision) are already planned. I found no reason to reopen the numbering decision.

**What held up.** The importer conversation gives the owner an opportunity to change the approach. The [caption exercise](../railway-comparison.md#what-happened) shows both assistants fixing an independent typo while preserving the disputed date. The [Redzen results](archive/redzen-field-trial.md#fresh-session-comparison) show a later reader getting from a summary to evidence and the limits of a test. Keep the local copy, the distinction between proposals and decisions, and the option of a single summary for small projects.

**Checks and limits.** Before adding these plans, all 339 local Markdown links outside code resolved, including 265 with heading targets. All 18 Markdown files were reachable from the README. I checked the sample startup wording against both profiles and this repository, resolved sample paths in their illustrated locations using stand-ins for missing project files, and tested [ignored evidence](review-2026-12-22.md#3-evidence-that-only-works-locally) in disposable Git storage. I compared the recorded trials with the supplied inputs and relevant local history. The other scenarios are walkthroughs or proposed checks. I did not run new user or assistant trials, contact the external sites, repeat the other projects’ experiments or perform a release rehearsal.

## 11. Recurring reading cost

At the start of a session the [core](../../lode-working.md#start-with-the-lode) asks readers to consult three files even for a small question. Here is the cost before reading a plan, a separate map, evidence or the work itself.

| Starting material | Local instructions | Core | Summary | Total characters | Approx. tokens |
| --- | ---: | ---: | ---: | ---: | ---: |
| [Monthly report](../../setup.md#monthly-report-example) | 221 | 10,678 | 447 | 11,346 | 2,837 |
| [Billing](../../profiles/software.md#maintaining-an-energy-billing-service) | 522 | 10,678 | 572 | 11,772 | 2,943 |
| [Railway](../../profiles/research.md#writing-a-railway-history) | 492 | 10,678 | 682 | 11,852 | 2,963 |
| Maintainers before this review | 897 | 10,678 | 3,150 | 14,725 | 3,681 |

I counted each file once, including the final newline, using LF and the repository’s [four characters per token](../verification.md#reading-costs). For the examples I used the contents of the fenced blocks, with the default instructions for the report. Estimates describe text, excluding any rereads, tool output overhead or caching. They cannot establish net savings. The [railway comparison](../railway-comparison.md#reading-and-upkeep) used a slightly earlier core. The change at `9deaeb0` added 18 characters.

The core accounts for 90–94% of the example startup text. Cutting their summaries in half would save little. Moving closure, periodic reviews and handovers out would save at most about 495 tokens per read before adding directions to find them. It would introduce the [discovery and update costs](../design-decisions.md#why-one-core) already identified.

In this review the session supplied `AGENTS.md` and I fetched the identical text again, about 224 extra tokens by this estimate. The [second Redzen reader](archive/redzen-field-trial.md#trial-02) also reported reading its summary twice. The motive for that reread is unknown.

**Recommendation.** Keep one core. Make clear that complete, current instructions already supplied in context count towards the startup reading. If further cuts are warranted, try compressing the repeated discussion and discrepancy directions in [periodic review](../../lode-working.md#review-the-lode-periodically) and the overlapping definition and checklist in [handovers](../../lode-working.md#handovers). Preserve the scope check, neglected topics and the actual handover test. Judge any cuts against what readers miss or have to rediscover.

**Check.** Compare a quick question and a substantive review with and without preloaded instructions. Count repeated reads and check whether the reader still honours local exceptions, knows when to pause and leaves a usable starting point. A summary of a file or an older copy is insufficient.

## 12. Testing cognitive ownership

The [README](../../README.md#how-it-works-in-practice) makes the owner’s understanding central. A correct answer from a fresh assistant is a different outcome. In the [railway exchange](../railway-evidence.md#5-author-decision) the simulated author supplied the reason and both years. The final question asked the assistant to retrieve that reason. It tells us little about whether a person could recognise an unsupported recommendation or redirect the work.

The [proposed trials](field-trials.md) and [assessment guidance](../verification.md#assess-trial-results) already ask useful questions. A full comparison with ordinary documentation would cost more and would vary both the accumulated material and instructions together. If one side did better, we would still need to establish whether the instructions or the extra information helped.

**Recommendation.** Add one changed circumstance to the existing newcomer exercise or an ordinary decision, before commissioning another comparison. For example, the team has received North Street’s first version 2 file. An assistant proposes retiring version 1. Ask the owner to locate the earlier reason, explain what the receipt establishes and identify what they would check or challenge before deciding. Accept a reasoned change of strategy.

**Check.** Record the owner’s first explanation, evidence found, prompts needed and any correction to the record. Include time spent maintaining it. This gives a concrete observation even if the assistant’s initial answer sounds excellent. Keep the larger comparison optional and qualify claims about savings until repeated work supports them.

## 13. Evidence that changes under a link

Two links that pass a mechanical check illustrate why timing matters.

- [Resuming the repository review](../verification.md#resuming-the-repository-review) describes 11 settled findings and seven remaining. Its link now opens [final decisions](archive/review-2026-12-20.md#decisions) for a review that grew to 23. The list at `22a7d30` confirms the next seven were 9, 16, 18, 12, 10, 11 and 13, in that order. A reader following the link cannot check the restart against that earlier list.
- The [setup evidence](../verification.md#setup-examples) reports six successful temporary projects and links to the current monthly example. The six-project result was already recorded in `memory/summary.md` at `cc90ec1` on 19 December. The [guide was reorganised](archive/setup-review-2026-12-22.md#23-order-and-length) later. The earlier record establishes when the result was known. It does not identify the exact files exercised or demonstrate six runs of today’s guide.

The [railway inputs](../railway-evidence.md#starting-files) and [reading accounts](../railway-evidence.md#reported-reading) let me reproduce the first task’s reading estimates of 16,006 and 14,043 characters, including the reported rereads. Later edited files are only partly reproduced, so I did not independently reconstruct the other sessions.

**Recommendation.** Keep links to current explanations for ordinary navigation. Where a result depends on a past state, give the small decisive fact alongside it or point to the exact snapshot. Here, retain the seven-item order with the restart check and mark the six-project result as historical, with the precise inputs unknown unless recovered. Apply the [existing version rule](../verification.md#record-trial-versions) to future runs. There is no need to freeze entire plans.

**Check.** From the evidence entry alone, can a reader tell what counted as a correct answer at the time and which candidate still needs testing?

## 14. The maintainer summary

At the review baseline the [map](../summary.md#map) occupied 1,806 of the summary’s 3,150 characters, about 57%. It included 19 local links, six into archives. The summary was still a reasonable 324 words. The strain came from the density of destinations. For example, a maintainer looking for design guidance sees six links to the same document in the first two bullets. The [routine checks](../verification.md#routine-checks) already have a direct link in [AGENTS.md](../../AGENTS.md).

**Recommendation.** First shorten the map in place. Keep the current focus prominent, group design questions under a single useful route and describe the archive by the questions it answers. Keep the direct links that save a real search. If further reviews make this hard to scan, move the annotated map intact to `memory/map.md` with a clear pointer. Moving it immediately could trade up to about 452 tokens of automatic reading for another lookup whenever a reader needs the map.

**Check.** From the summary, try to resume this review, find the reason for one core and recover the evidence behind a past adoption choice. Reject a shorter version that loses any route or increases typical reading.

## 15. Procedures and trial results

[Verification](../verification.md) spans 18,022 UTF-8 bytes with LF endings, beyond the [suggested point for reconsidering the layout](../../lode-working.md#organise-the-lode-as-it-grows). The routine checks occupy 764 characters. Of 17,982 characters overall, 12,539 are evidence, including historical observations about other projects. Following the heading directly is cheap. Reading the whole file for a small edit costs roughly 4,496 tokens, more than the three mandatory startup files combined.

**Recommendation.** Keep reusable checks and publication steps in `verification.md`. Move the evidence section as a unit to a linked topic file and update incoming references. Preserve the detailed observations. Keeping the file together would also work if readers reliably open just the relevant section. I favour one split because maintainers can then add trial results without increasing the cost of reading the procedures.

**Check.** A maintainer should reach the complete routine procedure directly from `AGENTS.md`. A reader looking for the basis of a claim about setup or reading costs should reach the specific evidence without traversing the release procedure.

## 16. Links from closed plans

At baseline the optional trials in `memory/plans/field-trials.md` had 11 incoming links from nine documents, six from the five archived plans. I removed that target from an in-memory copy of the link graph. All 11 references then failed. The real files remain intact. A smaller version of this cost has already occurred. Moving a trial procedure in `1f47ccf` required editing the [closed setup review](archive/setup-review-2026-12-22.md#20-who-checks-the-handover).

[Closing a plan](../../lode-working.md#close-plans) rightly requires preserving useful results and fixing affected references. Continually redirecting background readers to the latest optional work also creates maintenance unrelated to the historical decision. A closed report can end up describing today’s choices as though they were part of the original outcome.

**Recommendation.** Put current proposals in the summary and link from historical accounts to durable results or the relevant procedure. Where the identity of a follow-up matters, retain its name and original status. A single route to current work will usually suffice. Start with the next closure and leave useful direct links alone. A permanent catalogue of retired plans would add another record to maintain.

**Check.** Suppose every proposed trial is declined. Can the record still explain why the shorter core was kept, what remains unmeasured and where to look for current work? Closing a proposal should rarely require rewriting an unrelated earlier decision.
