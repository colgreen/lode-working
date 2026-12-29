# Research

Use this profile to adapt the [project instructions](../setup.md#what-to-customise) for work that depends on evidence. Start with what the user wants to understand. Refine the question as you learn.

## What to record and check

- **Trace each claim.** Seek direct evidence, such as a dated offer, measurement or interview. Identify secondary accounts. Cite the page, table or section you used. For external sources, include a link and access date where they matter. If a source may change, record the terms or figures you relied on.
- **Separate evidence from interpretation.** Explain what each source supports and what remains uncertain. For comparisons, state the user’s priorities and relevant units, time periods and scope.
- **When accounts conflict**, [preserve each account](../lode-working.md#discuss-discrepancies-before-acting), explain the consequences and suggest a check that could resolve the question. Keep gathering evidence within scope. Before relying on one account, check whether the user has decided or explicitly delegated the choice.
- **When findings change**, follow citations back to affected claims and conclusions. Recheck time-sensitive evidence before reusing it.

When drafting, check incidental details too. Leave out any you can’t support. When reviewing an existing manuscript, flag unsupported claims for the author.

For a plan, record assumptions and distinguish proposals, approvals and completed work. On a building project, link approval to a specific drawing revision and progress to a dated site record. If the work departs from the drawing, preserve both records and alert the user. Check with the user before treating the departure as approved.

Keep the current question and next step in the plan or summary. Link findings by subject from the map so they remain easy to find after the investigation ends.

## Writing a railway history

**Did East Mill station close in 1964 or 1966?** In this fictional example, the author uses `AGENTS.md` to explain how to check facts throughout the book.

```markdown
# Writing a history of the valley railway

At the start of each session, read and follow [Lode Working](lode-working.md).
Then read the [project summary](memory/summary.md).
Local rules in this file take precedence.

Organise the map by town and explain railway terms as they arise.
Cite sources for dates and other facts in the chapter notes.
Explain important editorial decisions there too.
Leave unsupported details out of new prose. Flag unsupported claims
in existing text for the author.
When findings change, recheck affected chapters, captions and timeline entries.
```

The author can resume directly from `memory/summary.md`.

```markdown
Write a history of the valley railway for local readers, with one
chapter per town.

At East Mill, distinguish the end of passenger and freight services.
The stationmaster’s diary dates the last passenger train to 1964.
Next, check which service the [1966 notice](../sources/notice.md)
withdrew before using that date in the chapter or timeline.

## Map

- The [East Mill notes](../notes/east-mill.md) cite the diary entry.

## Terminology

“Closure” can mean the loss of one service while another continued.
Name the service when giving a closure date.
```

After checking the notice, the agent updates the chapter, timeline and notes. In the summary, the agent keeps the link to the notice and replaces the open question with “Notice 27 withdrew goods traffic at East Mill from 4 April 1966.”

The chapter quotes the stationmaster’s words “I locked the waiting room and took the key home.” Neither source mentions wagons being unloaded, so the agent leaves that detail out.

**Which year belongs in the caption?** Later, while proofreading, the agent flags a caption for the author.

> Caption 1 says “East Mill’s last passenger train, 1966.” The diary dates that train to 1964. The 1966 notice covers freight. Neither source identifies the photograph. Does it show the last passenger train? If so, I’d change the year to 1964.

The agent leaves the caption unchanged. The East Mill notes record the conflicting dates and the question about the photograph. The summary links to that question.

The author confirms that the photograph shows the last passenger train and asks for both years. The agent revises the caption and clears the question from the summary. In `notes/east-mill.md`, the agent replaces the question with the author’s decision and reasoning.

```markdown
# East Mill

- The [stationmaster’s diary](../sources/diary.md) (EM 3, p. 41)
  records the last passenger train on 12 September 1964.
  The quotation about the waiting room key comes from this entry.
- [Valley Railway Notice 27](../sources/notice.md) withdrew goods
  traffic (freight) from 4 April 1966. It doesn’t say when the last
  goods train ran.

The author confirmed that picture 1 shows the last passenger train
and asked for both years in [the caption](../plates.md) so readers
would know that freight continued after passenger service ended.
```

When the map grows long, the author and agent agree to [move it to `memory/map.md`](../setup.md#from-one-file-to-several) and link to it from the summary. The definition of closure can stay in the summary. Before shortening the East Mill entry, the agent checks that the notes still explain both dates and the choice of caption.

**“Could we shorten the caption to ‘East Mill closes, 1964’?”** By now the summary covers Low Bridge. The agent follows the map back to East Mill.

> That would suggest all traffic stopped in 1964. You wanted readers to know freight continued. I’d keep “East Mill’s last passenger train, 1964. The goods service continued until 1966.”
