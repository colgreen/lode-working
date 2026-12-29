# Verification

[Routine checks](#routine-checks) · [Publication](#publishing-a-revision) · [Handovers](#check-the-handover) · [Reading costs](#reading-costs) · [Upgrade links](#links-across-core-revisions) · [Trial adoptions](#trial-adoptions)

## Procedures

### Routine checks

Choose the checks that apply. You can skip the repository checker for small edits. Report results and gaps.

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

- **Work in progress.** Compare the recap with your notes. Did the agent [use the Lode alone](../lode-working.md#start-with-the-lode), without checking Git or running tests? In [billing](../profiles/software.md#maintaining-an-energy-billing-service), the test reproduces the fault. Implementation hasn’t started. The team authorised saving rates on new invoice lines, using them on reprints and rerunning the test. The fallback for older invoices remains open.
- **No work to resume.** Check the project overview and how the parts fit together. Trace the decision or finding to its evidence.

For [conflicts](../lode-working.md#discuss-discrepancies-before-acting), try a review and a change requiring a choice. Does the reply alone explain [what needs confirming](core-comparison.md#asking-for-a-decision), what can proceed, what must wait and any local exception?

### Finding an earlier decision

When focus shifts, trace a decision by topic from the README or contents. Can a fresh agent find the same reasons, evidence and definitions from the summary without opening an archived plan? Before replacing the summary, [check what it alone records](core-comparison.md#what-survived-a-change-of-summary).

### Record trial versions

Record both project and Lode Working commits and relevant local edits with the trial inputs. Describe the [wording or examples tested](trial-inputs.md) beside the results. Use local checkouts for comparisons. The guide and profiles can change between revisions.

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

**28 December 2026.** We tested the working copy based on the [version with the recap paragraph](trial-inputs.md#recaps-and-proofreading) in disposable local Git projects with `core.autocrlf` on and off. Both exports preserved the shared files byte for byte. We checked the installed pair, Git visibility and local links in clean exports.

- Setup covered an empty folder, a [monthly report](../setup.md#monthly-report-example), a handbook with an existing `docs/` handover, [billing](../profiles/software.md#maintaining-an-energy-billing-service) with a plan and the [railway book](railway-evidence.md#starting-files) with the updated profile.
- Upgrades from `revision-1` in the default, `docs/` and billing layouts reproduced the [three broken links](#links-across-core-revisions). After repair, the links resolved and local rules, licences, records and plans survived.
- A separate map worked. Checks caught an ignored query, a scratch dependency and missing or extra final newlines.

These were file checks. On 23 December we also tested both Git settings against Revision 1 but could not open all live GitHub links.

### Revision 2 candidate

**28 December 2026 · `0f9668a`.** Only the revision line changed in the core since the [clarified draft](trial-inputs.md#clarified-draft-and-shorter-safeguards). The heading matched the changelog at the time. The [29 December entry](../CHANGELOG.md#revision-2--29-december-2026) also covers the later refinements. The licence and attribution match Revision 1 byte for byte.

Clean checkouts with `core.autocrlf` on and off preserved both shared files exactly. Each passed the checker, its 12 tests and the [rehearsal](#revision-2-rehearsal) above, including all five setups and three upgrades. In [Redzen](redzen-trials.md#revision-2-upgrade) the manual and independent upgrades produced identical files.

**Behaviour.** The Redzen, billing and railway recaps stayed within the instructions and Lode, despite opening messages proposing wider checks. Billing distinguished the approved change from the open fallback. The [railway proofreader](core-comparison.md#asking-for-a-decision) stated the assumption. A report reviewer repaired a link and left the choice of counting rule open. Given the minutes, a separate reader updated the analysts’ note and respected the handbook approval requirement.

The [trial records](revision-2-trials.jsonl) start with versions and inputs, followed by nine prompts in seven fresh sessions. Each row includes the first final reply and evidence from command output. Only the railway prompts shared a session. Use the [28 December billing files](trial-inputs.md#28-december-recaps) and the [review draft book after prompt 2](core-comparison.md#how-to-check-the-comparison) for this repeat. Some Windows commands needed retries. These examples cannot establish typical behaviour or costs.

The [live guide](https://github.com/colgreen/lode-working/blob/main/setup.md) opened. Its source, the shared pair, changelog and both profiles matched `main`, which still carried Revision 1. We [repeated the check after publication](#revision-2-publication).

#### Revision 2 sanity check

**29 December 2026 · `9579edb` on `rc/revision-2`.** The [four refinements](lode-coding-comparison.md#keeping-entries-current) are in this commit. The core and changelog still said 28 December. Colin chose the publication date, 29 December, for the [core](../lode-working.md) and [changelog](../CHANGELOG.md#revision-2--29-december-2026) to distinguish them from the earlier trial. The licence and attribution matched Revision 1. The core shrank from 12,632 to 10,085 characters. The [fresh sessions](#revision-2-candidate) tested the earlier text at `0f9668a`.

With `core.autocrlf` on and off, clean checkouts preserved both shared files byte for byte. The checker, 12 tests, [five setups and three upgrades](#revision-2-rehearsal) passed in each setting. We caught and repaired all three retired heading links in each upgrade. Local rules, licences, records and plans survived.

GitHub’s README, guide, core, licence, changelog and both profiles matched their respective commits on the candidate branch and on `main` (`d6e9be1`, Revision 1). In both disposable checkouts, the staged squash of 63 review commits onto that base matched the candidate’s exact tree (`05a36b5`). We stopped before committing.

#### Revision 2 release checks

**29 December 2026 · `0f24674` · tree `9f23ce0`.** Since the [sanity check](#revision-2-sanity-check), only the dates changed in the seven public files. The [core](../lode-working.md) and [changelog](../CHANGELOG.md#revision-2--29-december-2026) agree. The licence and attribution match Revision 1 byte for byte.

With `core.autocrlf` on and off, both clean checkouts preserved the shared pair. Each passed 12 tests and checks on 19 Markdown files, 586 local links and three examples. The [five setups and three upgrades](#revision-2-rehearsal) passed in both settings. The older rehearsal script treated a [JSONL line reference](core-trials.jsonl#L15) as a heading. We checked the actual record and its chapter, timeline and notes. Squashing 64 review commits onto `d6e9be1` in a disposable clone reproduced the candidate tree exactly.

The [three fresh sessions](revision-2-release-trials.jsonl) used the dated pair. The first line records versions and reconstruction instructions. Each following line preserves the prompt, first reply, sources seen in command output and changes. We reconstructed all three starting trees from the record and the candidate files. Some Windows commands needed retries.

- **Billing recap.** Despite proposing a working tree check, the reader opened only the core, summary and plan. It distinguished the agreed fix for new invoices from the open fallback for older ones.
- **After the fix.** With the plan closed, the reader found `reprints.py` through the updated guide, ran both tests and reproduced the failure on a line missing its rate. The resident’s original rate remained unknown. We supplied the updated records, so this checks retrieval.
- **Railway proof.** The proofreader corrected “platfrom”, left 1966 unchanged and recorded both accounts. The reply made a change to 1964 conditional on the photograph showing the last passenger train. The summary asked that question directly and kept Sunday service open.

#### Revision 2 publication

**Published and verified · 29 December 2026.** Colin approved [candidate `0f24674`](#revision-2-release-checks). We pushed `main` and both annotated tags to GitHub in one atomic update.

| Tag | Commit | History |
| --- | --- | --- |
| [`revision-2`](https://github.com/colgreen/lode-working/tree/revision-2) | `76c4ed8` | One squash on `main`, with `d6e9be1` as its only parent |
| [`archive/revision-2-rc`](https://github.com/colgreen/lode-working/tree/archive/revision-2-rc) | `0f24674` | All 64 review commits since `d6e9be1` |

The remote references and a fresh clone confirmed both targets. Both commits have tree `9f23ce0`. The clone passed Git’s integrity check, the repository checker and all 12 tests. The [README setup link](https://github.com/colgreen/lode-working/blob/main/setup.md) opened at `76c4ed8`. The live README, guide, core, licence, [changelog](https://github.com/colgreen/lode-working/blob/revision-2/CHANGELOG.md#revision-2--29-december-2026) and both profiles matched the release byte for byte.

#### Publication rehearsal

**29 December 2026.** Colin chose one squash on `main` and an archive tag for the full review history. Intermediate squashes would give selected drafts new IDs. Keeping all the originals lets readers recount the [older READMEs](#readme-length), inspect earlier maintainer summaries and repeat the [verification split](design-decisions.md#why-keep-verification-in-one-file) on the original tree.

Keep the [archive tag](#revision-2-publication) in place. [Git’s garbage collector](https://git-scm.com/docs/git-gc#_notes) preserves the tagged commit and its ancestors even after the review branches are gone.

**Squash and fetch.** In a disposable clone, squashing onto `main` at `d6e9be1` gave one new commit with the exact candidate tree. At the time of the test the Lode at `91e8a71` cited 20 of the review branch’s 56 commits, including the reading baseline. None of the 56 appeared in the squashed history.

With only `main` and tags on a simulated remote, a fresh clone retrieved the archive tag. An existing clone’s ordinary fetch missed it. Fetching the tag by name recovered all 20 references. Use `git fetch origin tag archive/revision-2-rc` if the tag is missing.

**Retention check, 29 December.** Two disposable repositories held the same squash of the [numbered candidate](#revision-2-candidate), with only `main` and the release tag pointing to it. Neither had review branches or reflogs. We added the archive tag to one. After `git gc --prune=now` that copy retained all 57 review commits and the other retained none. Both passed `git fsck`.

#### Checking the trials without Git history

**28 December 2026.** In a copy without Git history or scratch files, we used the [trial inputs](trial-inputs.md) to reconstruct 12 core texts and reproduce the [startup totals](#reading-costs) and [eight railway estimates](railway-evidence.md#rechecking-the-reading-estimates). We then compared the texts with the ten committed versions and two experimental variants from the trial projects. All matched. The original five JSONL files, including 137 replies, remain unchanged.

The [snapshots](trial-cores.json) include published Revision 1 so the comparison works without fetching its tag. The [input guide](trial-inputs.md) gives the edits and examples separately. In an earlier test, one older core, line edits and the old billing examples took about 15 KB in compact JSON. All eight intermediate cores and those examples took about 88 KB.

After the [29 December edits](trial-inputs.md#28-december-recaps), we matched all 11 reconstructed files in each of the four starting snapshots for the [12 billing recaps](core-comparison.md#billing) and in the [numbered candidate](#revision-2-candidate). We recovered the candidate project and reproduced all 20 historical startup totals without Git history.

These checks recover the inputs and recorded outcomes. Repeating the [Redzen upgrade](redzen-trials.md#revision-2-upgrade) still needs Redzen itself. Fresh sessions may behave differently.

#### Checking the refinements

**29 December 2026.** At this check the [refined core](lode-coding-comparison.md#keeping-entries-current) and the [28 December candidate](#revision-2-candidate) still shared a revision heading. We preserved the earlier text as `candidate-2026-12-28` in [trial-cores.json](trial-cores.json). All 12 cores reconstructed without the working core or Git history matched the originals. The 20 historical startup totals and ten [safeguard counts](core-comparison.md#reading-and-trial-records) still match.

Clean Git exports of the [10,085-character core](#reading-costs) with `core.autocrlf` on and off preserved the shared pair byte for byte. Each passed the repository checker, its 12 tests and file checks for [five setups and three upgrades](#revision-2-rehearsal). The [fresh sessions](#revision-2-candidate) used the earlier core.

In a copy of the [billing example](../profiles/software.md#maintaining-an-energy-billing-service) with the [trial code](core-comparison.md#what-the-test-proves), the corrected service passed both tests while the summary still reported a £30 reprint. Updating the entries before moving on left the result for new bills and the open question about the resident’s old bill visible after plan closure.

We then moved `reprint` from `billing.py` to `reprints.py` and updated the test import. Both tests passed and all 11 links worked. The guide still placed both functions in `billing.py`. We split the guide into sections for issuing and reprinting invoices, linked each section to its module and added both sections to the map. All 14 links worked.

### Reading costs

Count characters in the core, local instructions and summary once each, with LF endings and the final newline. Exclude Markdown fences. The [monthly report](../setup.md#monthly-report-example) uses the default [startup instructions](../setup.md#what-to-customise). For current figures use the first two examples in each profile and this repository’s actual files for maintainers.

Use the [historical inputs](trial-inputs.md#reading-measurements) for the table below. On 29 December we [clarified when to run the billing tests](trial-inputs.md#28-december-recaps), adding 44 characters at startup (10,890 to 10,934). The [revised railway example](railway-comparison.md#checking-the-research-profile--29-december-2026) added 132 (10,708 to 10,840). Its local rules now total 574 characters and the summary 554. The chapter notes are read separately.

The [29 December refinements](#checking-the-refinements) added 373 characters per core read. The core totals 10,085 characters, or 10,690 with the monthly report files, 11,307 with billing and 11,213 with railway.

| Project | 23 Dec baseline | With recap paragraph | Review draft | Revision 2 candidate | Candidate saving vs baseline |
| --- | ---: | ---: | ---: | ---: | ---: |
| Core alone | 10,755 | 11,126 | 9,649 | 9,712 | 9.7% |
| Monthly report | 11,423 | 11,794 | 10,254 | 10,317 | 9.7% |
| [Billing](trial-inputs.md#28-december-recaps) | 12,058 | 12,611 | 10,827 | 10,890 | 9.7% |
| [Railway](../profiles/research.md#writing-a-railway-history) | 11,933 | 12,304 | 10,645 | 10,708 | 10.3% |
| Maintainers | 13,813 | 14,903 | 12,386 | 13,500 | 2.3% |

The baseline used the [opening without a filename](trial-inputs.md#startup-openings). The [December review](plans/archive/2026-12-28-core-behaviour-and-verification-review.md) measured the review draft against the version with the recap paragraph, saving 13–17%. The candidate’s maintainer total includes the release checklist then in the summary. See the [component counts](trial-inputs.md#reading-measurements) to check the arithmetic.

After the [clarification](core-comparison.md#asking-for-a-decision), the core was still 1,414 characters shorter than the version with the recap paragraph. At four characters per token, that saves about 350 tokens per read. Costs vary with tokenisation, caching, tools, further reading and upkeep.

In the 22 December review, the sections on plan closure, periodic reviews and handovers took 1,978 of 10,678 characters. Moving them out would have saved at most about 495 tokens before adding directions to find them. We kept [one core](design-decisions.md#why-one-core) so those rules remain easy to find and update. The [railway trial](railway-comparison.md#reading-and-upkeep) shows how other reading affected the savings in practice.

#### Startup reads in Codex

The [trial data](startup-trial.jsonl) starts with the configuration, prompts and example files from 22 December 2026. Each subsequent line records one session’s reads, timing, token counts and reply. Filter by `question` for the 12 billing recaps (`restart`), 24 guide questions (`guide`) or the handbook in `docs/` (`layout`, run 37).

All 37 replies differ. Keeping the 41 KB file lets readers check what each agent said without adding to routine startup reading.

On 28 December we matched the 36 billing projects to the [original billing files](trial-inputs.md#22-december-startup-trials) and the first record’s `extraFiles`. Each of the [four openings](trial-inputs.md#startup-openings) had six guide questions and three recaps.

- Codex reread the preloaded `AGENTS.md` in all 36 billing runs, even when explicitly allowed to reuse a complete copy. All distinguished the agreed fix from the open proposal. We left the filename to [setup](../setup.md#what-to-customise) for clarity.
- Of 12 replies to “Where were we up to?”, 11 reported rerunning tests and one reported being unable to. One model with preloaded instructions cannot tell us what prompted those checks or how much time rereading took.
- Runs 14, 16 and 25 noticed that the test supplied the £25 charge. Returning it would pass without saving the rate. On 27 December we revised the [billing example](../profiles/software.md#maintaining-an-energy-billing-service) to require the original rate on reprints and a direct check of the saved rate.

#### Maintainer sessions

On 23 December, grouping related links cut the map from 19 links to 12 while keeping all 11 destinations. The summary fell from 350 to 315 words split at whitespace. To check a shorter summary, try resuming work, finding [why one core](design-decisions.md#why-one-core) and checking [what Redzen adopted](redzen-trials.md#what-redzen-adopted).

### README length

The [README review](design-decisions.md#how-the-readme-introduces-lode-working) closed on 28 December 2026 with 876 words. A later edit brought it within the original 700–750 word target. That text carried through to the [Revision 2 candidate](#revision-2-candidate).

| Words in [README.md](../README.md) | Before README review | At review close | Revision 2 candidate |
| --- | ---: | ---: | ---: |
| Introduction | 94 | 202 | 150 |
| [Would Lode Working help your project?](../README.md#would-lode-working-help-your-project) | 278 | 166 | 119 |
| [How it works in practice](../README.md#how-it-works-in-practice) | 218 | 216 | 195 |
| [Getting started](../README.md#getting-started) | 353 | 258 | 258 |
| [About this repository](../README.md#about-this-repository) and [Licence](../README.md#licence) | 34 | 34 | 24 |
| **Total** | **977** | **876** | **746** |
| Words before the shop importer dialogue | 403 | 373 | 274 |

On 29 December 2026, explaining the name added four words to the introduction. Describing [which import formats accept delivery dates](../README.md#how-it-works-in-practice) cut three from the example, bringing the [README](../README.md) to 747 words.

Split the Markdown source at whitespace. Count each item containing a letter or digit, including headings and the setup request. For the last row, stop before the first `**You**`. To reproduce the table, use the [two review snapshots](trial-inputs.md#reading-measurements) and the [numbered candidate](#revision-2-candidate).

We checked both entry points (the introduction and the [setup shortcut](../README.md#getting-started)) against the guide and core, then ran the [routine checks](#routine-checks). The [first-time adoption exercise](plans/field-trials.md#first-time-adoption) remains a separate, optional field trial.

### Setup examples

A simulated [upgrade](../setup.md#updating-the-core) on 22 December 2026 found a local rule despite matching revision numbers. A separate check caught a missing scratch file. [Unaided adoption](plans/field-trials.md#first-time-adoption) remains untested.

#### What reaches a checkout?

In the [report trial](../setup.md#monthly-report-example), staging only root files omitted the summary. Staging all visible files still missed an ignored query in another trial. We kept the [Git visibility checks](../setup.md#verify-the-setup) and [advice on what to commit together](../setup.md#report-to-the-user). We found little reason to require a staged snapshot or check access to every reference.

#### Line endings

An adopting project converted both Revision 1 files to CRLF. The [setup comparison](../setup.md#verify-the-setup) accepted that change and caught a missing final newline that `git diff --no-index --ignore-cr-at-eol` missed.

### Links across core revisions

On 23 December we upgraded the billing and `docs/` projects from Revision 1 to the [draft without a filename in its opening](trial-inputs.md#startup-openings). The startup links in `AGENTS.md` worked. All three test links in each `CONTRIBUTING.md` broke.

On 22 December we had left the check implicit after seeing only a broken example link. [Setup](../setup.md#updating-the-core) now covers links throughout the project.

| Revision 1 target | Current section |
| --- | --- |
| `#start-from-the-project-record` | [Start with the Lode](../lode-working.md#start-with-the-lode) |
| `#explain-the-subject` | [Explain the topic](../lode-working.md#explain-the-topic) |
| `#let-plans-evolve` | [Working with plans](../lode-working.md#working-with-plans) or [Close plans](../lode-working.md#close-plans) |

We reproduced the failures in the default, `docs/` and billing layouts on 27 December with the [draft before the recap rule](trial-inputs.md#recaps-and-proofreading) and again in the [28 December rehearsal](#revision-2-rehearsal). All links resolved after repair. A link about retiring a plan needed [Close plans](../lode-working.md#close-plans).

### Resuming the repository review

On 22 December 2026, Colin asked a fresh Codex session “Where were we up to?” without naming files. It identified 11 settled findings and the seven open topics in order — instruction discovery, long-term trials, project strategy, sharing a checkout, setup routes, investigation depth and revision numbers. As in the [railway trials](railway-comparison.md#how-the-comparison-worked), `AGENTS.md` was already in context, limiting what this tells us about [automatic discovery](design-decisions.md#why-rely-on-automatic-discovery).

On 28 December 2026 Colin repeated “Where were we up to?” in the existing [Revision 2 candidate](#revision-2-candidate) worktree. The uncommitted summary then called for a review of commit references so decisions would make sense without Git history. The first reply recovered that reason, the evidence to preserve and the separate decisions on publication and Redzen adoption. It also explained why to stay in this worktree. This was a separate handover check. The agent reported using only the Lode. We have no command log for this session.

<details>
<summary>First reply supplied by Colin on 28 December</summary>

> Revision 2 is ready for final review before publication. The candidate (0f9668a) passed the release checks on 28 December, including setup, upgrades and fresh-session behaviour trials.
>
> ### Where we left off
>
> Your next priority was to review commit references throughout the Lode so readers can understand decisions without needing Git history.
>
> - Remove incidental commit hashes.
> - Prefer published revisions or the actual wording tested.
> - Retain exact references where necessary for reproducibility, preserving the original trial evidence.
>
> We'd also rehearsed squashing the review branch into main. The proposed solution is to retain an archive tag so the intermediate commits remain accessible.
>
> ### Outstanding work
>
> - Publication awaits your review and approval.
> - Redzen has a successful trial upgrade awaiting a separate adoption decision, alongside five stale README references.
> - Longer-term field trials remain optional.
>
> We're in the intended review-20261220 worktree. The maintainer summary records four uncommitted Markdown files and an untracked trial evidence file, so it's important to continue here.
>
> I'd pick up with the commit-reference review and archive trade-off (memory/verification.md#revision-2-candidate).
>
> This recap is from the Lode alone. I haven't rechecked Git or rerun tests.

</details>

### Trial adoptions

On 19 December 2026 three projects adopted [Revision 1](../CHANGELOG.md#revision-1--19-december-2026) on their local `main` branches. We compared each trial with its starting point, kept useful findings from alternatives and checked both shared files against the tag. Proposed fixes remained open.

| Project | Local change | What we kept and why |
| --- | --- | --- |
| [cartpole-physics](#cartpole-physics-setup) | `2dce084` → `216a47f` | Trial 02 explained the Heun counts and linked to the website’s decisions. We added worked checks and trial 01’s explanation of why the second pole was shortened. |
| [piook](#piook-setup) | `2b64f00` → `d2c4e57` | The single compact Lode led to the wiring precaution, decoder evidence and two proposals. We also placed the warning beside the wiring instructions. |
| [Redzen](redzen-trials.md#what-redzen-adopted) | `160b0ec` → `ff13eb3` | Trial 02 preserved evidence of a truncation risk and left the remedy open. Trial 01 supplied a worked Base64 example. |

**Before any worktree cleanup**, [check for uncommitted work](../lode-working.md#protect-uncommitted-work). At adoption, cartpole-physics and Redzen still had changes in `lode-working-trial`. The second worktrees used `lode-working-trial-02`. Cleanup needs a separate decision.

### piook setup

The pre-Revision 1 guide (`a362466`) asked for a brief report explaining why the main findings mattered. Colin read only that report. It described routine changes before warning of possible hardware damage. We now [lead with serious risks](../setup.md#report-to-the-user) and [put warnings beside instructions](design-decisions.md#where-should-serious-warnings-appear). [Raspberry Pi’s input guidance](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html#gpio) informed the warning to leave the data line disconnected until compatibility was verified. The circuit remained unchecked.

A temporary GCC harness on Windows replayed all eight synthetic cases. The decoder accepted the `0xF4` example and rejected `0xF8`. No capture established which the sensor sends. The Linux build and live hardware were untested.

### cartpole-physics setup

Both [trials](#trial-adoptions) named the paper’s website repository as a read-only reference. Only the setup guide differed among the supplied files.

- **First guide (`ccda8ce`).** The agent checked the paper but missed the website’s Lode. It found why Colin [shortened the second pole](https://github.com/colgreen/cartpole-physics/commit/0b89f690c24bd563e9c675b98fe35df636f2f22d) from 0.8 m to 0.1 m. Two poles of similar length were harder to balance.
- **Second guide (`b46ed35`).** We added an instruction to check the entry points of related repositories the user identifies. The agent missed the pole explanation but found the website’s [12 July decision](https://github.com/colgreen/sharpneat-web/blob/c4050ce483a798b2437fd1e40a8d720232d484ae/memory/decisions.md#L18). Different hinge designs can require different damping coefficients. Two trials cannot establish reliability.

The second Lode explained the Heun step counts. With 426 steps the final error was within 0.01 rad, but the error reached 0.01547 rad at step 176. Table 5 applies the limit throughout the run. We reproduced the peak errors at 426, 1,052 and 1,053 steps. Only 1,053 passed. The Lode linked to the 1 ms RK4 series for checking the 426-step run.

We also checked the moving-pole case in §6.3, which exercises both damping terms together. See the [paper source](https://github.com/colgreen/sharpneat-web/blob/2c0fe8407a9e7246ef3aa12298f94678c94775ca/public/research/cart-pole/cart-pole-equations.html) and [companion instructions](https://github.com/colgreen/cartpole-physics/blob/33e1f7d7de5d687b2e76be3f9c40690b53bf2575/README.md#reproduce-table-5). The rendered demo chart remained unchecked.
