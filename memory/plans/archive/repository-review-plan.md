# Early repository and method reviews · December 2026

**Archived.** The 17 December method review superseded the 8 December proposals. The six decisions below were in place at `4a06c18` on 19 December. See the [20 December review](../review-2026-12-20.md) for subsequent changes and [field trials](../field-trials.md) for outstanding exercises.

## Proposed changes

The **8 December** review proposed letting the assistant correct stale records independently when the evidence looked conclusive. We later [rejected that approach](#3-when-can-the-assistant-correct-the-record). The review also identified two setup problems. A detached copy of the guide loses its links to the companion files, and we had yet to verify the upstream licence notice. [Both were addressed](#6-does-the-method-survive-setup).

On 8 December, all 23 local Markdown links in the reviewed checkout resolved and `git diff --check` passed against `origin/main`. That left open whether a newcomer or fresh assistant could actually find and use the material.

## What the method review found

On **17 December** we compared the [reviewed revision](https://github.com/colgreen/lode-working/tree/b763fea260de1d4dbb2452aedf7be0fdf9195774) with fjzeit’s [Lode Coding method](https://fjzeit.github.io/lode) and [original prompt](https://github.com/fjzeit/lode/blob/main/prompts/SystemPrompt.txt). Lode Working carries the assistant’s responsibility for maintaining knowledge and the user's responsibility for judgement into other domains.

A reader returning to the [summary at the time](https://github.com/colgreen/lode-working/blob/b763fea260de1d4dbb2452aedf7be0fdf9195774/memory/summary.md) could find the next trial but needed Git and the earlier review to distinguish work on the branch from published changes. The reason for keeping a single core was buried in a [retired review](https://github.com/colgreen/lode-working/blob/13a5de997e2c5d6d3b4c82160d5c28993ef42c60/memory/repository-review.md#proposed-direction). A successful handover could mask the loss of useful explanations once the focus moved on.

### 1. What is worth keeping?

We dropped the rule tying durable knowledge to implementation. A finding can matter to a reader even if nobody acts on it. The [monthly report](../../../lode-working.md#explain-the-topic) needs the reason a reopened request counts once. The sequence of spreadsheet edits adds little. Periodic reviews cover subjects left untouched during routine work.

### 2. How should the Lode shape a conversation?

Use earlier decisions to recognise when to challenge a request and when the decision itself deserves another look. Counting reopenings again would inflate new demand. If the user now wants to measure workload, reconsider the purpose of the report and record what changed.

### 3. When can the assistant correct the record?

We rejected automatic corrections because evidence of current behaviour leaves open what should happen. A £30 reprint of a £25 bill could prompt the team to recover the original invoice and offer a separate current estimate. Preserve conflicting accounts, explain the consequences and [pause work that depends on the choice](../../../lode-working.md#discuss-discrepancies-before-acting). Continue independent work. Respect delegation and the scope of any request to proceed.

### 4. Can people find knowledge after the work moves on?

The [maintainer map](../../summary.md#map) now leads to the [reason for a shared core](../../design-decisions.md#why-one-core). We simulated moving each profile’s map to `memory/map.md`. Relative links still resolved and terminology stayed in the summary. The separate question of unaided retrieval led to the [Redzen comparison](redzen-field-trial.md#fresh-session-comparison).

### 5. What survives when a plan closes?

We dropped the proposed requirement to preserve an approved plan’s initial version. Keep plans current as work evolves. Record lasting knowledge by topic while decisions are fresh. Git can recover committed drafts. Readers should be able to understand decisions without them. Retain a closed plan when its account of the whole undertaking still helps.

### 6. Does the method survive setup?

The earlier starter paraphrased the core and missed discoveries that leave the next step unchanged. The [README](../../../README.md#getting-started) supplies the guide in its repository context. Setup copies the shared instructions and licence together. We checked the [upstream notice](https://github.com/fjzeit/lode/blob/main/LICENSE) on 17 December. The [licence](../../../LICENSE) travels as `lode-working.LICENSE` alongside the instructions.

[Six setup checks](../../verification.md#setup-examples) covered the files and links. The two [Redzen setups](redzen-field-trial.md#setup-conditions) interpreted “under version control” differently, prompting the default to leave changes uncommitted for review. The [piook trial](../../verification.md#piook-setup) showed why serious risks must lead the final report. Setup ends there so users decide separately which findings to pursue.
