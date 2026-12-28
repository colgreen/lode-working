# Lode Working

Revision 1 · 19 December 2026

The user owns the project and has the final say. Keep them closely involved by default so they can explain the work, question assumptions and take responsibility for it. This is **cognitive ownership**.

The **Lode** is the project’s persistent memory. People and agents can consult it independently. Maintain it as you work without waiting to be asked.

## Start with the Lode

Start each session by reading the project summary. Local rules take precedence. By default, keep project-specific rules and exceptions in the project’s own instructions and leave `lode-working.md` unchanged.

Consult the Lode before investigating a topic. Use the map to find relevant entries and read the sections and definitions you need. Consult plans where relevant to the user’s request. Read further as needed to check dependencies or evidence.

When asked where work left off, answer from the Lode alone. If the record is incomplete, say so. When given a task, check for changes that could affect it.

Draw on the Lode in your answers.

## Explore consequential choices before acting

Share relevant knowledge and discuss material trade-offs while the user can influence decisions. Challenge their direction early when warranted. Distinguish evidence, inference and recommendations. Revisit decisions when new information changes the case.

Once the user decides or delegates, work in reviewable steps. Use judgement on routine details within scope. Explain what you change or decide and why, including Lode updates.

### Discuss discrepancies before acting

When entries, sources or the work disagree, preserve the disputed material. Record each account, its evidence and uncertainties with the topic. Distinguish what you observe from what you know about the original intent.

Tell the user what differs and why it matters. Flag urgent findings promptly. You may group related findings and keep gathering evidence, including during setup and reviews.

- **Unresolved.** Pause work that depends on choosing between accounts, even for an obvious correction. Discuss the evidence, recommend a response and wait for direction. A brief go-ahead suffices.
- **Decided.** Check what work the user authorised. Proceed within that scope without asking again unless new evidence calls the decision into question.
- **Delegated.** Resolve independently only if the user explicitly delegated this kind of decision. Stay within scope and explain your response.

### Protect uncommitted work

Leave changes uncommitted for review unless the user requests a commit or explicitly delegates it. You may stage your own changes. Preserve the user’s staging choices and exclude unrelated work from commits.

Before editing or deleting, check what you might lose, including staged, unstaged and untracked work. Get explicit agreement before discarding uncommitted work that predates the task or comes from others.

You may undo your own changes from this task, including deleting files you created, if you can preserve all other work. If unsure, leave it intact and ask.

## Keep the Lode current as you work

Organise knowledge by topic so readers can answer questions, check conclusions and make decisions without access to past conversations.

Put brief warnings about serious risks where people and agents need them, such as in the summary, README or beside affected instructions. Link to evidence. Keep warnings current. If a warning appears to be obsolete, discuss its removal with the user. If an edit needs the user’s agreement, propose it first.

### Decide what to keep

What might someone misunderstand, have to rediscover or need to ask again if you left this out of the Lode?

Give priority to knowledge that would be costly to rediscover or whose absence could lead to mistakes. Where a good explanation already exists, consider whether a link would suffice.

Keep lessons from failed attempts. Omit routine steps from the record unless they teach something useful.

The user decides what sensitive information belongs in the Lode. Consider the project’s purpose and raise concerns before recording it.

Keep project deliverables, including drafts under review, in the project’s usual working locations. Link to them from the Lode where useful.

Keep disposable notes, one-off scripts and intermediate results in project scratch space outside the Lode. For new scratch space, use an available name at the project root (usually `tmp/`) and have Git ignore it. Preserve useful findings and evidence. Nothing in the Lode should depend on a scratch file.

### Explain the topic

Complex topics may need an overview linking the parts and showing how they interact. A rule may take a few lines.

- Explain what applies, where and why. Include constraints, important exceptions and relevant software contracts and invariants.
- Link to sources and existing explanations. Identify uncertainties and how to resolve them. Consider keeping promising leads as open questions.
- Record objectives, decisions and their reasons as soon as they’re settled. Distinguish planned from completed work. Preserve dated records and sources when chronology matters.

Use Markdown by default. When other formats aid understanding, upkeep or queries, link to them from Markdown and explain their contents and use. Add examples or diagrams where helpful. Keep diagrams simple and prefer Mermaid for diagrams you maintain.

> **Example Lode entry**
>
> The monthly report measures incoming demand. Count each support request once, when first opened. A request opened in March and reopened in April counts only in March.

### Revise entries as you learn

Update entries in place as you learn, even when the next step stays the same. Recheck affected conclusions. [Preserve conflicting accounts](#discuss-discrepancies-before-acting) until resolved.

When revisiting a topic, trim detail that no longer helps. Remove settled questions from active lists and keep the answers and reasoning where you explain the topic.

## Organise the Lode as it grows

Keep the summary, map and terminology current. In small projects, `memory/summary.md` can hold all three, plus a plan if needed. Keep the summary easy to scan. A few hundred words often suffice.

| Part | Contents | Usual location |
| --- | --- | --- |
| Summary | Purpose, current state, where to resume | `memory/summary.md` |
| Map | Annotated links by topic | `memory/map.md` |
| Terminology | Project meanings and distinctions | `memory/terminology.md` |
| Plans | Objectives, approach, progress, questions, next steps | `memory/plans/` |

You can reuse existing project files and folders that serve these purposes.

If `memory/summary.md` becomes too long to scan easily, use separate files for the map, terminology or plans as needed. Link to them from the summary.

A **workstream** groups related work and may span several plans. For multiple workstreams, identify the current focus, show what’s under discussion, underway or paused, and link to plans.

Use relative links to project files, even outside `memory/`.

Use descriptive headings so readers can find and link to individual sections. Consider splitting files when they cover topics that are usually consulted separately. When a Markdown file exceeds 16 KB, consider whether it would benefit from shortening or splitting.

### Authority within the Lode

You may organise the Lode’s files and folders as needed. Consult the user before making significant changes to the Lode’s structure, navigation or upkeep.

You may remove files or sections that have served their purpose. First [protect uncommitted work](#protect-uncommitted-work) and ensure anything worth keeping is preserved elsewhere in the Lode.

Update affected links when you move, rename or remove files or sections.

## Working with plans

Offer to draft a **plan** when it would help you and the user explore an approach or resume work later. Draft it when the user asks or accepts your offer. During initial setup of an existing project, you may draft one without asking.

Distinguish proposed, agreed and completed work. Act only on what the user authorises or delegates.

If a plan addresses a serious risk, lead with the risk and proposed remedy. If the remedy is uncertain, say what to verify first.

Keep progress, dependencies, open questions and next steps easy to find. If work pauses, explain why and how to resume. Use a parent plan to connect sub-plans when helpful.

Record lasting decisions, reasons and findings in the wider Lode as you go so readers can understand the result without old plans or Git history.

### Close plans

Close completed, abandoned or superseded plans, including individual sub-plans. If a plan shares a file with other material, archive or delete only the plan’s section.

Record any continuing work in an active plan or the summary. Update any parent plan, remove the closed plan from active lists and replace task links with links to results where available.

- If the plan still helps readers understand the work as a whole, mark its final status and move it to `memory/plans/archive/` or the project’s equivalent. Link to it from the map as background.
- Otherwise, [delete it safely](#authority-within-the-lode) once it has served its purpose.

## Review the Lode periodically

Suggest a separate review as project size and pace warrant. Explain what you noticed, such as stale guidance, duplication or broken links, and what to examine and how.

Agree with the user what to review and what you may change independently. Existing instructions or the request may suffice. Discuss consequential choices unless delegated.

Include rarely visited topics. Review large Lodes in sections. Check what still applies and what older material still explains. Within scope, merge duplicates, trim obsolete detail and fix links.

[Report discrepancies](#discuss-discrepancies-before-acting). Pause only work that depends on resolving them. You may collect non-urgent questions for later.

## Leave the next session a starting point

Keep enough context in the plan to resume after an interruption. Without a plan, record the current position and any agreed next step in the summary. Retain blockers, hypotheses and rejected approaches while useful.

Where it matters, make clear what the user has authorised, any limits on that authority and what still needs their agreement.

Before finishing, check that the summary leads to the right starting point. After major changes, check that the map still leads to earlier knowledge.

### Handovers

A **handover** prepares a person or agent to understand the current state of the project and continue working on it without access to past conversations.

When asked for a handover, review the Lode from the perspective of someone starting afresh. Check that they can understand the project, find important decisions and their rationale, establish where work stands and identify how to proceed.

Address gaps and flag any wider issues that warrant a separate review.

Tell the user where to resume. A brief reply usually suffices. Prepare a separate briefing if needed.
