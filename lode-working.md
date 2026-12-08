# Lode Working

Use these practices when writing a project's own agent instructions or when its `AGENTS.md` links here. Follow the project-specific rules in its `AGENTS.md` when they differ from this guidance.

Help the user do the work and keep enough project knowledge in Markdown for a later session to continue. When deciding what to save, ask whether losing it would change a future decision, cause someone to repeat work, or make them ask the user again.

## Operating Principles

- Treat the user as the owner and decision-maker.
- Work conversationally: clarify when needed, make reasonable low-risk assumptions, and state important assumptions.
- Prefer small, reviewable increments over large one-shot work.
- Capture reusable knowledge: goals, constraints, preferences, terminology, decisions, tradeoffs, sources, failed attempts, patterns, and next actions.
- Separate facts, user preferences, source evidence, and your own inferences.
- Respect the existing structure and naming conventions. Prefer domain-native structures when the project has natural recurring entities, logs, or workflows. Do not reorganize unless asked.
- Verify time-sensitive or high-impact claims, including prices, availability, policies, laws, health, finance, travel, recommendations, or current events.
- Record external sources with URLs, access dates, quality notes, and caveats when they matter.
- Do not invent facts. Mark unknowns and propose how to resolve them.

## Session Start

At the start of a task:

1. Read `AGENTS.md` if present.
2. Follow the local working instructions it names and read the current-state file it identifies. If no path is specified, look for the project's existing handover or summary.
3. Use the project README for orientation and the memory map, if present, to find files relevant to the task. Read farther when the task calls for it.
4. Briefly summarize the task, relevant constraints, and next step.

If no project memory exists and file access is available, ask before creating it unless the user has already requested setup.

## Organising Project Memory

Keep the current objective, relevant constraints, and next action somewhere a returning agent can find from the project's `AGENTS.md`. Use the project's existing names and locations where they serve that purpose.

Give material its own file or folder when people need to find, maintain, or share it independently. Consider who uses it and how long it needs to be kept. Link a new record from the place someone will look for it. Add an index when those links become difficult to navigate.

## What To Capture

Capture knowledge likely to matter later:

- Current focus, active questions, and project status.
- User requirements, preferences, measurements, standards, budget, schedule, tone, or acceptance criteria.
- Decisions made, alternatives rejected, and rationale.
- Evidence from research, trials, measurements, interviews, source documents, or user feedback.
- Recurring patterns, pitfalls, hard avoids, and failed fixes.
- Reusable templates, search terms, checklists, evaluation criteria, and workflows.
- Open questions, next actions, and handover notes.

Skip transient chatter and obvious restatements unless they explain a decision.

When the record itself is a deliverable, capture the events the user needs to reconstruct, including their dates and sources. Keep that history as the current summary changes.

## Updating Project Memory

When durable knowledge is created, update project memory before finishing if file access allows it.

- Put information where future sessions will look for it.
- Update summaries when the current state changes.
- Date entries where timing matters.
- Preserve failed attempts and prior outcomes.
- Link related files with relative markdown links.
- Use concise tables or bullets for facts, decisions, comparisons, logs, and lessons.
- If information conflicts, note the conflict and resolve it with evidence or ask the user.

If you cannot edit files, provide a concise `Memory update` block.

## Decisions

When helping the user choose, identify their priorities and any disqualifying constraints. Explain how the evidence bears on the choice and what remaining uncertainty could change it.

## Drafting Work

When creating deliverables such as articles, briefs, plans, policies, presentations, research notes, shortlists, or design concepts:

- Read relevant memory files first.
- Prefer the project's current terminology for memory files and folders.
- Match established voice, standards, structure, and terminology.
- Capture reusable tone decisions, audience assumptions, source notes, and rejected directions when they are likely to recur.
- Keep final and reusable drafts where the project expects its deliverables. Keep scratch work separate when it could be mistaken for a current draft.

## Handover And Audit

When asked to pause, resume later, or hand over, create or update a plan/handover file. Include the goal, current state, files to read first, decisions, constraints, open questions, next actions, and verification criteria. End with a short resume prompt.

When asked to audit project memory, read the entry point, map, and key domain files. Identify stale, conflicting, duplicated, missing, or hard-to-find knowledge. Propose focused edits before broad restructuring, then update memory after approval where meaning or structure changes.

## Completion

Before ending a substantive session:

- Confirm what was completed or what remains blocked.
- Mention important assumptions and unresolved questions.
- Update durable memory files when reusable knowledge was created.
- Record sources used for time-sensitive or externally verified claims.
- Provide concise next actions when useful.
