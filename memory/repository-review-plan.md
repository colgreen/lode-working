# Repository review follow-up plan

Review of 8 December 2026. The proposed changes keep one shared core, optional profiles, and a project-owned `AGENTS.md` that points to the current objective and next action.

## Proposed changes

1. **Clarify when an assistant can correct stale records.** The core asks for confirmation before correcting a discrepancy and also asks the assistant to revise entries as new evidence changes a conclusion. Allow routine corrections when the evidence establishes the current state. Ask the user when the correction depends on intended behaviour, an earlier approval, or an unresolved conflict in the evidence. Check both cases with an example where a test establishes what the software does today and an agreed requirement describes different behaviour. [Authority within the Lode](../lode-working.md#authority-within-the-lode) · [Keep the Lode current as you work](../lode-working.md#keep-the-lode-current-as-you-work)
2. **Make the agent-assisted setup usable from the README.** The README tells users to give their assistant `setup.md`, the target directory, and the desired outcome. A standalone copy of the guide leaves its relative links to the core, profiles, and license without their target files. Tell users to share the guide in its repository context, through either a checkout or the repository page. Verify that the assistant can reach the companion files from that starting point. [README setup instructions](../README.md#start-a-project) · [Setup guide](../setup.md)
3. **Verify the upstream license notice for the adapted prompt.** The core retains some wording from the Lode Coding prompt. Lode Working credits the upstream project and includes its own MIT notice. GitHub identifies Lode Coding as MIT-licensed. The upstream license text could not be retrieved during the review. Verify the exact notice, include it with the adapted material where applicable, and make the downstream copying instructions match. [Local license](../LICENSE) · [Copying instructions](../setup.md#check-the-handover) · [Upstream prompt](https://github.com/fjzeit/lode/blob/main/prompts/SystemPrompt.txt) · [Upstream repository](https://github.com/fjzeit/lode)

## Field trial

Ask a first-time user to set up a target project using the setup guide. Give an independent assistant a clean checkout of that project and ask it to resume work. Record whether it finds the handover unaided, identifies the objective and next action, and uses an earlier decision in its next step. If it misses the handover, repeat the check with the guide’s prompt that names `AGENTS.md` to see whether the problem is discovery or navigation. Record where either participant needed help. [Current handover check](../setup.md#check-the-handover)

## Ideas to test

- Use a practical test for durable memory. Would losing the information change a later decision, cause someone to repeat work, or make them ask the user again? Try that wording against routine implementation details and decisions with lasting consequences. [Current recording rule](../lode-working.md#core-principles-you-never-break) · [Earlier review](repository-review.md#findings)
- Extend the railway example by one session. Show how the assistant updates the chapter notes, timeline, and handover after it establishes which service the closure notice withdrew. Use the field trial to see whether a second example entry would help readers. [Railway history example](../profiles/research.md#writing-a-railway-history)

## Review checks

All 23 local Markdown links in the reviewed checkout resolved, and `git diff --check` passed against `origin/main`. The historical GitHub links in the earlier review could not be independently verified. The unaided field trial remains pending.
