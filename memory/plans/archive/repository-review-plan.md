# Repository review follow-up plan

8 December 2026 · **Superseded · Archived**

The proposed changes keep one shared core, optional profiles, and a project-owned `AGENTS.md` that points to the current objective and next action.

**Status on 17 December.** The [method review](../../lode-method-review-plan.md) supersedes this plan. Its [setup section](../../lode-method-review-plan.md#6-does-the-method-survive-setup) records the changes to the README, local core and licence notices. Use the [current field trial](../../lode-method-review-plan.md#field-trial) for the remaining checks.

## Proposed changes

1. **Clarify when an assistant can correct stale records.** The 8 December proposal would have allowed independent corrections when evidence establishes the current state. [Superseded on 17 December](../../lode-method-review-plan.md#3-when-can-the-assistant-correct-the-record). The agreed default is to [pause and discuss discrepancies](../../../lode-working.md#discuss-discrepancies-before-acting) so the user can reconsider the underlying decision.
2. **Make the agent-assisted setup usable from the README.** The README tells users to give their assistant `setup.md`, the target directory, and the desired outcome. A standalone copy of the guide leaves its relative links to the core, profiles, and license without their target files. Tell users to share the guide in its repository context, through either a checkout or the repository page. Verify that the assistant can reach the companion files from that starting point. [README setup instructions](../../../README.md#start-a-project) · [Setup guide](../../../setup.md)
3. **Verify the upstream license notice for the adapted prompt.** The core retains some wording from the Lode Coding prompt. Lode Working credits the upstream project and includes its own MIT notice. GitHub identifies Lode Coding as MIT-licensed. The upstream license text could not be retrieved during the review. Verify the exact notice, include it with the adapted material where applicable, and make the downstream copying instructions match. [Local license](../../../LICENSE) · [Copying instructions](../../../setup.md#what-to-copy) · [Upstream prompt](https://github.com/fjzeit/lode/blob/main/prompts/SystemPrompt.txt) · [Upstream repository](https://github.com/fjzeit/lode)

## Field trial

Ask a first-time user to set up a target project using the setup guide. Give an independent assistant a clean checkout of that project and ask it to resume work. Record whether it finds the handover unaided, identifies the objective and next action, and uses an earlier decision in its next step. If it misses the handover, repeat the check with the guide’s prompt that names `AGENTS.md` to see whether the problem is discovery or navigation. Record where either participant needed help. [Current handover check](../../../setup.md#check-the-handover)

## Ideas to test

- Use a practical test for durable memory. Would losing the information change a later decision, cause someone to repeat work, or make them ask the user again? Try that wording against routine implementation details and decisions with lasting consequences. [Current recording rule](../../../lode-working.md#decide-what-to-keep)
- Extend the railway example by one session. Show how the assistant updates the chapter notes, timeline, and handover after it establishes which service the closure notice withdrew. Use the field trial to see whether a second example entry would help readers. [Railway history example](../../../profiles/research.md#writing-a-railway-history)

## Review checks

All 23 local Markdown links in the reviewed checkout resolved, and `git diff --check` passed against `origin/main`. The unaided field trial remains pending.
