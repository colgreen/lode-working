# Lode Working

Lode Working is a way to build a lasting body of project knowledge as you work with an AI assistant. We call this body of knowledge the **Lode**. The assistant maintains it alongside the work, using Markdown by default. You can consult it directly to understand a decision or check a finding. It also gives the assistant a persistent memory across sessions.

The method builds on [Lode Coding](https://fjzeit.github.io/lode) for software development. Suppose you propose dropping support for an old file format. The Lode records why the software still accepts it and which clients depend on it. The assistant can check whether those clients have migrated and warn you if the change would break a client’s import process.

Lode Working extends that practice to other projects where earlier work shapes later decisions. When revising a research paper, a long-form article, or a book, an author can trace a disputed claim back to its source and find the passages that depend on it. On a building project, someone checking a doorway on site months later can find the drawing that moved it and the record of who approved the change.

## Start a project

Follow the [setup guide](setup.md) to put an unchanged copy of [the core instructions](lode-working.md) and their [licence](LICENSE) in your project. Use the project's own `AGENTS.md` to link to the local core and the project summary or its existing equivalent. Put project-specific rules in `AGENTS.md`, including any decisions you choose to delegate.

This keeps the method consistent across projects and lets each project choose when to adopt updates. Existing instructions and handovers stay in place. Local rules take precedence.

| If you're working on… | Optional guidance for writing local rules |
| --- | --- |
| Software that someone will maintain | [Software profile](profiles/software.md) |
| Investigating a subject or using evidence in writing, planning or progress records | [Research profile](profiles/research.md) |

To have an assistant do the setup, give it a checkout or a link to the revision of this repository you want to use. Name the target directory and ask it to follow `setup.md`. It will need the files linked from the guide.

You can adopt Lode Working in an existing project even if you have no further work planned. The assistant [builds the initial Lode](setup.md#build-the-initial-lode) by exploring the project, explaining how its parts fit together and connecting important decisions and findings to their evidence. [Setup ends](setup.md#finish-setup) with a brief report. Significant findings may also warrant a draft plan for your consideration. You decide whether and when to take anything further.

## How it works in practice

At the start of a session, the assistant reads the project's `AGENTS.md`, the shared instructions and the **summary**. The summary explains what the project is for, where it stands and how to resume any open work. The **map** helps you find a subject even after work has moved on. **Terminology** explains how the project uses particular words.

A small project can keep all three and its plan in `memory/summary.md`. As the project grows, the assistant can [split them into separate files](setup.md#from-one-file-to-several) using familiar names across projects.

You and the assistant work as collaborators. A central aim of [Lode Coding](https://fjzeit.github.io/lode) is **cognitive ownership**. You stay closely involved so you can explain the work, question its assumptions and take responsibility for the result. The assistant should challenge your direction when it has grounds for concern. You have the final say.

The assistant [leaves changes uncommitted for review](lode-working.md#protect-uncommitted-work), including during setup, unless you ask it to commit or explicitly delegate that responsibility.

If two records disagree, or the work differs from what the Lode describes, the assistant records the discrepancy and explains why it matters. It can continue gathering knowledge while the question stays open. If a change depends on choosing between accounts, the assistant [pauses to discuss it with you](lode-working.md#discuss-discrepancies-before-acting). You might agree with a suggested correction straight away or reconsider the original decision together. You can explicitly delegate more decisions for a particular project and still expect to know what the assistant changes and why.

A [plan](lode-working.md#let-plans-evolve) gives you a place to explore possibilities together and track progress. You can agree to carry out one part while still discussing another. The assistant records what you’ve agreed, what’s done and what remains open. Lasting findings go into the wider Lode as you work, so a short-lived plan can go when its job is done. A high-level plan can still explain how the parts of a major project fit together.

Ask for a [handover](lode-working.md#leave-the-next-session-a-starting-point) and the assistant checks that someone can resume from the relevant plan, or directly from the summary if there’s no plan. It fills any gaps and points you or a new collaborator to the first question, file or test. A separate handover document is rarely needed.

From time to time, either of you can suggest a separate [review of the Lode](lode-working.md#review-the-lode-periodically) to cover neglected subjects. For example, if the assistant finds the same rule in several places, it can suggest reviewing the related entries together.

## Maintaining Lode Working

The [maintainer map](memory/summary.md#map) points to the reasoning behind the method and the work still under discussion.

## License

The instructions in this repository are available under the [MIT license](LICENSE).
