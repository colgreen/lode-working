# Lode Working

Lode Working is a set of reusable instructions for people who work with an AI assistant on long-running projects. It builds on the [Lode Coding](https://fjzeit.github.io/lode) method for software development. As software evolves, a maintainer may need to know why an interface still accepts an old format and which clients depend on it. Lode Coding keeps that reasoning in Markdown alongside the code.

Lode Working extends that practice to other projects where earlier work shapes later decisions. When revising a research paper, a long-form article, or a book, an author can trace a disputed claim back to its source and find the passages that depend on it. On a building project, someone checking a doorway on site months later can find the drawing that moved it and the record of who approved the change.

## Start a project

For a new repository, use the shared practices in `lode-working.md` and any relevant profile to write the project's own `AGENTS.md`. Give it enough detail that an assistant can resume work using the project files alone. [Setup guide](setup.md)

For an existing repository, start with its instructions and current layout. You can incorporate useful practices directly or link to a local copy of `lode-working.md` while adopting them gradually. In either case, the project's own rules take precedence.

| If you're working on… | Guidance to consult during setup |
| --- | --- |
| Software that someone will maintain | [lode-working.md](lode-working.md) and [profiles/software.md](profiles/software.md) |
| Investigating a subject or using evidence in writing, planning, or progress records | [lode-working.md](lode-working.md) and [profiles/research.md](profiles/research.md) |
| Keeping track of decisions, progress, and next steps in any project | [lode-working.md](lode-working.md) |

To have an agent do the setup, give it `setup.md`, the target directory, and the outcome or record you want.

## How it works in practice

At the start of a session, the assistant reads the project's `AGENTS.md` and the handover it names. For a new project, `memory/summary.md` is a useful place for the current objective and next action. As the work progresses, update the handover and give material a separate home when it becomes useful to find or maintain independently.

## License

The instructions in this repository are available under the [MIT license](LICENSE).
