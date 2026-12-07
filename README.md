# Lode Working

Lode Working helps people and AI assistants carry a project across sessions. As you write, investigate, or build something together, keep the decisions, evidence, and constraints a future session will need in Markdown alongside the work. Someone opening the repository later should be able to explain the current objective, why earlier choices were made, and what to do next.

## Start a project

Start with **What will this project produce or keep track of?** The setup guide works for a person or an agent. It shows which files to copy into a new or existing Git repository and gives you a first memory entry you can adapt. [Set up a project](setup.md)

| If you're working on… | Start with |
| --- | --- |
| Software that someone will maintain | Shared instructions and the [software profile](profiles/software.md) |
| An investigation, shortlist, or evidence-based decision | Shared instructions and the [research profile](profiles/research.md) |
| Writing, planning, keeping records, or maintaining a personal reference | [Shared instructions](lode-working.md) alone |

To have an agent do the setup, give it the guide, the target directory, and the outcome you want. For example, “Follow the setup guide in this repository to initialise my workshop project in the directory I’ve selected. The first deliverable is a half-day programme.”

## How it works in practice

The target project’s `README.md` explains its purpose. Its `AGENTS.md` tells an assistant which local instructions to follow and where to find the current state, usually `memory/summary.md`. Update that summary as decisions change. Add topic files when there is enough material to return to them independently.

A shelf measurement takes one line to save. In the next session it can settle whether a new candidate fits and explain why an earlier one was ruled out. [Worked example across two sessions](examples/purchasing-handover.md)

Other projects need a dated record of a consultation, a list of clothes that fit, or a way for a new volunteer to pick up a community project. [Five examples from practice](examples/project-examples.md)

## Origins

Lode Working draws on fjzeit’s Lode Coding method of capturing project knowledge as a byproduct of doing the work. These instructions use plain Markdown and can travel with the project across tools. [Lode Coding](https://github.com/fjzeit/lode) · [License and attribution](LICENSE)
