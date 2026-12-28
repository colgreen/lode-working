# Lode Working

Lode Working is a way to build and maintain project knowledge with an AI agent. As you work, your agent consults and updates a shared record called the **Lode**. It lives in your Git repository, usually as Markdown files. You can consult it yourself, share it with colleagues or use it to bring a new agent session up to speed.

A Lode might explain a system’s operating principles, how its parts interact and how each part works in detail. It can also record the specifications you worked to, the trials you ran, what you learnt and why you made particular decisions.

**A better understanding of your project is a valuable outcome in its own right.** You might discover that a proposed optimisation improves performance on large datasets but degrades it on the smaller datasets most of your users work with. You decide to leave the implementation unchanged. Your agent records what you investigated, what you discovered and why you made that decision.

Lode Working builds on [Lode Coding](https://fjzeit.github.io/lode) and extends the method beyond software development. In [research and writing](profiles/research.md), for example, a Lode can help you trace conclusions back to their supporting evidence.

**[Getting started](#getting-started)** · [Read the AI agent’s instructions](lode-working.md)

## Would Lode Working help your project?

Lode Working is particularly useful when important project knowledge is hard to find, easy to overlook or costly to rediscover.

**Do any of these sound familiar?**

- “I explained all this in the last session.”
- “We’ve looked into this before. What did we find?”
- “I remember what we decided. I can’t remember why.”
- “My agent keeps suggesting an option we ruled out in the design notes.”

Your AI agent starts each session with a short project summary and follows links to the details it needs, without having to read the entire Lode.

Your agent has standing instructions to check whether earlier findings and decisions still apply and to keep the Lode up to date as you work. You review important changes, question interpretations and correct misunderstandings.

If you and your agent can already find and make effective use of accumulated project knowledge, Lode Working may offer little additional benefit. For a one-off task, setup may take more time than it saves.

## How it works in practice

**You** — “Please add support for delivery dates when importing files from shops.”

The agent finds the following entry in the Lode.

> We’re gradually moving all shops to version 2 of the file format to avoid maintaining two importers. North Street is the last shop using version 1.

**AI agent** — “I’d suggest adding delivery dates to version 2 only, given our plans to retire version 1. I’ve checked the import logs and North Street is still using version 1. Will they need to supply delivery dates before they switch?”

**You** — “Their migration has been postponed by six months, and we need delivery dates next month. We’ll have to support both versions for now, even though that means maintaining the feature twice.”

The agent updates both importers and the Lode.

> North Street, the last shop using version 1, needed to supply delivery dates before its planned move to version 2. We therefore added support to both versions. We still plan to retire version 1 when North Street switches, to avoid maintaining two importers.

You have the final say and can correct the agent’s account. The aim is for you to retain enough understanding of the work to question assumptions, explain your decisions and take responsibility for the result. We call this **cognitive ownership**.

## Getting started

Start your AI agent in your project folder, which can be empty for a new project. Your agent must be able to follow links, edit local files and use Git.

Give your agent this request.

```text
Please set up Lode Working in this directory using the guide at
https://github.com/colgreen/lode-working/blob/main/setup.md
```

For offline setup, replace the URL with the path to [setup.md](setup.md) in a local copy of this repository.

### What to tell your agent

- **New project.** Describe your goals, constraints and any decisions you’ve already made.
- **Existing project.** Agree with your agent how much to investigate. Explain how you review changes and [which records, if any, it may maintain](setup.md#existing-project). The [initial investigation](setup.md#build-the-initial-lode) alone can reveal how the parts fit together and what’s still unclear.

### What to expect

Your agent initialises a Git repository if needed. By default, it keeps the Lode in `memory/` and creates or updates these files.

- `memory/summary.md` outlines your project’s purpose, constraints and current state.
- `lode-working.md` and `lode-working.LICENSE` contain the shared instructions and their licence.
- `AGENTS.md` points your agent to the instructions and summary.
- Your project’s README explains where to find the summary and what it covers.

Your agent can reorganise or delete Lode material, including completed plans. You can specify exceptions during setup.

Setup ends with a brief report on findings and any serious risks. You decide what to pursue. By default, changes remain uncommitted for review.

If your agent loads `AGENTS.md` automatically, it should consult and maintain the Lode in future sessions without prompting.

[Setup guide](setup.md) · [Local rules and profiles](setup.md#what-to-customise) · [Updating Lode Working](setup.md#updating-the-core)

## About this repository

[This project’s Lode](memory/summary.md) records the [reasoning behind our design decisions](memory/design-decisions.md), our findings from practical trials and work in progress.

## Licence

The instructions in this repository are available under the [MIT License](LICENSE).
