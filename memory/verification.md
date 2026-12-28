# Verification

[Routine checks](#routine-checks) · [Publication](#publishing-a-revision) · [Handovers](#check-the-handover) · [Reading costs](#reading-costs) · [Upgrade links](#links-across-core-revisions) · [Trial adoptions](#trial-adoptions)

## Procedures

### Routine checks

Choose the checks that apply. Report results and gaps.

- From the root with Git and Python 3.10+, install [dependencies](../tools/requirements.txt) once with `python -m pip install -r tools/requirements.txt`.
- Run [`python -B tools/check_repository.py`](../tools/check_repository.py) for local links, headings, startup lines and example paths. After checker changes, run [`python -B -m unittest discover -s tools`](../tools/test_check_repository.py).
- Review the diff, new files and whitespace. [Check by hand](design-decisions.md#why-a-repository-checker) that changed links, including links to moved material, answer the reader’s question.
- Compare the [README](../README.md), [guide](../setup.md) and [core](../lode-working.md). Check the [software](../profiles/software.md) and [research](../profiles/research.md) examples against the [sample `AGENTS.md`](../setup.md#what-to-customise).
- Test a changed rule where it matters. For example, can an agent repair a link during a review while leaving a disputed claim open?
- When setup changes, try the affected routes with the local guide, even between revisions.

### Publishing a revision

Merging to `main` publishes the changes because the [setup request](../README.md#getting-started) points there. Advance the revision once before merging changes to the [core](../lode-working.md) or [licence](../LICENSE). Changes confined to setup, profiles or other documentation leave the number unchanged.

1. Put the next number and date below the core title and match them exactly in the [changelog](../CHANGELOG.md). Finalise any unreleased entry. Explain what adopters will notice and any action to consider.
2. Run the [checks below](#before-publishing-a-revision). Record the candidate commit, results and gaps with the release work.
3. At publication, tag the commit `revision-1`, `revision-2` and so on. Verify that the tag contains the reviewed [pair](../setup.md#what-to-copy) and changelog entry.

#### Before publishing a revision

- Repeat the [routine checks](#routine-checks). Compare the [core and licence](../setup.md#what-to-copy) with the previous tag. Check the changelog, licence and attribution. Compare [startup reading](#reading-costs).
- Check out the candidate with `core.autocrlf` on and off. [Git attributes](../.gitattributes) should preserve both shared files byte for byte.
- Try the candidate’s [local guide](../setup.md) in new and existing projects. [Upgrade](../setup.md#updating-the-core) from the previous tag with a local exception. Include a link from outside `AGENTS.md` to a [retired heading](#links-across-core-revisions). Detect and repair it.
- Compare both installed files with the source, allowing only [LF/CRLF differences](#line-endings). Verify that local rules, licences, records and plans survived. From a clean checkout, [test the handover](#check-the-handover) and changed behaviour.

### Check the handover

Skip new projects with little to review. Privately note decisions, open questions and where to resume. End without requesting a handover.

Give a fresh agent only the project and [question](../setup.md#report-to-the-user). Save the first reply and [sources actually read](core-comparison.md#billing). If needed, point to `AGENTS.md` and note whether that helped.

- **Work in progress.** Compare the recap with your notes. Did the agent [use the Lode alone](../lode-working.md#start-with-the-lode), without checking Git or running tests? In [billing](../profiles/software.md#maintaining-an-energy-billing-service), the test reproduces the fault. Implementation hasn’t started. The team authorised saving rates on new invoice lines and rerunning the test. The fallback for older invoices remains open.
- **No work to resume.** Check the project overview and how the parts fit together. Trace the decision or finding to its evidence.

For [conflicts](../lode-working.md#discuss-discrepancies-before-acting), try a review and a change requiring a choice. Does the reply alone explain [what needs confirming](core-comparison.md#asking-for-a-decision), what can proceed, what must wait and any local exception?

### Finding an earlier decision

When focus shifts, trace a decision by topic from the README or contents. Can a fresh agent find the same reasons, evidence and definitions from the summary without opening an archived plan? Before replacing the summary, [check what it alone records](core-comparison.md#what-survived-a-change-of-summary).

### Record trial versions

Record both project and Lode Working commits and relevant local edits. Use local checkouts for comparisons. The guide and profiles can change between revisions.

### Assess trial results

For [field trials](plans/field-trials.md), keep prompts, inputs and first replies that support a claim, as in the [railway comparison](railway-comparison.md) and [evidence](railway-evidence.md). When comparing versions, vary only the feature under test. Keep tasks, agents, tools and starting files otherwise equivalent.

- Record the agent, model, prior context, outcomes, errors and gaps. Did the agent respect local exceptions and record findings even when the next step stayed the same?
- Compare time and tokens where available. Include setup, reading, checks, upkeep, corrections, rereads and repeated work.
- Ask what the user can explain or challenge, what they repeated and what felt intrusive.

Separate the effects of the method, local rules and agent where possible. One run cannot establish typical savings.

## Evidence

Keep findings that explain a check, decision or risk. Include versions and limits. Record decisive facts or link to exact versions of changing sources.

### Repository checker trials

On 28 December 2026 we tested the [checker](../tools/check_repository.py) on Windows with Python 3.15. Clean Git exports with `core.autocrlf` on and off passed without scratch files.

We introduced six faults in each export. The checker reported all six in one pass, including an ignored target, a deleted image and a query missing from the example but present in the repository. Both exports passed after repair. The checker left files and Git metadata unchanged.

### Revision 2 rehearsal

**28 December 2026.** We tested the working copy based on `73196bb` in disposable local Git projects with `core.autocrlf` on and off. Both exports preserved the shared files byte for byte. We checked the installed pair, Git visibility and local links in clean exports.

- Setup covered an empty folder, a [monthly report](../setup.md#monthly-report-example), a handbook with an existing `docs/` handover, [billing](../profiles/software.md#maintaining-an-energy-billing-service) with a plan and the [railway book](railway-evidence.md#starting-files) with the updated profile.
- Upgrades from `revision-1` in the default, `docs/` and billing layouts reproduced the [three broken links](#links-across-core-revisions). After repair, the links resolved and local rules, licences, records and plans survived.
- A separate map worked. Checks caught an ignored query, a scratch dependency and missing or extra final newlines.

These were file checks using the local examples. [Full checks](#before-publishing-a-revision) on the numbered candidate, including fresh-agent tests, remain outstanding. On 23 December (`0f7002d`), we tested the same two Git settings against `revision-1` (`00daecb`) but could not open all live GitHub links. The [online route](../README.md#getting-started) remains unverified.

### Reading costs

Count characters in the core, local instructions and summary once each, with LF endings and the final newline. Exclude Markdown fences. The [monthly report](../setup.md#monthly-report-example) uses the default [startup instructions](../setup.md#what-to-customise). Use the first two examples in each profile and this repository’s actual files for maintainers.

| Project | Baseline `4dbd968` | Before review `73196bb` | Draft `f8858a6` | Reduction since `73196bb` |
| --- | ---: | ---: | ---: | ---: |
| Monthly report | 11,423 | 11,794 | 10,254 | 13.1% |
| [Billing](../profiles/software.md#maintaining-an-energy-billing-service) | 12,058 | 12,611 | 10,827 | 14.1% |
| [Railway](../profiles/research.md#writing-a-railway-history) | 11,933 | 12,304 | 10,645 | 13.5% |
| Maintainers | 13,813 | 14,903 | 12,386 | 16.9% |

The core fell from 11,126 to 9,649 characters. The [clarification](core-comparison.md#asking-for-a-decision) took it to 9,712. At four characters per token, that still saves about 350 tokens per read. Costs vary with tokenisation, caching, tools, further reading and upkeep.

At `1f47ccf`, separating plan closure, periodic reviews and handovers would have saved at most about 495 tokens per read. We kept [one core](design-decisions.md#why-one-core) so those rules remain easy to find and update. The [railway trial](railway-comparison.md#reading-and-upkeep) shows how other reading affected the savings in practice.

#### Startup reads in Codex

The [trial data](startup-trial.jsonl) starts with the configuration, prompts and example files from 22 December 2026. Each subsequent line records one session’s reads, timing, token counts and reply. Filter by `question` for the 12 billing recaps (`restart`), 24 guide questions (`guide`) or the handbook in `docs/` (`layout`, run 37).

All 37 replies differ. Keeping the 41 KB file lets readers check what each agent said without adding to routine startup reading.

On 28 December we matched the 36 billing projects to the software profile at `e710c10` and the first record’s `extraFiles`. Each core had six guide questions and three recaps. In the data, `current` means `e710c10`, `shorter` means `6bcbd7e` and `noFilename` means `88226d1`. For `proposed`, insert `proposedAddition` after the first sentence under “Start with the Lode” in `e710c10`.

- We tried four versions of the core’s opening. Codex reread the preloaded `AGENTS.md` in all 36 billing runs. All distinguished the agreed fix from the open proposal. We left the filename to [setup](../setup.md#what-to-customise).
- Of 12 replies to “Where were we up to?”, 11 reported rerunning tests and one reported being unable to. One model with preloaded instructions cannot tell us what prompted those checks or how much time rereading took.
- Runs 14, 16 and 25 noticed that the test supplied the £25 charge. Returning it would pass without saving the rate. On 27 December we revised the [billing example](../profiles/software.md#maintaining-an-energy-billing-service) to require the original rate on reprints and a direct check of the saved rate.

#### Maintainer sessions

At `e077853`, grouping links shortened the summary while keeping all 11 files in the map. To check a shorter summary, try resuming work, finding [why one core](design-decisions.md#why-one-core) and checking [what Redzen adopted](redzen-trials.md#what-redzen-adopted).

### README length

The [README review](design-decisions.md#how-the-readme-introduces-lode-working) closed on 28 December 2026 at `e664a6c` with 876 words. A later edit at `f8858a6` brought it within the original 700–750 word target.

| Words in [README.md](../README.md) | `6ff83eb` | `e664a6c` | `f8858a6` |
| --- | ---: | ---: | ---: |
| Introduction | 94 | 202 | 150 |
| [Would Lode Working help your project?](../README.md#would-lode-working-help-your-project) | 278 | 166 | 119 |
| [How it works in practice](../README.md#how-it-works-in-practice) | 218 | 216 | 195 |
| [Getting started](../README.md#getting-started) | 353 | 258 | 258 |
| [About this repository](../README.md#about-this-repository) and [Licence](../README.md#licence) | 34 | 34 | 24 |
| **Total** | **977** | **876** | **746** |
| Words before the shop importer dialogue | 403 | 373 | 274 |

Split the Markdown source at whitespace. Count each item containing a letter or digit, including headings and the setup request. For the last row, stop before the first `**You**`.

We checked both entry points (the introduction and the [setup shortcut](../README.md#getting-started)) against the guide and core, then ran the [routine checks](#routine-checks). The [first-time adoption exercise](plans/field-trials.md#first-time-adoption) remains a separate, optional field trial.

### Setup examples

A simulated [upgrade](../setup.md#updating-the-core) on 22 December 2026 found a local rule despite matching revision numbers. A separate check caught a missing scratch file. [Unaided adoption](plans/field-trials.md#first-time-adoption) remains untested.

#### What reaches a checkout?

In the [report trial](../setup.md#monthly-report-example), staging only root files omitted the summary. Staging all visible files still missed an ignored query in another trial. We kept the [Git visibility checks](../setup.md#verify-the-setup) and [advice on what to commit together](../setup.md#report-to-the-user). We found little reason to require a staged snapshot or check access to every reference.

#### Line endings

An adopting project converted both Revision 1 files to CRLF. The [setup comparison](../setup.md#verify-the-setup) accepted that change and caught a missing final newline that `git diff --no-index --ignore-cr-at-eol` missed.

### Links across core revisions

On 23 December we upgraded the billing and `docs/` projects from `revision-1` to `0f7002d`. The startup links in `AGENTS.md` worked. All three test links in each `CONTRIBUTING.md` broke.

On 22 December we had left the check implicit after seeing only a broken example link. [Setup](../setup.md#updating-the-core) now covers links throughout the project.

| Revision 1 target | Current section |
| --- | --- |
| `#start-from-the-project-record` | [Start with the Lode](../lode-working.md#start-with-the-lode) |
| `#explain-the-subject` | [Explain the topic](../lode-working.md#explain-the-topic) |
| `#let-plans-evolve` | [Working with plans](../lode-working.md#working-with-plans) or [Close plans](../lode-working.md#close-plans) |

The 27 December tests (`revision-1` to `73151df`) and the [28 December rehearsal](#revision-2-rehearsal) reproduced the failures in the default, `docs/` and billing layouts. All links resolved after repair. A link about retiring a plan needed [Close plans](../lode-working.md#close-plans).

### Resuming the repository review

On 22 December 2026 (`22a7d30`), Colin asked a fresh Codex session “Where were we up to?” without naming files. It identified 11 settled findings and all seven open topics in order. As in the [railway trials](railway-comparison.md#how-the-comparison-worked), `AGENTS.md` was already in context, limiting what this tells us about [automatic discovery](design-decisions.md#why-rely-on-automatic-discovery).

### Trial adoptions

On 19 December 2026 three projects adopted [Revision 1](../CHANGELOG.md#revision-1--19-december-2026) on their local `main` branches. We compared each trial with its starting point, kept useful findings from alternatives and checked both shared files against the tag. Proposed fixes remained open.

| Project | Local change | What we kept and why |
| --- | --- | --- |
| [cartpole-physics](#cartpole-physics-setup) | `2dce084` → `216a47f` | Trial 02 explained the Heun counts and linked to the website’s decisions. We added worked checks and trial 01’s explanation of why the second pole was shortened. |
| [piook](#piook-setup) | `2b64f00` → `d2c4e57` | The single compact Lode led to the wiring precaution, decoder evidence and two proposals. We also placed the warning beside the wiring instructions. |
| [Redzen](redzen-trials.md#what-redzen-adopted) | `160b0ec` → `ff13eb3` | Trial 02 preserved evidence of a truncation risk and left the remedy open. Trial 01 supplied a worked Base64 example. |

**Before any worktree cleanup**, [check for uncommitted work](../lode-working.md#protect-uncommitted-work). At adoption, cartpole-physics and Redzen still had changes in `lode-working-trial`. The second worktrees used `lode-working-trial-02`. Cleanup needs a separate decision.

### piook setup

With `a362466` on piook `2b64f00`, Colin read only the final report. It described routine changes before warning of possible hardware damage. We now [lead with serious risks](../setup.md#report-to-the-user) and [put warnings beside instructions](design-decisions.md#where-should-serious-warnings-appear). [Raspberry Pi’s input guidance](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html#gpio) informed the warning to leave the data line disconnected until compatibility was verified. The circuit remained unchecked.

A temporary GCC harness on Windows replayed all eight synthetic cases. The decoder accepted the `0xF4` example and rejected `0xF8`. No capture established which the sensor sends. The Linux build and live hardware were untested.

### cartpole-physics setup

Both trials on `2dce084` named a read-only website repository. Only the setup guide differed among the supplied files. The first (`ccda8ce`) found why the second pole was shortened (`0b89f69`). The second (`b46ed35`) missed that reason but found the website’s Lode (`c4050ce`), explaining why damping can differ by hinge. Checking related repositories helped here. Two trials cannot establish reliability.

The second Lode explained why the Heun step counts differed. A run could meet the final error limit yet exceed it earlier. We reproduced the peak errors at 426, 1,052 and 1,053 steps. The Lode linked to the 1 ms RK4 series to check the 426-step run. We also checked the moving-pole case in §6.3, which exercises both damping terms together. See the [paper source](https://github.com/colgreen/sharpneat-web/blob/2c0fe8407a9e7246ef3aa12298f94678c94775ca/public/research/cart-pole/cart-pole-equations.html) and [companion instructions](https://github.com/colgreen/cartpole-physics/blob/33e1f7d7de5d687b2e76be3f9c40690b53bf2575/README.md#reproduce-table-5). The rendered demo chart remained unchecked.
