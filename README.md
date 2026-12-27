# Lode Working

Lode Working is a way to build and maintain project knowledge with an AI assistant. Your assistant consults and updates a shared record of how your project works, where you want it to go and why.

That record is the **Lode**. It lives in your Git repository, usually as Markdown files. You can consult it yourself, share it with colleagues or bring a new assistant up to speed.

Lode Working builds on [Lode Coding](https://fjzeit.github.io/lode) and extends the method to [research, writing](profiles/research.md) and other kinds of project.

**[Getting started](#getting-started)** · [Read the assistant’s instructions](lode-working.md)

## Would Lode Working help your project?

An AI assistant can learn a great deal about a software project by examining its source code, tests, documentation and Git history. Reconstructing that understanding in every session takes time and consumes tokens. Some of the knowledge behind the project’s decisions may already have been lost.

Even a thorough understanding of how a project works today may tell you little about where it’s heading. The most common design pattern in your codebase may be the very one you’re trying to phase out.

A well-maintained Lode gives the assistant a head start. It preserves knowledge accumulated over the lifetime of the project and helps keep individual changes consistent with your wider objectives and strategy.

Starting from a short summary, the assistant can follow links to decisions relevant to the current task and check the evidence at its source.

Your assistant keeps the Lode up to date as you work. Your role is to review important changes, question interpretations and correct misunderstandings.

On an established project with little documentation, the [initial investigation](setup.md#build-the-initial-lode) can be valuable in its own right. The assistant pieces together how the project works, identifies gaps in understanding and establishes a foundation for future work.

Think of a decision you might have to revisit. Could a colleague or a new assistant find out why you made it, check the evidence and tell whether the reasons still apply?

If you frequently have to explain the same background or repeat earlier investigations, maintaining a Lode may be worthwhile. If your existing documentation already serves you well, the benefits may be modest. For a one-off task, setup may take more time than it saves.

## How it works in practice

Give your assistant a task as you normally would. It’s the assistant’s responsibility to consult the Lode and keep it up to date as you work.

**You** — “Please add support for delivery dates to our shop imports.”

The assistant finds the following entry in the Lode.

> We’re gradually moving all shops to version 2 of the file format to avoid maintaining two importers. North Street is the last shop using version 1.

**Assistant** — “I’d suggest adding delivery dates to version 2 only, given our plans to retire version 1. I’ve checked the import logs and North Street is still using version 1. Will they need to supply delivery dates before they switch?”

**You** — “Their migration has been postponed by six months, and we need delivery dates next month. We’ll have to support both versions for now, even though that means maintaining the feature twice.”

The assistant updates both importers and the Lode.

> North Street’s six-month delay meant both versions needed delivery dates. We still plan to retire version 1 when North Street switches.

You have the final say and can correct the assistant’s account. The aim is for you to retain enough understanding of the work to question assumptions, explain your decisions and take responsibility for the result. We call this **cognitive ownership**.

## Getting started

Start your AI assistant in your project folder. For a new project, this can be an empty folder.

If your project isn’t already under Git version control, your assistant will initialise a Git repository during setup.

Your assistant needs to be able to read the setup guide, follow links, edit local files and use Git.

Give your assistant the following request.

```text
Please set up Lode Working in this directory using the guide at
https://github.com/colgreen/lode-working/blob/main/setup.md
```

For offline setup or a specific revision, replace the URL with the path to [setup.md](setup.md) in a local checkout.

If you’re starting from scratch, describe what you want to achieve. Explain any objectives, constraints or decisions the assistant might otherwise be unaware of. Point it to relevant material in other repositories where appropriate.

If you have existing documentation, you decide where to keep it and which records, if any, the assistant may maintain as part of the Lode. Tell the assistant how you handle updates and reviews. The assistant can reorganise and remove Lode material, including deleting completed plans. You can specify exceptions during setup.

### What to expect

The assistant creates or updates a short summary of your project, including its purpose and any known constraints.

For an existing project, agree with your assistant how much investigation to undertake during setup. On a large project, you might prefer a brief initial overview and a plan for a more detailed investigation over subsequent sessions.

The assistant copies the Lode Working instructions and their licence into your project. It creates or updates `AGENTS.md` so your assistant can find the instructions and project summary in future sessions. In your project’s README, it explains what the summary covers and where to find it, usually with a link.

Setup concludes with a brief report highlighting the main findings and any serious risks. You decide which findings to pursue. Changes are left uncommitted for your review by default.

In future sessions, give your assistant tasks as you normally would. If it loads `AGENTS.md` automatically, it should consult and maintain the Lode without prompting.

[Setup guide](setup.md) · [Local rules and profiles](setup.md#what-to-customise) · [Updating Lode Working](setup.md#updating-the-core)

## About this repository

[This project’s Lode](memory/summary.md) records the [reasoning behind our design decisions](memory/design-decisions.md), our findings from practical trials and work in progress.

## Licence

The instructions in this repository are available under the [MIT License](LICENSE).
