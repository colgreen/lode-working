# Lode Working

Lode Working is a way to build and maintain project knowledge with an AI assistant. As you work, the assistant records what you learn, why you make important decisions and where to check the evidence.

This body of knowledge is the **Lode**. It lives in files alongside your work, usually in Markdown. You can read, edit and share it independently of the assistant. It also gives the assistant a persistent memory across sessions.

Suppose you want to drop support for an old file format. The code shows how the importer works. Finding out why you kept it might mean searching months of conversations. A short entry in the Lode can save that search.

> North Street was the last shop still sending version 1 files. We agreed to keep the old importer until we’d successfully imported a version 2 file from that shop. See the shop migration checklist.

The checklist now says “File received”. An assistant reading the Lode in a fresh session can point out what’s still missing and check the import log with you before you remove the code.

Lode Working builds on [Lode Coding](https://fjzeit.github.io/lode) for software development and extends the practice to other kinds of work. An author can trace a disputed claim back to its source and find the passages that depend on it. On a building project, someone checking a doorway on site can find the drawing that moved it and the record of who approved the change.

## Would Lode Working help your project?

**Pick a decision you might have to revisit.** Could a colleague or a new assistant find out why you made it, check the evidence and tell whether the reasons still apply? Could you do the same a year from now?

Lode Working can help if you keep explaining the same background or repeating investigations when you return to a project. On a new project you can capture decisions while the reasons are fresh. On an established project with little documentation, the first useful result may be a coherent account of how the pieces fit together. Even a small project can yield knowledge worth keeping after the work ends.

**Already have a knowledge base?** Consider what the method would add. When decisions are well documented and the only difficulty is finding them, a short guide to the existing records may be enough. If you adopt Lode Working, you can build on what you have. For example, the assistant could maintain your existing handover page as the project summary and link to the original records.

**Keeping a Lode useful takes time.** The assistant updates entries as you work without waiting for you to ask. You review important changes, question interpretations and help decide what’s still worth keeping. For a one-off task where you only need the result, that effort may outweigh the benefit.

## How it works in practice

You have the final say. The assistant should challenge your direction when it has grounds for concern and explain the evidence while you can still act on it. This helps you retain **cognitive ownership** of the work. You can explain it, question its assumptions and take responsibility for the result.

At the start of each session, the assistant reads the project’s instructions and **summary**. The summary explains what the project is for, where it stands and how to resume any open work. A **map** points to entries by subject. **Terminology** explains how the project uses particular words. A small project can keep all three in `memory/summary.md` and [split them out](setup.md#from-one-file-to-several) as it grows.

If two records disagree, or the work differs from what the Lode describes, the assistant records the discrepancy and explains why it matters. It can keep gathering evidence. Before making a change that depends on choosing between accounts, it [pauses to discuss the decision with you](lode-working.md#discuss-discrepancies-before-acting). You can delegate specific decisions and still expect to know what changed and why.

A [plan](lode-working.md#let-plans-evolve) gives you a place to explore ideas together, distinguish proposals from agreed work and pick up where you left off. The assistant records lasting findings in the wider Lode as you go. When you ask for a [handover](lode-working.md#leave-the-next-session-a-starting-point), the assistant checks that someone can resume from the summary and any relevant plan.

From time to time, either of you can suggest a separate [review of the Lode](lode-working.md#review-the-lode-periodically) to cover neglected subjects. For example, if the assistant finds the same rule in several places, it can suggest reviewing the related entries together.

## Start a project

To have an assistant do the setup, give it a checkout or a link to the revision of this repository you want to use. Name the target directory and ask it to follow the [setup guide](setup.md). It needs access to the guide, the two shared files and any relevant profiles.

If your project spans several repositories or draws on knowledge maintained elsewhere, tell the assistant where to find those resources and which it may consult or modify.

For a new project, start with a short summary. For an existing project, the assistant [builds the initial Lode](setup.md#build-the-initial-lode) by exploring the work, explaining how its parts fit together and connecting findings to evidence. You can do this even if you have no further work planned.

[Setup ends](setup.md#finish-setup) with a brief report highlighting any serious risks. Significant findings may also warrant a proposed plan. You decide whether and when to take anything further.

The assistant [leaves changes uncommitted for review](lode-working.md#protect-uncommitted-work), including during setup, unless you ask it to commit or explicitly delegate that responsibility.

Each project keeps an unchanged copy of [the core instructions](lode-working.md) and their [licence](LICENSE). The project’s own `AGENTS.md` links to the local core and the summary. Put project-specific rules and any explicit delegation there. Local rules take precedence.

The revision number at the top of `lode-working.md` identifies the pair you have. Use the [changelog](CHANGELOG.md) to decide whether and when to [update your project](setup.md#updating-the-core).

| If you're working on… | Optional guidance for writing local rules |
| --- | --- |
| Software that someone will maintain | [Software profile](profiles/software.md) |
| Investigating a subject or using evidence in writing, planning or progress records | [Research profile](profiles/research.md) |

## Maintaining Lode Working

The [maintainer map](memory/summary.md#map) points to the reasoning behind the method, [how to publish a revision](memory/summary.md#publishing-a-revision) and the work still under discussion.

## License

The instructions in this repository are available under the [MIT license](LICENSE).
