# Lode Working

Lode Working helps you build and maintain project knowledge with an AI agent. As you work, the agent consults and updates a shared record called the **Lode**. It lives in your Git repository, usually as Markdown files. You, your colleagues and other agents can use it without the original conversation.

**[Getting started](#getting-started)** · [Read the AI agent’s instructions](lode-working.md)

A Lode can explain how a system works, how its parts interact and what evidence supports a decision. Even a change you rule out can be worth recording. Suppose an optimisation cuts processing time for large datasets but increases it for the small ones most customers use. Recording why you kept the original code tells the next person when to reconsider.

FJ Zeit’s [Lode Coding](https://fjzeit.github.io/lode) likens accumulated project knowledge to a *lode*, a vein of ore. Lode Working extends the method beyond [software development](profiles/software.md). In [research and writing](profiles/research.md), you can trace conclusions to their sources.

## Would Lode Working help your project?

Do any of these sound familiar?

- “I explained all this in the last session.”
- “We’ve looked into this before. What did we find?”
- “I remember what we decided. I can’t remember why.”
- “My agent keeps suggesting an option we ruled out in the design notes.”

Your agent starts each session with a short project summary and follows links to the details it needs. As work proceeds, it checks whether earlier findings still apply and updates the Lode. You review important changes, question interpretations and correct misunderstandings.

If you can already find and use what you’ve learnt, Lode Working may add little. For a one-off task, setup may take more time than it saves.

## How it works in practice

**You** — “Please add support for delivery dates when importing files from shops.”

The agent finds this entry in the Lode.

> We’re moving all shops to version 2 of the file format to avoid maintaining two importers. North Street is the last shop using version 1.

**AI agent** — “I’d add delivery dates to version 2 only, given the plan to retire version 1. I checked the import logs and North Street still uses version 1. Will they need delivery dates before they switch?”

**You** — “They’ve postponed the switch by six months. We need delivery dates next month. Support both versions for now, even though we’ll have to maintain the feature twice.”

The agent updates both importers and the Lode.

> North Street, the last shop on version 1, needed delivery dates before it could switch to version 2. We added support to both versions. We still plan to retire version 1 when North Street switches so we only have one importer to maintain.

You have the final say. The aim is to retain enough understanding to question assumptions, explain your decisions and take responsibility for the result. We call this **cognitive ownership**.

## Getting started

Start your AI agent in your project folder, which can be empty. It needs to read the guide and linked files, edit local files and use Git.

Give your agent this request.

```text
Please set up Lode Working in this directory using the guide at
https://github.com/colgreen/lode-working/blob/main/setup.md
```

For offline setup, replace the URL with the path to [setup.md](setup.md) in a local copy of this repository.

### What to tell your agent

- **New project.** Describe your goals, constraints and decisions so far.
- **Existing project.** Agree how much to investigate. Explain how you review changes and [which records the agent may maintain](setup.md#existing-project). The [initial investigation](setup.md#build-the-initial-lode) can reveal how the parts fit together and what’s still unclear.

### What to expect

Your agent initialises Git if needed. By default, it creates or updates these files.

- `memory/summary.md` explains the project’s purpose, current state and where to resume.
- `lode-working.md` and `lode-working.LICENSE` contain the shared instructions and licence.
- `AGENTS.md` records local rules and points the agent to the instructions and summary.
- The README tells people where to find the summary and what it covers.

The agent can reorganise the Lode and remove material that has served its purpose, including completed plans. It consults you before major changes to the structure. You can set exceptions during setup.

Setup ends with a brief report that leads with any serious risks. You decide what to pursue. Changes stay uncommitted for review by default.

If your agent doesn’t load `AGENTS.md` automatically, point it there at the start of each session.

[Setup guide](setup.md) · [Local rules and profiles](setup.md#what-to-customise) · [Updating Lode Working](setup.md#updating-the-core)

## About this repository

[This project’s Lode](memory/summary.md) covers [design decisions](memory/design-decisions.md), [practical trials](memory/verification.md#trial-adoptions) and work in progress.

## Licence

Lode Working is available under the [MIT License](LICENSE).
