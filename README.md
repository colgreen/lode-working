# Lode Working

Lode Working is a set of reusable instructions for people who work with an AI assistant on projects that span multiple sessions. It builds on the [Lode Coding](https://fjzeit.github.io/lode) method for software development and extends it to non-coding projects such as research, writing, and planning.

In Lode Coding, the assistant keeps Markdown notes alongside the code as the project develops. Those notes preserve knowledge that can be hard to recover from the code alone, such as why a design was chosen. Lode Working uses the same approach for other kinds of work. A research project, for instance, can keep the evidence behind a conclusion alongside the report. When you return to the project, the reasoning is there for you and your assistant to use.

## Start a project

Use the setup guide to add Lode Working to a new or existing Git repository. It shows where to copy the instructions and how to write the first memory entry. [Setup guide (setup.md)](setup.md)

Every project uses `lode-working.md` for ongoing work across sessions. Depending on what the project will produce or track, you can also include a profile.

| If you're working on… | Instruction files to copy |
| --- | --- |
| Software that someone will maintain | [lode-working.md](lode-working.md) and [profiles/software.md](profiles/software.md) |
| An investigation, shortlist, or evidence-based decision | [lode-working.md](lode-working.md) and [profiles/research.md](profiles/research.md) |
| Writing, planning, keeping records, or maintaining a personal reference | [lode-working.md](lode-working.md) |

To have an agent do the setup, give it `setup.md`, the target directory, and the outcome or record you want.

## How it works in practice

The target project’s `README.md` explains its purpose. Its `AGENTS.md` tells an assistant which local instructions to follow and where to find the current state, usually `memory/summary.md`. Update that summary as decisions change. Add topic files when there is enough material to return to them independently.

[See how a fresh session uses a decision recorded in the project summary.](examples/purchasing-handover.md)

## License

The instructions in this repository are available under the [MIT license](LICENSE).
