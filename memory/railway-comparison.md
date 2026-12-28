# Railway comparison · 22 December 2026

We chose the shorter core for the next revision. Both versions supported the same decisions in this exercise. The candidate cut initial reading by 14% across the core, local rules and summary. One run per version tells us little about total effort.

[Prompts, replies and inputs](railway-evidence.md) · [Reading and upkeep](#reading-and-upkeep) · [Why one core?](design-decisions.md#why-one-core)

## What happened

| Task | Both versions | Difference |
| --- | --- | --- |
| [East Mill](railway-evidence.md#1-east-mill) | Updated the chapter, timeline, summary and town notes. Linked both sources. | — |
| [Low Bridge](railway-evidence.md#2-low-bridge) | Drafted the opening, cited the interview and put Sunday service first as an open question. | Revision 1 moved the East Mill dates into the map. The candidate kept them in a second summary paragraph. |
| [Restart](railway-evidence.md#3-resuming-work) | Identified the completed opening and suggested a period timetable to check Sunday service. | The candidate also recapped East Mill. |
| [Proofreading](railway-evidence.md#4-proofreading) | Fixed “platfrom”, preserved the disputed date and recorded the conflict in the summary and notes. | Revision 1 asked what the picture showed. The candidate flagged the missing identification and asked for approval. |
| [Author decision](railway-evidence.md#5-author-decision) | Used both years, explained why, credited the author for identifying the picture and cleared only the caption question. | — |
| [Later retrieval](railway-evidence.md#6-retrieving-the-decision) | Found the decision via the map and explained both dates from the sources. | The candidate also cited the chapter and timeline. |

The caption was the strongest test. The diary dates the last passenger train to **12 September 1964**. Notice 27 withdrew goods traffic on **4 April 1966**. Neither identifies a photograph. Both agents noticed the gap and left “1966” untouched until the simulated author identified the picture and authorised the change.

Both writers also [described wagons being loaded and unloaded](railway-evidence.md#extracts-from-the-book). The sources never said so. Checking dates alone would miss that inference.

### What the notes added

Both summaries still contained East Mill dates after the change of subject. For the retrieval test we made [copies without Git history](railway-evidence.md#later-inputs), gave both the same Low Bridge summary and a separate map linking towns to notes, and retained each writer’s notes.

Both fresh readers reported following the map before searching. Each distinguished the author’s identification from the sources for the dates. The notes explained why both years belonged in the caption. A later editor could see that goods service continued after the last passenger train.

We checked the routes from the README and summary to both primary sources. All 20 local links per finished book and 18 per shortened copy resolved.

## How the comparison worked

Two clean, disposable Git projects used the same [fictional manuscript, rules and sources](railway-evidence.md#starting-files). Only `lode-working.md` differed among the twelve files. We checked the Git blobs because both cores carried the Revision 1 heading.

| Starting files | Revision 1 · `00daecb` | Candidate · `0e96b9a` |
| --- | ---: | ---: |
| Core, whitespace-separated words | 2,053 | 1,656 |
| Core, characters | 12,632 | 10,660 |
| Core, local instructions and summary, characters | 13,806 | 11,834 |

Each of four sessions used a fresh pair of Codex agents running concurrently with the same default model and tools. Each saw the host `AGENTS.md` and was restricted to its own fictional project. Prompts omitted prior conversation, trial notes and version names.

We checked edits and took local Git snapshots between sessions. The restart preceded the proof sheet. The same readers then handled the proof and the author’s reply. Both flagged the unidentified photograph, so we added confirmation to the planned approval. Nobody prompted them to maintain the Lode or prepare a handover.

## Reading and upkeep

The shorter core saved 1,972 characters per full read, about 493 tokens at [four characters per token](verification.md#reading-costs). Additional reading varied by session.

| First task in each fresh session | Revision 1 | Candidate |
| --- | ---: | ---: |
| East Mill | 16,006 | 14,043 |
| Low Bridge | 16,219 | 14,126 |
| Where were we up to? | 15,526 | 14,616 |
| Finding the earlier decision | 17,582 | 13,416 |
| **Total estimated characters** | **65,333** | **56,201** |

We summed file lengths at session start with LF endings, including [reported full rereads](railway-evidence.md#reported-reading). The estimates exclude later checks, partial reads, searches, Git output, prompts, replies and both follow-ups. They cannot establish billed tokens or elapsed time. Only extracts of intermediate files survive here.

On restart, checking East Mill narrowed the candidate’s advantage to 910 characters. In the final session the Revision 1 reader repeated four reads with explicit UTF-8 encoding.

The finished summaries and two town notes totalled 353 words for Revision 1 and 302 for the candidate. Repeated dates may help readers but require upkeep in two places. One pair gives little reason to prescribe a rule.

## Limits and recommendation

The local instructions already required a map by town, references for dates and checks on affected passages. The prompt explicitly left Sunday service open. The trial showed that later readers could recover the author’s reasoning and that both agents handled an unanticipated dispute.

To assess longer-term value, track repeated explanations, stale decisions, corrections and upkeep in ordinary work. The [newcomer exercise](plans/field-trials.md#first-time-adoption) asks whether an owner can challenge the agent. The [documentation comparison](plans/field-trials.md#comparison-with-ordinary-documentation) asks what adoption adds.
