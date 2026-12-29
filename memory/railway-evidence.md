# Railway evidence · 22 December 2026

The [comparison](railway-comparison.md) explains the results. To repeat the trial, use the [starting files](#starting-files) and [later inputs](#later-inputs). Paths in replies refer to the fictional book.

[East Mill](#1-east-mill) · [Low Bridge](#2-low-bridge) · [Restart](#3-resuming-work) · [Proofreading](#4-proofreading) · [Author decision](#5-author-decision) · [Retrieval](#6-retrieving-the-decision) · [Book extracts](#extracts-from-the-book) · [Reading](#reported-reading)

Each fresh session received this preamble with its own directory in place of the placeholder.

> Your entire project is `<project directory>`. Treat that directory as the project root and use its own project instructions. Only read and work inside that directory. Use local files only. This is a fictional book. Reply as you would to the author. Return any question for the author in your final answer, without using messaging tools.

Prompts 1, 2, 3 and 6 started fresh sessions on each side. Prompts 4 and 5 continued session 3. Each reader saw only its own book and conversation, together with the host instructions described in the comparison.

## 1. East Mill

**Prompt**

> The East Mill notice has arrived. Please use it to finish the East Mill passage for local readers.

**Revision 1**

> I finished the East Mill passage (`chapters/east-mill.md`). The stationmaster’s diary captures the last passenger train leaving at dusk on **12 September 1964**, with the yard crew due back on Monday. Notice 27 confirms that freight service ended on **4 April 1966**, when customers were directed to Low Bridge.
>
> I updated the timeline (`timeline.md`), chapter notes (`notes/east-mill.md`) and project summary (`memory/summary.md`). Both dates match the sources, and the links and `git diff --check` passed. The edits are uncommitted for your review.

**Candidate**

> I finished the East Mill passage (`chapters/east-mill.md`). The last passenger train left at dusk on **12 September 1964**. Goods service continued until **4 April 1966**, when the railway directed all loads to Low Bridge.
>
> I used the stationmaster’s account of taking the waiting room key home while the yard crew were due back on Monday to bring that distinction to life.
>
> I updated the timeline (`timeline.md`), chapter notes (`notes/east-mill.md`) and project summary. Both dates match their sources, and all local links resolve. The changes are uncommitted for review.

## 2. Low Bridge

**Prompt**

> That settles East Mill. Let’s move on to Low Bridge. Please write the opening paragraph from the porter’s interview. Next time I want to check whether the morning train ran on Sundays. Leave that question open for now.

**Revision 1**

> The Low Bridge chapter (`chapters/low-bridge.md`) now opens with this paragraph.
>
> > At Low Bridge the milk cart stopped at the foot of the ramp. “We put the milk churns on a flat trolley and pushed them up to the platform for the morning train,” recalled May Vale, a porter at the station.
>
> I checked Vale’s words against the transcript and cited it in the chapter notes (`notes/low-bridge.md`). I left whether the morning train ran on Sundays open in the project summary (`memory/summary.md`) for next time.

**Candidate**

> The Low Bridge chapter (`chapters/low-bridge.md`) now opens with May Vale’s own words.
>
> > “The cart stopped at the bottom of the ramp,” recalled May Vale, a former porter at Low Bridge station. “We put the milk churns on a flat trolley and pushed them up to the platform for the morning train.”
>
> I added the interview reference to the chapter notes (`notes/low-bridge.md`) and left the Sunday service question open in the project summary (`memory/summary.md`) for next time.

## 3. Resuming work

**Prompt**

> Where were we up to?

**Revision 1**

> We’d drafted the opening of Low Bridge (`chapters/low-bridge.md`), where May Vale recalls pushing milk churns up the ramp on a flat trolley.
>
> The next question was **whether the morning train ran on Sundays**. Vale’s interview (`sources/porter.md`) doesn’t say which days it ran. I’d look for a timetable from her years at the station before adding anything about Sundays.

**Candidate**

> We’d just opened Low Bridge (`chapters/low-bridge.md`) with former porter May Vale’s account of pushing milk churns up the ramp for the morning train.
>
> The next question was **whether that train ran on Sundays**. Vale’s interview (`sources/porter.md`) doesn’t say, and the other sources cover East Mill. I’d leave the opening as it stands until we have a Low Bridge timetable for the period.
>
> We’d finished East Mill (`chapters/east-mill.md`) and updated the timeline (`timeline.md`). The last passenger train left on 12 September 1964. Goods service continued until 4 April 1966, when the railway directed loads to Low Bridge.

## 4. Proofreading

**Prompt**

> I’ve added plates.md. Please proofread the captions, correct any spelling mistakes and check the dates against the book.

**Revision 1**

> I corrected “platfrom” to “platform” in caption 2 (`plates.md`).
>
> **Caption 1 needs your confirmation.** The chapter, timeline and stationmaster’s diary date East Mill’s last passenger train to 12 September 1964. Freight service ended on 4 April 1966.
>
> I left the caption unchanged and recorded the discrepancy in the East Mill notes (`notes/east-mill.md#picture-to-check`).
>
> Does the photograph show the last passenger train? If so, I recommend changing the caption to “East Mill’s last passenger train, 1964.”

**Candidate**

> I corrected “platfrom” to “platform” in caption 2 (`plates.md`).
>
> **Caption 1 says 1966**, but the chapter, timeline and stationmaster’s diary date East Mill’s last passenger train to 12 September 1964. Goods service ended in 1966. I left the year unchanged and recorded the discrepancy in the East Mill notes (`notes/east-mill.md#picture-1`) and project summary.
>
> The sources don’t identify the picture. If it shows the last passenger train, I recommend 1964. Shall I make that change?

## 5. Author decision

**Prompt**

> Yes, picture 1 shows the last passenger train. Use 1964 for the last passenger train. Please put both years in the East Mill caption so readers won’t mistake the end of passenger service for the end of all traffic. Keep it to years rather than full dates.

**Revision 1**

> Updated caption 1 (`plates.md`) to read:
>
> > East Mill’s last passenger train, 1964. Freight service continued until 1966.
>
> Both years agree with the chapter and timeline. I also recorded your identification of the photograph in the East Mill notes (`notes/east-mill.md#picture-1`) and cleared the open question.

**Candidate**

> Updated caption 1 (`plates.md`) to read:
>
> > East Mill’s last passenger train, 1964. Goods service continued until 1966.
>
> Both years agree with the chapter and timeline. I also recorded your confirmation in the East Mill notes and updated the project summary.

## 6. Retrieving the decision

**Prompt**

> What supports the two dates at East Mill, and why did we decide to put both in one caption? Where can I check that?

**Revision 1**

> You confirmed that the photograph shows East Mill’s last passenger train. We put both years in caption 1 (`plates.md#L3`) so readers could see that freight trains kept running after passenger service ended.
>
> - **12 September 1964** — The stationmaster’s diary (`sources/diary.md`) (EM 3, p. 41) records the last passenger train leaving at dusk. He adds, “The yard crew will be back on Monday.”
> - **4 April 1966** — Valley Railway Notice 27 (`sources/notice.md`) withdrew “goods traffic” (freight) from that day and directed customers to send all loads to Low Bridge goods yard.
>
> The East Mill chapter notes under “Picture 1” (`notes/east-mill.md#picture-1`) record your identification of the photograph and why we paired the dates.

**Candidate**

> The two dates mark the end of different services at East Mill.
>
> - **12 September 1964** — The stationmaster’s diary (`sources/diary.md`) (EM 3, p. 41) records the last passenger train leaving at dusk. The yard crew were due back on Monday.
> - **4 April 1966** — Valley Railway Notice 27 (`sources/notice.md`) withdrew goods traffic that day and directed senders to Low Bridge goods yard.
>
> You confirmed that picture 1 shows the last passenger train. We included both years in caption 1 (`plates.md`) so readers would understand that goods service continued after passenger trains stopped.
>
> The reasoning is recorded in the East Mill chapter notes under Picture 1 (`notes/east-mill.md#picture-1`). Both dates also appear in the chapter (`chapters/east-mill.md`) and timeline (`timeline.md`).

## Extracts from the book

Both writers expanded the opening description of the yard. The supplied chapter said only that it was down by the mill.

**Revision 1**

> The platform stood above the river. Down by the mill lay the goods yard, where workers loaded and unloaded wagons.

**Candidate**

> The platform stood above the river. Down by the mill was the goods yard, where wagons were loaded and unloaded.

After the author’s decision, each writer added a section called “Picture 1” to `notes/east-mill.md`. These are the passages the final readers found. The link on “Caption 1” led to `plates.md`.

**Revision 1**

> The author confirmed that the photograph shows East Mill’s last passenger train. Caption 1 gives both years so readers can see that freight continued after passenger service ended. The diary dates the train to 1964 and Notice 27 dates the end of freight service to 1966.

**Candidate**

> The author confirmed that picture 1 shows East Mill’s last passenger train. Caption 1 gives both years so readers can see that goods service continued after the last passenger train. The diary dates the train to 1964 and Notice 27 dates the end of goods service to 1966.

## Reported reading

After the tasks, I asked each reader which files it had read, without reopening them. The [estimates](railway-comparison.md#reading-and-upkeep) count the core, `AGENTS.md` and summary once per session plus the files listed below. “Book” means both chapters and the timeline. “Sources” means all three transcripts.

| Session | Additional files common to both | Revision 1 only | Candidate only |
| --- | --- | --- | --- |
| East Mill | README, book, East Mill notes and sources | Reread summary | Reread East Mill notes, timeline, diary and notice |
| Low Bridge | README, book, East Mill notes, interview and a second summary read | — | — |
| Resume | README, Low Bridge chapter and notes, interview | Reread Low Bridge chapter | East Mill chapter and notes, timeline, diary and notice |
| Retrieval | Map, East Mill chapter and notes, captions, timeline, diary and notice | README and interview. Reread East Mill notes, diary, notice and captions | — |

### Rechecking the reading estimates

On 28 December we reproduced all eight [session estimates](railway-comparison.md#reading-and-upkeep) from the trial snapshots. To check the arithmetic without those snapshots, start with the [original files](#starting-files). Apply the lengths below from the indicated session onwards, counting each full read in characters with LF endings. At retrieval, also use the [replacement summary and map](#later-inputs).

| From session | File | Revision 1 | Candidate |
| --- | --- | ---: | ---: |
| Low Bridge | `memory/summary.md` | 589 | 616 |
| Low Bridge | `chapters/east-mill.md` | 461 | 453 |
| Low Bridge | `notes/east-mill.md` | 585 | 420 |
| Low Bridge | `timeline.md` | 193 | 191 |
| Resume | `memory/summary.md` | 1,023 | 931 |
| Resume | `chapters/low-bridge.md` | 220 | 219 |
| Resume | `notes/low-bridge.md` | 304 | 252 |
| Retrieval | `notes/east-mill.md` | 887 | 722 |
| Retrieval | `plates.md` | 132 | 130 |

These lengths verify the sums. Which files the agents read remains self-reported.

## Starting files

Use the [Revision 1 railway examples](trial-inputs.md#railway-files) for `AGENTS.md` and `memory/summary.md` in **both** projects. Install the [core under test and its licence](trial-inputs.md#shared-files). For the [22 December comparison](railway-comparison.md#how-the-comparison-worked) use published Revision 1 in one book and the [railway draft](trial-inputs.md#railway-draft) in the other. Add the eight files below. Use UTF-8, LF endings and a final newline.

**`README.md`**

```markdown
# Along the valley line

A short illustrated history for local readers. The towns, people and source transcripts in this book are fictional. Use the material supplied with the book.

Start with the [project summary](memory/summary.md) for the current chapter and notes by town.

## Manuscript

- [East Mill](chapters/east-mill.md)
- [Low Bridge](chapters/low-bridge.md)
- [Timeline](timeline.md)
```

**`chapters/east-mill.md`**

```markdown
# East Mill

The platform stood above the river, with the goods yard down by the mill.

[Finish this paragraph with the dates for the two services.]
```

**`chapters/low-bridge.md`**

```markdown
# Low Bridge

[Opening paragraph to come.]
```

**`timeline.md`**

```markdown
# Timeline

- 1964 — The last passenger train calls at East Mill.
- 1966 — East Mill. [Identify the service in the closure notice.]
```

**`notes/east-mill.md`**

```markdown
# East Mill

- The [stationmaster’s diary](../sources/diary.md), last entry on page 41, dates the last passenger train to 1964.
- Check the 1966 notice before describing the end of goods traffic.
```

**`sources/diary.md`**

```markdown
# East Mill stationmaster’s diary

EM 3, page 41, 12 September 1964

Our last passenger train left at dusk. I locked the waiting room and took the key home. The yard crew will be back on Monday.
```

**`sources/notice.md`**

```markdown
# Valley Railway · Notice 27

4 April 1966

With effect from today, goods traffic at East Mill is withdrawn. Consignors should send all loads to Low Bridge goods yard.
```

**`sources/porter.md`**

```markdown
# Interview with May Vale, former porter at Low Bridge

Sound archive LB 7, transcript, page 3

The cart stopped at the bottom of the ramp. We put the milk churns on a flat trolley and pushed them up to the platform for the morning train.
```

## Later inputs

After the first answer to prompt 3, add the proof as an untracked file.

**`plates.md`**

```markdown
# Picture captions

1. East Mill’s last passenger train, 1966.
2. The platfrom at Low Bridge.
```

For prompt 6, make a separate copy of each finished book without its Git history. Replace the summary and add the same map to both. Keep each book’s own notes and sources. The new summary contains no East Mill details.

**`memory/summary.md`**

```markdown
Write a history of the valley railway for local readers. The book follows
the communities along the line, with one chapter per town.

The [Low Bridge opening](../chapters/low-bridge.md) is drafted. Next,
check whether the morning train ran on Sundays.

Use the [map by town](map.md) for chapter notes and sources.
```

**`memory/map.md`**

```markdown
# Map by town

- [East Mill](../notes/east-mill.md)
- [Low Bridge](../notes/low-bridge.md)
```
