# Maintainer summary

Lode Working builds on Lode Coding for software development and extends the method to non-coding projects. The [shared practices](../lode-working.md) and optional profiles are the basis for writing project-specific instructions. A returning assistant starts with the target project's `AGENTS.md` and follows it to the current-state file.

**Next step — field trial.** Ask a first-time user to set up a project using only the [setup guide](../setup.md). Give an independent assistant a clean checkout and ask it to identify the project's objective and next action. Record where either participant needs help.

**Verification so far.** In three temporary Git repositories, a fresh process followed the links from `AGENTS.md`. In the new project it recovered the objective and next action from the summary. Both existing projects preserved their local instructions and handover, identified which rules took precedence, and linked successfully to the shared guidance, once at the root and once in an established guidance folder. These checks verified file contents and navigation. The field trial will test whether people and assistants can use them unaided.

The core prompt draws on the original prompt's direct assignment of responsibility and its timing for updates. The non-coding extension preserves dated events when the history is part of the deliverable. [Original Lode Coding prompt](https://github.com/fjzeit/lode/blob/main/prompts/SystemPrompt.txt) · [Repository review and design rationale](repository-review.md)

Keep examples sparse, fictional and broadly applicable. The setup snippets show what belongs in `AGENTS.md` and in the current-state file. The core prompt includes one short entry showing how to record a decision and its rationale. Use the field trial to identify where readers need further guidance.
