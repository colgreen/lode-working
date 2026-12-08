# Initialise project-specific agent instructions

**Status** — Implemented on the working branch, 8 December 2026. This revises the adoption workflow in the [earlier setup and profiles plan](project-setup-and-profiles.md).

## Agreed design

**New repositories.** Use `lode-working.md`, any relevant profile, and the project's purpose to write a project-specific root `AGENTS.md`. It should tell a returning agent where to read the current state, which working practices apply, and where to record decisions. That file is sufficient for day-to-day use. The canonical reusable guidance lives in this repository.

**Existing repositories.** Read the existing `AGENTS.md` and inspect the layout first. Preserve established conventions. For gradual adoption, place `lode-working.md` beside the existing `AGENTS.md` or in the repo's established location for agent guidance. Link to it from `AGENTS.md` and make clear that project-specific rules take precedence. The project can consolidate the guidance later if maintaining both files creates duplication. Drop the dedicated top-level `lode-working/` directory from the default setup.

**Project memory.** For a new repo, suggest `memory/summary.md` as a ready-to-use home for the current objective, state, and next action. `memory/` is the only suggested default folder. An existing handover or status file can serve the same purpose. What matters is that the project's `AGENTS.md` identifies where a fresh session should start.

**Other folders.** Let the agent working in the project choose names and locations that suit the work. Reuse the existing layout and create a separate home when material needs to be found, maintained, or shared independently. Original sources and finished deliverables can have different lifespans or audiences. Folders such as `resources/` and `outputs/` are possible local choices. Keep the reusable guidance at the level of that decision principle.

## Implementation

1. Rewrite the [setup guide](../../setup.md) around the new-repo and existing-repo paths. Show one small project-specific `AGENTS.md` and explain how to incorporate relevant profile guidance. Retain license and attribution guidance for copied material.
2. Revise the [shared instructions](../../lode-working.md) to explain how to decide when a folder earns its place. Keep the concrete starter layout in the setup guide.
3. Align the [README](../../README.md), profile references, and worked handover with both adoption paths. Make clear which files someone should consult during setup and which files the returning agent will actually read.

## Acceptance checks

- In a new repo, a fresh session can start from `AGENTS.md`, locate the current objective, and identify the next action using only project files. The setup works without a separate copy of `lode-working.md` or a dedicated instructions folder.
- In an existing repo with its own instructions and status file, gradual adoption preserves both. The link to any local copy resolves and the agent can tell which rule governs a conflict.
- Both paths leave room for the project's own folder choices. Neither walkthrough requires creating empty directories for future work.

## Verification

Used the setup guide's Markdown snippets in three temporary Git repositories. A new project had only its README, project-specific `AGENTS.md`, and `memory/summary.md`. A fresh process followed the entry point in a clean copy of the tracked files and found both the objective and the first measurement to take.

Two existing-project walkthroughs started with a local rule and an existing handover. One placed the shared file beside `AGENTS.md` and the other used an established guidance folder. Both preserved the original instructions and handover, linked to the local copy, and stated which rule takes precedence. These checks exercise file contents and navigation. A field trial would test how an independent assistant interprets them.
