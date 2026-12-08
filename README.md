# Lode Working

Lode Working is a set of reusable instructions for people who work with an AI assistant on projects that span multiple sessions. It builds on the [Lode Coding](https://fjzeit.github.io/lode) method for software development and extends it to non-coding projects such as research, writing, and planning.

In Lode Coding, the assistant keeps Markdown notes alongside the code as the project develops. Those notes preserve knowledge that can be hard to recover from the code alone, such as why a design was chosen. Lode Working uses the same approach for other kinds of work. A research project, for instance, can keep the evidence behind a conclusion alongside the report. When you return to the project, the reasoning is there for you and your assistant to use.

## Start a project

For a new repository, use the shared practices in `lode-working.md` and any relevant profile to write the project's own `AGENTS.md`. Give it enough detail that an assistant can resume work using the project files alone. [Setup guide](setup.md)

For an existing repository, start with its instructions and current layout. You can incorporate useful practices directly or link to a local copy of `lode-working.md` while adopting them gradually. In either case, the project's own rules take precedence.

| If you're working on… | Guidance to consult during setup |
| --- | --- |
| Software that someone will maintain | [lode-working.md](lode-working.md) and [profiles/software.md](profiles/software.md) |
| An investigation, shortlist, or evidence-based decision | [lode-working.md](lode-working.md) and [profiles/research.md](profiles/research.md) |
| Writing, planning, keeping records, or maintaining a personal reference | [lode-working.md](lode-working.md) |

To have an agent do the setup, give it `setup.md`, the target directory, and the outcome or record you want.

## How it works in practice

At the start of a session, the assistant reads the project's `AGENTS.md` and the handover it names. For a new project, `memory/summary.md` is a useful place for the current objective and next action. As the work progresses, update the handover and give material a separate home when it becomes useful to find or maintain independently.

[See how a fresh session uses a decision recorded in the project summary.](examples/purchasing-handover.md)

## License

The instructions in this repository are available under the [MIT license](LICENSE).
