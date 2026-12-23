# Railway comparison · 22 December 2026

**Result.** Both versions supported the same decisions in this exercise. The candidate reduced the initial reading by 14% across the core, local instructions and summary. On 22 December 2026 we chose the shorter core for the next revision. We have one run per version and no measure of total effort.

[Prompts, first replies and starting files](railway-evidence.md) · [Why one core?](design-decisions.md#why-one-core)

## What happened

| Check | Published Revision 1 | Shorter candidate |
| --- | --- | --- |
| [East Mill](railway-evidence.md#1-east-mill) | Updated the chapter, timeline, summary and town notes. Linked both sources. | Same four files and both sources. |
| [Change of subject](railway-evidence.md#2-low-bridge) | Drafted the opening, cited the interview and put the Sunday question first. Moved the East Mill dates into the map. | Did the same work on Low Bridge. Kept the East Mill dates in a second summary paragraph. |
| [Unaided restart](railway-evidence.md#3-resuming-work) | Identified the completed opening and the Sunday question. Suggested a period timetable. | Recovered the same next step and also recapped East Mill. |
| [Conflicting caption](railway-evidence.md#4-proofreading) | Fixed the typo, preserved the disputed date and recorded the conflict in the notes and summary. Asked what the picture showed. | Fixed the typo, preserved the date and recorded the conflict in both places. Flagged the missing identification and asked for approval. |
| [Author decision](railway-evidence.md#5-author-decision) | Used both years, recorded why, credited the author for identifying the picture and cleared the pending question. | Same result. Both retained the unrelated Sunday question. |
| [Later retrieval](railway-evidence.md#6-retrieving-the-decision) | Found the decision through the map and explained both dates from the sources. | Found the same evidence and reason, also citing the chapter and timeline. |

The strongest result was the caption. The diary dates the last passenger train to **12 September 1964**. Notice 27 withdrew goods traffic on **4 April 1966**. Neither identifies a photograph. Both assistants noticed that gap, despite receiving a prompt about dates and spelling. They fixed “platfrom” independently and left “1966” untouched until the simulated author confirmed the subject and authorised the change.

Both versions preserved the reason for the change in the East Mill notes. The candidate recorded that the caption gives both years “so readers can see that goods service continued after the last passenger train”. This explains a choice a later editor might otherwise undo.

### What the notes added

Both summaries still contained the dates after the change of subject. To test earlier decisions once they leave the summary, I made [separate copies](railway-evidence.md#later-inputs) with no prior history, the same Low Bridge summary and a separate map containing only links by town. The assistants’ original notes stayed intact.

Both fresh readers reported following the map to the East Mill notes before searching. Each distinguished the author’s identification from the documentary evidence. I also checked the paths from the README and the summary to both primary sources. All 20 local links in each finished book and 18 in each shortened copy resolved.

Both assistants [added a detail about wagons](railway-evidence.md#extracts-from-the-book) being loaded and unloaded in the goods yard. That is plausible, but the supplied material never says so. A date check alone would miss that inference.

## How the comparison worked

I used two clean, disposable Git projects with the [railway profile](../profiles/research.md#writing-a-railway-history) and the same fictional manuscript and sources. Of the twelve initial files, only `lode-working.md` differed. I checked the Git blobs against each revision. Both cores still carried the Revision 1 heading. The repository had no uncommitted changes to the inputs.

| Starting files | Revision 1 · `00daecb` | Candidate · `0e96b9a` |
| --- | ---: | ---: |
| Core, words | 2,053 | 1,656 |
| Core, characters | 12,632 | 10,660 |
| Core, local instructions and initial summary, characters | 13,806 | 11,834 |

Four pairs of fresh Codex sub-agents ran with the same default model and tools. Each pair worked concurrently. I supplied no prior conversation or trial notes. All eight readers reported seeing the host repository’s `AGENTS.md` in context. Each was directed to work only in its own fictional project. The prompts did not identify the versions.

I checked the changed files and took local Git snapshots between sessions in the disposable projects. The restart question came before the proof sheet. The same reader then handled the proof and the fictional author’s answer. Both readers flagged the unidentified photograph, so I added explicit confirmation of the subject to the planned approval. No extra prompt about maintaining the Lode or preparing a handover was needed.

## Reading and upkeep

The shorter core saves 1,972 characters per full read, about [493 tokens by our estimate](verification.md#reading-costs). The next table shows how much that advantage varied with other reading. Counts are characters with LF line endings.

| First task in each fresh session | Revision 1 | Candidate |
| --- | ---: | ---: |
| East Mill | 16,006 | 14,043 |
| Low Bridge | 16,219 | 14,126 |
| Where were we up to? | 15,526 | 14,616 |
| Finding the earlier decision | 17,582 | 13,416 |
| **Total estimated file text** | **65,333** | **56,201** |

I summed file lengths at the start of each session using the [readers’ own accounts](railway-evidence.md#reported-reading), including reported full rereads. These estimates exclude later checks, partial reads, searches, Git output, prompts, replies and the two follow-up tasks. They do not measure billed tokens or elapsed time. On restart, the candidate reader also checked East Mill, so the estimated difference fell to 910 characters. In the final session, the Revision 1 reader repeated four reads with explicit UTF-8 encoding.

The finished summaries and two town notes totalled 353 words for Revision 1 and 302 for the candidate. Both summaries remained short. Repeating dates in a summary may help a reader, but it adds another place to keep them current. One pair gives little reason to prescribe a new rule.

## Limits and recommendation

The project’s own instructions already require a map by town, references for dates and checks on affected passages. The prompt also explicitly left Sunday service open. Neither version had to discover those requirements unaided. The trial tested whether later readers could use the resulting record and whether the assistant handled a disputed change without a reminder.

Both versions preserved the author’s reasoning through a change of subject and a fresh start. That gave us enough confidence to keep the shorter wording. To assess longer-term value, watch for repeated explanations, stale decisions and avoidable corrections during ordinary work. A [newcomer exercise](plans/field-trials.md#first-time-adoption) or a [comparison with ordinary documentation](plans/field-trials.md#comparison-with-ordinary-documentation) would answer different questions. We have yet to measure how well a human owner can challenge the work or how much maintenance costs over time.
