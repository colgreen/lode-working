# Lode Working

Lode Working is a way to build and maintain project knowledge with an AI assistant. As you work, the assistant records what you learn, why you make important decisions and where to check the evidence.

This body of knowledge is the **Lode**. It lives alongside your work, usually in Markdown files, and gives the assistant a persistent memory across sessions. When you share the project, readers can follow the README to the Lode and consult it independently of the assistant.

Suppose you want to drop support for an old file format. The code shows how the importer works. Finding out why you kept it might mean searching months of conversations. A short entry in the Lode can save that search.

> North Street was the last shop still sending version 1 files. We agreed to keep the old importer until we’d successfully imported a version 2 file from that shop. See the shop migration checklist.

The checklist now says “File received”. An assistant reading the Lode in a fresh session can point out what’s still missing and check the import log with you before you remove the code.

Lode Working builds on [Lode Coding](https://fjzeit.github.io/lode) for software development and extends the practice to other kinds of work. An author can trace a disputed claim back to its source and find the passages that depend on it. On a building project, someone checking a doorway on site can find the drawing that moved it and the record of who approved the change.

## Would Lode Working help your project?

**Pick a decision you might have to revisit.** Could a colleague or a new assistant find out why you made it, check the evidence and tell whether the reasons still apply? Could you do the same a year from now?

Lode Working can help if you keep explaining the same background or repeating investigations when you return to a project. On a new project you can capture decisions while the reasons are fresh. On an established project with little documentation, the first useful result may be a coherent account of how the pieces fit together. Even a small project can yield knowledge worth keeping after the work ends.

**Already have a knowledge base?** Consider what the method would add. When decisions are well documented and the only difficulty is finding them, a short guide to the existing records may be enough.

If you adopt Lode Working, you decide which existing records the assistant maintains as part of the Lode and which it uses only as references. For example, you might ask the assistant to keep your project summary up to date while leaving approved plans unchanged.

By default, the assistant can [revise and reorganise the Lode](lode-working.md#authority-within-the-lode) and remove material that has served its purpose. When [closing a plan](lode-working.md#close-plans), it preserves lasting findings in the wider Lode. It archives the plan if it still helps explain the work and otherwise deletes it. You can set your own rules in the project’s `AGENTS.md`, such as “Archive every completed plan.”

**Keeping a Lode useful takes time.** The assistant updates entries as you work without waiting for you to ask. You review important changes, question interpretations and help decide what’s still worth keeping. For a one-off task where you only need the result, that effort may outweigh the benefit.

## How it works in practice

You have the final say. The assistant should challenge your direction when it has grounds for concern and explain the evidence while you can still act on it. This helps you retain **cognitive ownership** of the work. You can explain it, question its assumptions and take responsibility for the result.

At the start of each session, the assistant reads the project’s instructions and **summary**. The summary explains what the project is for, where it stands and how to resume any open work. A **map** points to entries by subject. **Terminology** explains how the project uses particular words. A small project can keep all three in `memory/summary.md` and [split them out](setup.md#from-one-file-to-several) as it grows.

If two records disagree, or the work differs from what the Lode describes, the assistant records the discrepancy and explains why it matters. It can keep gathering evidence. Before making a change that depends on choosing between accounts, it [pauses to discuss the decision with you](lode-working.md#discuss-discrepancies-before-acting). You can delegate specific decisions and still expect to know what changed and why.

A [plan](lode-working.md#working-with-plans) gives you a place to explore ideas together, distinguish proposals from agreed work and pick up where you left off. The assistant records lasting findings in the wider Lode as you go. When you ask for a [handover](lode-working.md#handovers), the assistant checks that someone can resume from the summary and any relevant plan.

From time to time, either of you can suggest a separate [review of the Lode](lode-working.md#review-the-lode-periodically) to cover neglected subjects. If a rule appears in several places, you might compare the entries together or ask the assistant to consolidate duplicates and bring any disagreements to you.

## Start a project

Lode Working assumes you use Git to track changes to your work and the Lode. You can use an [existing Git repository](setup.md#existing-repository) or have the assistant [initialise one in an empty directory](setup.md#new-repository).

Start your assistant in the target directory and give it this request.

```text
Please set up Lode Working in this directory using the guide at
https://github.com/colgreen/lode-working/blob/main/setup.md
```

We publish changes on `main`. For offline setup or a specific revision, replace the URL with the path to the [setup guide](setup.md) in a checkout of this repository. The assistant needs access to the guide, the two shared files and any relevant profiles.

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
