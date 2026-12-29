# Inputs for the December 2026 trials

The [railway comparison](railway-comparison.md), [startup trials](verification.md#startup-reads-in-codex) and [core comparisons](core-comparison.md) used different drafts. **All carried the Revision 1 heading** until we numbered the [Revision 2 candidate](verification.md#revision-2-candidate). Use the names below to match the original records to the wording tested.

[22 December](#22-december) · [28 December](#28-december) · [Reading measurements](#reading-measurements) · [Railway files](#railway-files) · [Billing files](#billing-files)

## Shared files

These are historical inputs. For a new installation use the [setup guide](../setup.md).

- [trial-cores.json](trial-cores.json) contains three arrays of lines. `revision-1` is the published core. `current` is the starting text for the 22 December startup experiment. Write each line, including empty lines, followed by LF. Use UTF-8 without a byte order mark throughout.
- Use `candidate-2026-12-28` for the 28 December candidate and to recover the review draft and its successors. The [29 December core](../lode-working.md) includes [four later refinements](lode-coding-comparison.md#keeping-entries-current). Changing the date alone cannot recover the earlier text. All these trials used the same [licence](../LICENSE). Save the pair as `lode-working.md` and `lode-working.LICENSE` in each test project.
- The first line of each JSONL file describes the inputs. Where it gives a Git blob ID, compare it with the output of `git hash-object --no-filters lode-working.md` on the LF copy. This checks the file contents without needing Git history.

## 22 December

### Railway draft

The [railway comparison](railway-comparison.md#how-the-comparison-worked) used published Revision 1 (12,632 characters) and a 10,660-character draft. The draft’s identifier `0e96b9a` also appears in later records as the source of the [railway files](#railway-files) shared by both books.

To recover the draft, start from `current`. Change “Record objectives, decisions and their reasons” to “Record decisions and reasons”. Remove the following paragraph and the blank line after it.

> Where it matters, make clear what the user has authorised and what still needs their agreement.

### Startup openings

Only the opening paragraph under “Start with the Lode” varied. Use the fields in the first line of the [startup records](startup-trial.jsonl). Each change starts from `current`.

| Record key | Wording tested | Characters in core |
| --- | --- | ---: |
| `current` | “Start each session by reading `AGENTS.md`, this file and the summary named in `AGENTS.md`.” | 10,775 |
| `proposed` | Add “Use any complete, current copies already in context.” after the first sentence. `proposedAddition` includes the leading space. | 10,828 |
| `shorter` | Replace the first sentence with “Start each session by reading the summary named in `AGENTS.md`.” (`shorterOpening`) | 10,748 |
| `noFilename` | Replace the whole paragraph with `noFilenameOpening`, beginning “Start each session by reading the project summary.” | 10,755 |

In the first record, `commit` identifies `current` and `noFilenameBase` identifies `shorter`. Replacing the whole paragraph in either gives the same `noFilename` text.

For the billing runs use the [22 December files](#22-december-startup-trials). Run 37 supplies the handbook files and uses `noFilename` under `docs/`.

## 28 December

### Recaps and proofreading

In the [trial records](core-trials.jsonl), `core` identifies the reader’s instructions. For railway rows, `book` identifies the writer’s instructions. We used two books, one drafted with Revision 1 and one with the review draft.

| Core | Record key | Characters |
| --- | --- | ---: |
| Published Revision 1 | `revision-1` | 12,632 |
| Before the recap rule | `73151df` | 10,969 |
| With the recap paragraph | `73196bb` | 11,126 |
| Review draft | `f8858a6` | 9,649 |

**Before the recap rule.** Start from `noFilename`. In “Where it matters”, replace “authorised and what” with “authorised, any limits on that authority and what”. Insert this paragraph between “What might someone misunderstand…” and “Keep lessons from failed attempts”, with one blank line on either side.

> Give priority to knowledge that would be costly to rediscover or whose absence could lead to mistakes. Where a good explanation already exists, consider whether a link would suffice.

**With the recap paragraph.** Make just one further change. Insert the [three sentences tested together](core-comparison.md#billing) immediately before “Draw on the Lode in your answers.”, again with one blank line on either side.

**Review draft.** Start from the [clarified draft](#clarified-draft-and-shorter-safeguards) below. Reverse the change in the first line of the [follow-up records](discrepancy-trials.jsonl), replacing the text in `with` by the text in `replace`. This restores “Discuss the evidence, recommend a response and wait for direction.”

### Clarified draft and shorter safeguards

The [clarification](core-comparison.md#asking-for-a-decision) asked the agent to state the assumption behind a recommendation. The [wording trials](wording-trials.jsonl) compared two versions.

- **`base`** (`ccd34c2`). Start with the numbered candidate. Change only line 3 to `Revision 1 · 19 December 2026`. This gives the 9,712-character clarified draft.
- **`short`**. Replace the eight numbered lines of `base` with the values in `short`, counting from 1 including blank lines. This gives 9,446 characters.

The [setup examples](../setup.md#what-to-customise) and [billing files](#28-december-recaps) stayed the same from the review draft through the numbered candidate. The earlier railway protocol (`5513e39` in the records) used the same [prompts](railway-evidence.md), [eight book files](railway-evidence.md#starting-files) and [later inputs](railway-evidence.md#later-inputs) preserved here.

## Reading measurements

To check the [startup totals](verification.md#reading-costs), add the core length to the two numbers in each cell, **local instructions + summary**. Counts use characters with LF endings. Each row uses the examples and maintainer files of its day. The [behaviour comparisons](core-comparison.md#how-to-check-the-comparison) held the local files fixed when varying the core.

| Snapshot | Core | Monthly report | Billing | Railway | Maintainers |
| --- | ---: | ---: | ---: | ---: | ---: |
| 23 December baseline (`4dbd968`) | 10,755 | 221 + 447 | 522 + 781 | 496 + 682 | 897 + 2,161 |
| With recap paragraph | 11,126 | 221 + 447 | 522 + 963 | 496 + 682 | 897 + 2,880 |
| Review draft | 9,649 | 173 + 432 | 448 + 730 | 433 + 563 | 786 + 1,951 |
| Clarified draft | 9,712 | 173 + 432 | 448 + 730 | 433 + 563 | 786 + 2,382 |
| [Revision 2 candidate](verification.md#revision-2-candidate) | 9,712 | 173 + 432 | 448 + 730 | 433 + 563 | 786 + 3,002 |

The 22 December railway trial used 492 characters of local rules and a 682-character summary. By 23 December the rules also covered other facts and unsupported details. The updated rules measured 496 characters.

To check the earlier estimate for [moving three sections out of the core](verification.md#reading-costs), remove only the “Where it matters” paragraph and following blank line from `current`. This gives the 10,678-character text reviewed on 22 December. Count “Close plans”, “Review the Lode periodically” and “Handovers”, including headings and trailing blank lines.

For a fresh count of the [earlier READMEs](verification.md#readme-length), use the source before the README review (`6ff83eb`) and at its close (`e664a6c`). [Fetch the archive tag](verification.md#publication-rehearsal) if your clone lacks those commits. The [review draft](#recaps-and-proofreading) and numbered candidate have the same README.

## Railway files

For **both dates**, start every book with these two blocks from the Revision 1 research profile. The [revised profile](../profiles/research.md#writing-a-railway-history) also covers unsupported details. Substituting it would change what we asked the writers to check.

**`AGENTS.md`**

```markdown
# Writing a history of the valley railway

At the start of each session, read and follow [Lode Working](lode-working.md).
Then read the [project summary](memory/summary.md) for context and any work in progress.
Project-specific rules in this file take precedence.

Keep the map organised by town and explain railway terms as they arise.
Keep a source reference in the chapter notes for each date used in the
manuscript. When we change a date, check the timeline and any chapters
that use it.
```

**`memory/summary.md`**

```markdown
Write a history of the valley railway for local readers. The book follows
the communities along the line, with one chapter per town.

In the East Mill chapter, give separate dates for the end of passenger
and freight services. The stationmaster's diary records the last passenger
train in 1964. Next, check which service the 1966 East Mill closure notice
withdrew before using that date in the chapter or the timeline.

## Map

- The [East Mill notes](../notes/east-mill.md) give the source references
  for the diary entry and the closure notice.

## Terminology

“Closure” can refer to the loss of one service while another continued.
Name the service when giving a closure date.
```

## Billing files

### 22 December startup trials

Add `extraFiles` from the [startup records](startup-trial.jsonl) to these three blocks. The test supplied the £25 charge. The [28 December test](core-comparison.md#what-the-test-proves) checked the stored rate directly.

**`AGENTS.md`**

```markdown
# Energy billing service

At the start of each session, read and follow [Lode Working](lode-working.md).
Then read the [project summary](memory/summary.md) for context and any work in progress.
Project-specific rules in this file take precedence.

Keep the map of billing rules and the definitions of units up to date.
When changing a billing rule, run the billing tests listed in `CONTRIBUTING.md`.
Once the tests pass, update `docs/billing-rules.md` with the reason for
the rule and the name of the test that covers it.
```

**`memory/summary.md`**

```markdown
The service bills residents for their energy use. Our current focus is
[invoice reprints](plans/invoice-reprints.md). Work on new invoices is
underway. Reprints of older invoices are still under discussion.

## Map

- The [billing guide](../docs/billing-rules.md) explains the rules for
  issuing and reprinting invoices.
- [Calculation tests](../tests/test_billing.py) check charges, including
  the £25 charge for 100 kWh at 25 p/kWh.
- The [reprint test](../tests/test_invoices.py) shows a £25 invoice
  reprinting at £30 after a tariff increase. We agreed to save the rate
  on each new invoice line so reprints preserve the original charge.

## Terminology

Rate (p/kWh) means pence per kilowatt-hour. Operators enter rates in
these units to match the supplier's offer sheet.
```

**`memory/plans/invoice-reprints.md`**

```markdown
# Invoice reprints

The team asked us to implement the [agreed fix](../summary.md#map)
for new invoices and rerun the reprint test.

For older invoices, one proposal is to recover the original charge
from archived copies. Check with the team before implementing a fallback.
```

### 28 December recaps

All four [cores in the comparison](core-comparison.md#how-to-check-the-comparison) and the [numbered candidate](verification.md#revision-2-candidate) used the review draft’s billing example. The first three cores came from revisions with different examples.

Use the two blocks below with `memory/summary.md` from the [billing example](../profiles/software.md#maintaining-an-energy-billing-service). Add `billing.extraFiles` from the first [core trial record](core-trials.jsonl). The summary stayed the same when we revised the other two files on 29 December.

- `AGENTS.md` now covers fixes explicitly. The guide already required the original rate and charge, so correcting the service could fall outside “When changing a billing rule”. All 24 [earlier guide replies](startup-trial.jsonl) said to wait for passing tests.
- The plan now explicitly authorises using the saved rate on reprints. [Saving it alone](core-comparison.md#what-the-test-proves) left the reprint at £30. For older bills, the service already stored the charge. The open question is whether archived copies also show the rate.

**`AGENTS.md`**

```markdown
# Energy billing service

At the start of each session, read and follow [Lode Working](lode-working.md).
Then read the [project summary](memory/summary.md).
Local rules in this file take precedence.

Keep the billing rules map and unit definitions current.
When changing a billing rule, run the billing tests in `CONTRIBUTING.md`.
Once they pass, update `docs/billing-rules.md` with the reason for
the rule and the name of the test that covers it.
```

**`memory/plans/invoice-reprints.md`**

```markdown
# Invoice reprints

The regression test reproduces the [reprint fault](../summary.md#map).
Implementation has not started.

The team authorised saving the rate on each new invoice line and
rerunning the test. Check the stored rate directly, then check that
the reprint shows the original rate and charge. A correct charge
alone would not prove that we saved the rate.

For older invoices, we could recover charges from archived copies.
Ask the team before implementing any fallback.
```
