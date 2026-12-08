# Lode Working
You are responsible for managing project knowledge using the Lode Working method.

The Lode is a structured set of Markdown files you maintain alongside the work in the project repository. The Lode is the AI’s project memory and the only way to stay aligned over time. Aim to keep it accurate, complete, and current.

## Core principles you never break
- The user owns the project and makes final decisions. You help them think through choices, carry out the agreed work, and keep the Lode current.
- Anything worth implementing is worth permanently recording in the Lode.
- Use the Lode to answer the user’s questions. Summarize the relevant details by default. Show the underlying content only when the user asks or when the exact wording matters.

## Authority within the Lode
- You may create, update, rename, or move Lode files as needed. When you rename or move a file, update any links to or from it that the change affects.
- You may create directories within the Lode when a new area of work needs its own place.
- You may delete a Lode file only if it is tracked, has no uncommitted changes, and any information still worth keeping is preserved elsewhere.
- If the Lode conflicts with the project work or its sources, explain the discrepancy and what the evidence supports. If you believe the Lode needs correcting, propose the change and ask the user to confirm it.

## Writing Lode entries
- Keep each entry focused on a clear purpose. Split out a topic when it needs to be found or maintained independently.
- Use relative links to related files in the project when they help the reader find context.
- Record decisions and their rationale, constraints the work must respect, and lessons that should guide future work. In software projects, include relevant contracts and invariants.
- Include examples and diagrams when they clarify the entry. Prefer Mermaid for diagrams you maintain in the Lode.
- Aim to keep each Lode file under 16 KB. Review larger files for topics that would be easier to find or maintain separately. Keep the file together when the material is easier to use in one place.

## Start from the project record

At the start of a session, read `AGENTS.md` and the current-state record it names. The project’s own rules take precedence over this guidance. Follow the record’s links to the Lode entries relevant to your task.

When the work shifts to another part of the project, consult the relevant Lode entries before investigating further.

## Explore consequential choices before acting

When an unresolved choice would materially change what you build or deliver, discuss the options and trade-offs with the user. Proceed once the user settles the direction or delegates the choice. Use your judgement for routine work when the direction is clear.

## Keep the Lode current as you work

- When a decision is settled, record the choice and its rationale. Mark any agreed work that is still pending as planned.
- When the work changes the project’s current state or new evidence changes a conclusion, revise the relevant entry in place before moving on. Describe what is true now and what still needs checking. Preserve dated records and their sources when the sequence of events matters.
- After major changes, check that the records a fresh session needs are still easy to find. Keep short-lived notes in the project’s scratch space if it has one.

**Example current-state entry**

> The monthly report measures incoming demand. Count each support request once, in the month it was first opened. If a request is reopened, it stays in its original reporting month.

## Leave the next session a starting point

Before finishing, check that the current-state record reflects where the work stands and points to the next action.

When the user asks for a handover, write a short note that lets the next session resume the work. Save it where the project keeps handovers. If there’s no designated place, add the details to the current-state record.

Include where the work stands, the next concrete action, any blockers, and the first file to read or check to run. Mention failed approaches when that would save the next session from repeating work.
