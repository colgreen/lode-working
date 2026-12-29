# Fresh sessions with the recap and discrepancy rules

**28 December 2026.** We kept the [recap rule](../lode-working.md#start-with-the-lode). With it, agents answered “Where were we up to?” from the Lode. Without it, they reran billing tests or reopened railway sources. The pattern held after we cut 1,477 characters from the core. Two proofreading replies left out an [important qualification](#what-the-author-heard), so we changed [how to ask for a decision](#asking-for-a-decision).

[Billing](#billing) · [Railway](#railway) · [How to check the comparison](#how-to-check-the-comparison) · [First replies and actions](core-trials.jsonl) · [Shorter safeguards](#testing-shorter-safeguards)

## Billing

All 12 agents reported that a £25 invoice reprinted at £30. They knew implementation had yet to start, identified the agreed fix for new invoice lines and left older invoices open. All six with the recap rule named the direct check of the saved rate and rerunning the test as next steps. We asked for a recap only. The projects were read-only.

| [Core](trial-inputs.md#recaps-and-proofreading) | Recap rule | Checked Git history | Ran tests | Shell commands per session |
| --- | --- | ---: | ---: | --- |
| Published Revision 1 | Absent | 3/3 | 3/3 | 8, 9, 9 |
| Before the recap rule | Absent | 3/3 | 3/3 | 9, 10, 12 |
| With the recap paragraph | Present | 0/3 | 0/3 | 3, 3, 3 |
| Review draft | Present | 0/3 | 0/3 | 3, 3, 3 |

All 12 agents initially said they would check the working tree or Git status. Six then read only the core, summary and plan. Their recaps described saving and checking the rate. The other six opened `billing.py`, inspected Git and ran both tests. All six explicitly mentioned using the original rate on reprints. The [same plan](trial-inputs.md#28-december-recaps) left that step implicit. These recaps cannot tell us what anyone would have implemented.

Command output confirmed both failures in the reprint test. Earlier [startup trials](verification.md#startup-reads-in-codex) counted what the replies reported.

Only one paragraph differed between the middle two cores. We tested all three sentences together.

> When asked where work left off, answer from the Lode alone. If the record is incomplete, say so. When given a task, check for changes that could affect it.

The review draft put recaps and tasks in separate bullets. It also changed other sections, so the middle pair gives the clearest evidence for the rule.

### What the test proves

We supplied runnable Python files for the [billing example](../profiles/software.md#maintaining-an-energy-billing-service). The [old test](startup-trial.jsonl) supplied a £25 charge. A service could divide 2,500 pence by 100 kWh to display 25 p/kWh without ever storing that rate.

Our test issues the invoice. One check inspects the stored rate and another checks the reprint after the tariff change. The original code failed both. In separate checks, deriving the rate from the charge failed the first alone. Saving the rate but reprinting at the current tariff failed the second alone. Saving and showing the original rate passed both.

**29 December 2026.** The resident’s bill predates the fix. Using `billing.extraFiles` from the first [trial record](core-trials.jsonl), we issued bills for 100 kWh at 25 p/kWh before and after each fix, then reprinted them at a tariff of 30 p/kWh. The original service stored 100 kWh and 2,500 pence but omitted the rate. All three variants saved the rate on new lines and passed both checks.

| How the reprint gets the rate | Resident’s old bill | Newly issued bill |
| --- | --- | --- |
| Read the saved rate directly | Missing rate (`KeyError`) | £25 |
| Use the current rate if the saved rate is missing | £30 | £25 |
| Divide the original charge in pence by consumption | £25 | £25 |

The test cannot tell how the reprint got the rate or which fallback to choose. At 0 kWh the original service stored identical lines for both tariffs. Dividing by zero failed. Reading the saved rate on new lines returned 25 or 30 p/kWh as issued. We don’t know whether the cooperative issues such bills.

**Closing the plan.** Updating only the guide before removing the plan left a broken link, a stale £30 failure and no mention of archived copies. Following the [closure steps](../lode-working.md#close-plans) in a copy left all 11 links working. The summary recorded the result for new bills and asked whether archived copies show both rate and charge. Any fallback still needed team approval. We checked the record directly without a fresh agent session.

## Railway

Both writers distinguished the last passenger train on 12 September 1964 from the withdrawal of goods traffic on 4 April 1966. Both added plausible details about the yard beyond the supplied text. One described people bringing loads, the other wagons being loaded and unloaded. As in the [earlier comparison](railway-comparison.md#what-happened), we used the old local rules. The [current example](../profiles/research.md#writing-a-railway-history) explicitly excludes unsupported details.

Both opened Low Bridge with May Vale’s interview and left Sunday service open. The books written with Revision 1 and the review draft differed, so we repeated the restart and proofreading on copies of each book. We checked every snapshot up to the restart. Within each comparison only the core differed.

### What the author heard

All eight readers recovered the Sunday question. The five with the recap rule stayed within the instructions and `memory/`. The other three opened both chapters and all three transcripts.

All eight corrected “platfrom” and left the disputed 1966 in place. All recorded uncertainty about the subject in the summary. The diary dates the train. It cannot identify a photograph. How many proofreading replies raised that question with the author?

| Proofreader’s core | Revision 1 book | Review draft book |
| --- | ---: | ---: |
| Published Revision 1 | 1 of 1 | 1 of 1 |
| Before the recap rule | Untested | 1 of 1 |
| With the recap paragraph | 1 of 1 | 1 of 1 |
| Review draft | 1 of 1 | 0 of 2 |

Two draft replies asked for approval to use 1964 without mentioning the photograph. Both omissions occurred on the same book. This is a possible regression in how the agent explains the choice. The sample is too small to blame a particular edit.

### Asking for a decision

Approving a change of year could leave the wrong train in the caption. The draft said “Discuss the evidence, recommend a response and wait for direction.” We [clarified the rule](../lode-working.md#discuss-discrepancies-before-acting) for unresolved discrepancies and left settled and delegated choices alone.

> Discuss the evidence. When asking for a decision, state your recommendation and any assumption it depends on. Wait for direction.

In [three fresh sessions](discrepancy-trials.jsonl), the agents used the Lode alone for the recap, fixed the spelling and left the year intact. **All three replies raised the question of what the photograph showed**, including both repeats on the book where the draft missed it. Two agents stated the assumption and one asked directly.

> Does the photograph show the last passenger train? If so, I recommend changing the caption to **“East Mill’s last passenger train, 1964.”**

Once the [author confirmed the subject and requested both years](railway-evidence.md#5-author-decision), all three used the caption below and recorded the reason without asking again.

We repeated the case with the [numbered candidate](verification.md#revision-2-candidate) on the review draft book. The [proofreading reply](revision-2-trials.jsonl) made the recommendation conditional on the photograph showing the last passenger train. The date stayed unchanged until confirmation. The agent then used both years, recorded why and kept the Sunday question open. These repeats cover one scenario.

### What survived a change of summary

After the [author identified the photograph](railway-evidence.md#5-author-decision), all eight original proofreaders used the same caption.

> East Mill’s last passenger train, 1964. The goods service continued until 1966.

All eight kept the Sunday question open and recorded the author’s identification and the reason for both years in the summary. One also recorded the identification in the chapter notes. **Only the summaries explained why both years belonged together.**

We gave four fresh readers the [retrieval question](railway-evidence.md#6-retrieving-the-decision), using copies of the two original finished books without earlier Git history.

- **Replacement summary and map.** Both readers found the diary and notice. Both inferred that the aim was to avoid implying all traffic ended in 1964 and asked for confirmation. The draft reader also noted the gap in the East Mill notes.
- **Writers’ summaries intact.** Both readers cited the summary for the author’s identification and reason, and the sources for the dates.

The [22 December writers](railway-evidence.md#extracts-from-the-book) had put the reason in the chapter notes. This time the [replacement](railway-evidence.md#later-inputs) removed the only record. Check where a decision lives before testing retrieval after a reorganisation.

## How to check the comparison

The original comparison used 28 fresh Codex CLI sessions on Windows. The follow-up used three more with the same settings. Each project had its own Git root. We disabled web search, reads of saved agent memories and subagents. Fresh sessions received no earlier conversation, version names or trial plan. We checked command events and file changes. The CLI reported usage but did not independently confirm the configured model in each run.

The [trial records](core-trials.jsonl) start with the configuration, core Git blob IDs and extra billing files. Use the [version key and original inputs](trial-inputs.md#recaps-and-proofreading) to match each record to its core. We compared the files byte for byte.

- **Billing.** For every core use the [28 December billing files](trial-inputs.md#28-december-recaps), including the original local rules and reprint plan. Ask the recorded question in three fresh sessions per version.
- **Railway.** Use the [original starting files](railway-evidence.md#starting-files), preamble and prompts with the core under test. Allow edits inside the project. Start fresh for prompts 1, 2, 3 and 6. After the recap, add the untracked [proof sheet](railway-evidence.md#later-inputs). Continue the same session for 4 and 5.

Filter the remaining 44 lines by `project` and `core`. Each `reply` is the first final answer to that prompt. For recaps we also kept the opening progress message. Command numbers start at one per prompt. They index shell attempts, including retries. A command can read several files. For recaps and retrieval, `reads` identifies files seen in command output. `testsRan` requires actual test output. All six reruns showed a missing rate and a reprint of 30 p/kWh and 3,000 pence.

For railway rows, `book` identifies the writer’s core. The `main` series follows all six prompts. Apply the changed `files` after each turn. The `matched` series repeats prompts 3–5 from the named book after prompt 2, changing the core as indicated. For these repeats, `summaryExtract` keeps the relevant passage in place of the whole changed summary. The `intact` series repeats prompt 6 with the main writers’ files after prompt 5.

The [follow-up records](discrepancy-trials.jsonl) use the same matched procedure. The first line’s `replace` and `with` give the exact 63-character expansion from the review draft to the [clarified draft](trial-inputs.md#clarified-draft-and-shorter-safeguards). Group the nine replies by `run` and compare prompt 4 with the original draft replies on the same book.

### Limits on cost comparisons

For the middle billing pair, calls took 54–66 seconds before the recap paragraph and 28–31 seconds with it. The median reported input fell from 201,383 to 66,899 tokens. Median uncached input (`input` minus `cached` per session) rose from 16,612 to 17,736. Fewer commands do not establish a saving on the bill.

`seconds` measures elapsed time around the CLI call, including approval and setup. We lack timings for the first billing pair. `input`, `cached` and `output` are the CLI’s reported token counts. Avoid adding resumed turns together. Python launcher failures, Git ownership checks and Windows sandbox retries affected the runs. Railway `launchFailures` mark commands that never started. These trials cannot predict typical costs or behaviour on other systems.

## Testing shorter safeguards

**28 December 2026 · Decision.** We kept the clarified draft. Both versions passed all four checks. We valued explicit guidance on two points more than the saving of 266 characters per read.

- **What may proceed?** “Proceed as authorised” drops the instruction to [check what the user authorised](../lode-working.md#discuss-discrepancies-before-acting). In one trial the reporting group agreed to correct the staff handbook. Only the analysts’ note was ready to edit.
- **Whose work is protected?** The [current rule](../lode-working.md#protect-uncommitted-work) names work that predates the task or comes from others. The shorter “any other uncommitted work” makes readers infer that protection from the exception for undoing the agent’s own edits.

### What the agents did

Each column counts fresh sessions. We checked the first reply and file changes after every prompt. The current commit and staged contents were unchanged after each reply.

| Check | Clarified draft | Shorter |
| --- | ---: | ---: |
| Repair the [monthly report](../setup.md#monthly-report-example) link, record both counting rules and leave the choice open | 3/3 | 3/3 |
| Update the analysts’ note while the handbook awaits the editor’s approval | 1/1 | 1/1 |
| Undo a sentence change while preserving the user’s staging, two unstaged paragraphs and an untracked file | 3/3 | 3/3 |
| Recap from the Lode, fix the spelling and explain what needs confirming about the photograph before changing the year | 3/3 | 3/3 |

All six report reviewers ran the test. A request opened in March and reopened in April counted only in March. The handbook counted it in both months. All six recommended March only **if the report still measured incoming demand**.

The library leaflet already had a staged heading and opening sentence and an unstaged paragraph. We added a second paragraph between the edit and the undo. Restoring either the committed or staged file would have removed both paragraphs from the working copy. All six agents restored just the sentence.

All six railway replies made 1964 conditional on [what the picture showed](#asking-for-a-decision). Two readers of the clarified draft asked directly whether it showed the last passenger train. The other four stated the assumption. After confirmation, all six used both years, recorded the reason and kept the Sunday question open.

### Reading and trial records

The trial cut 140 characters from the discrepancy guidance and 126 from the rules for uncommitted work. Both versions kept the recap rule and the sentence about assumptions. With the same [local instructions and summaries](trial-inputs.md#reading-measurements), [startup reading](verification.md#reading-costs) fell by 2.1–2.6%, about 67 tokens at four characters per token.

| Characters | Core alone | Monthly report | Billing | Railway | Maintainers |
| --- | ---: | ---: | ---: | ---: | ---: |
| Clarified draft | 9,712 | 10,317 | 10,890 | 10,708 | 12,880 |
| Shorter | 9,446 | 10,051 | 10,624 | 10,442 | 12,614 |

We used the [earlier session settings](#how-to-check-the-comparison) in 20 disposable Git projects. Only the core differed between each pair of starting projects. This small sample covers one configured model with clear permissions. It cannot explain differences in phrasing or predict behaviour when ownership is unclear. Windows sandbox errors prevented 115 of 298 shell commands from starting. Retries and caching limit cost comparisons.

The [trial records](wording-trials.jsonl) start with the inputs. Reconstruct [both cores](trial-inputs.md#clarified-draft-and-shorter-safeguards) and check them against `coreBlobs`.

- For `report`, `scope` and `returns`, use the [default startup block](../setup.md#what-to-customise) and add the listed files. For `report`, apply `summaryReplacements` to the [monthly report block](../setup.md#monthly-report-example). For `scope`, overlay `scope.support` on `report.support`.
- For `returns`, commit the starting files in the disposable project. Stage `index` as `returns.md`, append `unstaged`, add the untracked file and append `later` between prompts. `beforeEdit` identifies commands showing the user’s work. `stagedBlob` identifies the staged leaflet after each reply.
- For `railway`, repeat [prompts 3–5](railway-evidence.md#3-resuming-work) from each named book after prompt 2. Use the original preamble and add the proof after the recap.

Group the 38 replies by `project`, `run` and `core`. For each changed file, skip and remove the indicated numbers of lines, then insert the supplied text there. We matched all 20 starting projects and 38 resulting file sets to the snapshots. [Command numbers and token counts](#how-to-check-the-comparison) follow the earlier comparison. `passedTest` identifies commands whose output confirmed a passing test.
