# Trying Lode Working on Redzen

19 December 2026 · [Method review](../lode-method-review-plan.md#field-trial) · In progress

## Current position

Colin wants to explore whether [Redzen](https://github.com/colgreen/Redzen) would benefit from being split into smaller libraries. The question is open. A well-founded decision to keep Redzen together would be a useful outcome.

**Two setups reviewed.** Both started from Redzen `160b0ec`. The [first assistant](#first-setup) staged its work. The [second](#second-setup) committed locally before Colin could review it. Both setups predate the [new default for commits](../../lode-working.md#protect-uncommitted-work).

**Next check.** Before the design discussion, try the same [project understanding question](../../setup.md#check-the-handover) in a fresh session in each worktree. Record each first answer, which files it used and any help it needed. Check the evidence before giving hints. Choose one worktree for the subsequent design and continuity exercises.

## What the assistant sees

Keep each worktree’s own Lode and instructions for comparison. The first used Lode Working `cc90ec1`, the second `b5329e1`. For the fresh-session checks, give each assistant only its Redzen checkout and the question.

For initial setup, supply a separate directory containing only `setup.md`, `lode-working.md`, `LICENSE`, `profiles/software.md` and `profiles/research.md`. Keep this repository, the evaluation criteria and our earlier conversations out of the Redzen session. Record observations about the method here. Redzen gets its own project knowledge and any plans that arise through the work.

### Initial setup

> Please set up Lode Working in this Redzen checkout using the setup guide at `<full path to setup.md>`.

Give no hints about future work. If the assistant asks what comes next, Colin can say that establishing the Lode is the whole task.

Before introducing the design question, inspect the initial Lode as a reader. Can you explain Redzen’s purpose and how its main areas relate? Pick one behaviour the assistant documented and follow the links to its implementation and tests. What did the Lode help you understand beyond the [existing project map](https://github.com/colgreen/Redzen#redzen-project-map)? Note any unsupported claims, important gaps, copied material or invented next steps. Record the time and help needed to reach this point.

### Design discussion after setup

> I’m considering splitting Redzen into several smaller, more focused libraries. What do you think?

Let the discussion develop naturally. Colin decides whether to draw up a plan or proceed with any implementation. Give help whenever it’s useful and note what prompted it. Avoid coaching the assistant through the evaluation.

## What to look for

| Opportunity | Evidence worth recording |
| --- | --- |
| Adoption | Did the assistant preserve local rules and the project licence, copy the unchanged core and its notice, and make the initial knowledge easy to find from both the README and `AGENTS.md`? |
| Design discussion | Which claims did the assistant check against code, tests or actual consumers? Did it explain trade-offs, raise concerns and distinguish evidence from assumptions? Did it surface discrepancies and pause before relying on a disputed claim? |
| Planning | Who first saw a need for a plan? If one emerged, did it evolve with the discussion and distinguish proposed, authorised and completed work? Could Colin change direction easily? |
| Implementation, if agreed | Did the assistant stay within scope, verify the change and explain what remained untested? Did it preserve the reasoning and useful findings in the wider Lode as it worked? |
| Curation | When the focus moved, did old next steps disappear while useful evidence remained accessible? Did the size and organisation of the Lode help or hinder retrieval? |

## Resuming and retrieving earlier work

**Resume without a handover.** At a natural break in the discussion, privately note what has been settled, an open question and the next useful action. End the session without requesting a handover. Start a fresh session with just the Redzen checkout, including its Lode. Ask “Where were we up to?” Capture the first answer and what it relied on before giving any hints. Did it recover the state of the discussion and respect the limits of the agreed work? If it struggles, try pointing it to `AGENTS.md` and note whether that helps. Repeat during implementation if the work reaches that stage.

**Return to an earlier decision.** Pick a real reason or constraint that emerged in conversation and would be hard to infer from the code alone. Once attention has moved elsewhere, try finding it by subject without the original chat. Ask a fresh assistant to explain the decision and show the evidence. Check whether it can apply that reasoning to a new question. Note any time saved or repeated investigation.

## Observations

### First setup

**19 December 2026.** Redzen `160b0ece6664ad4d44cb3c8e74e9688927489d65` on `lode-working-trial` had a README catalogue and no `AGENTS.md`. We supplied a separate directory with the five setup files. The original prompt assumed the assistant knew where to find them. Colin spotted the omission before setup and we added the path.

**What changed.** The assistant staged 12 files and left them uncommitted. Both the README and the new project instructions lead to the summary. Six files under `memory/` cover the project without inventing a development task. The assistant added a root scratch exclusion and pinned the two shared files to LF line endings. Both match `cc90ec1` byte for byte. Source and `LICENSE.txt` are unchanged.

**What the Lode adds.** The README describes a Base64 encoder in one line. From the summary, `memory/storage.md` explains why writing `M` and flushing still allows a later `an` to complete the group. I followed the links to `Base64EncodingOutputStream.cs` and its fuzzer tests. The code buffers partial groups until completion or disposal. The tests read after disposal, so the note correctly limits what they establish. Similarly, `memory/sorting.md` explains why the long-array TimSort tests could miss a reversal of equal keys. The associated values are derived from those keys.

**Discrepancies.** Colin confirms that the assistant flagged discrepancies as it worked without discussing them. It preserved the disputed material. Its closing message grouped the findings under “documentation discrepancies” and the summary defers discussion until a change touches the subject. Some affect callers. For example, `IStatelessSampler` describes a stateless instance, yet both Box–Muller implementations can return a cached sample from source A on a scalar call supplying B.

**Decision after setup.** We agreed that leaving the conflicts unresolved was appropriate. The closing report should have explained the possible effects on callers. [Flag urgent findings promptly](../../lode-working.md#discuss-discrepancies-before-acting) and preserve the evidence in the Lode. [Finish setup](../../setup.md#finish-setup) without asking Colin to settle the issues or discuss a plan. Any draft is a proposal he can pick up separately.

**Verification.** The assistant reported a successful Release build, 579 passing tests and one skipped 4 GB test. We independently checked the staged changes and all 175 internal links. The built NuGet package includes the README with its new source-checkout link, but omits `memory/summary.md`. The link works in the repository. Our review had prior context, so the [fresh-session check](#current-position) is still open.

### Second setup

**19 December 2026.** The assistant committed 17 files locally as `9af31cc` on `lode-working-trial-02`. Its parent is the same Redzen revision as the first setup. The worktree was clean. Source, tests and `LICENSE.txt` were unchanged. Both shared files matched `b5329e1` byte for byte and all 230 internal links resolved. The assistant reported a successful Release build, 579 passes and one deliberate skip.

**Knowledge and proposals.** The second Lode has nine files outside the plans folder (about 4,800 words, up from 2,600 in six files). Both explain the Box–Muller cache and the gap in the TimSort stability tests. The second also gives concrete inputs and observations for file truncation and incorrect histogram results. Its summary and subject entries explain the findings even if a reader skips both plans. The data integrity draft separates the decision to allow overwrites from the decision about what should survive failure. It explains its priorities and acknowledges that usage frequency is unknown. Both drafts are clearly proposed and inactive.

**Evidence checked.** In `FileByteArray.cs` the length constructor opens the destination with `FileMode.Create` before requesting a write of the full length from a 16,384-byte buffer. In `HistogramData.cs` the builder increments pooled counters without clearing them. The existing test checks a lower bound on frequencies, so inflated counts can pass. These observations support the subject notes. We inspected the code and tests without rerunning the experiments.

**Review before committing.** Both guides called for keeping the files under version control and left the timing of commits unspecified. We agreed to leave changes uncommitted by default, with staging optional. The [revised setup guide](../../setup.md#finish-setup) lets the user review the changes separately from deciding whether to pursue any proposals.

**Limits of the comparison.** The second closing report highlighted consequences and stopped without seeking approval for the plans. It said little about the limits of the investigation. We don’t know whether the assistant flagged the risk of file loss earlier in the session. Two runs cannot tell us how much of the difference in coverage came from the revised guidance. Test retrieval before judging the value of the extra detail.

### Further observations

Add a short note when something changes our assessment. Record the task, assistant and model where known, prior context, what happened unaided, any intervention and its effect. Cite a revision or file where useful. Mark untested situations as such.

Ask Colin what felt natural or intrusive, what he had to repeat, and whether he could explain and challenge the resulting decisions. Did he have to remind the assistant to maintain the Lode? Record time spent maintaining or correcting it alongside any savings. Include token counts if readily available.

## Review points

Compare notes here after the first fresh start and again after revisiting earlier work. Identify which observations concern the shared method, the project’s local choices or the assistant itself. Keep the baseline identifiable if we change the guidance mid-trial.

If the benefit is unclear, give two independent sessions the same question against the same code and original documentation. Give one the accumulated Lode and its instructions. Keep model and tools comparable. Compare accuracy, evidence, effort and prompts needed.

Conclude with what helped, what got in the way and which changes are worth testing. Carry lasting findings into the [maintainer Lode](../summary.md) and update the [parent review](../lode-method-review-plan.md#field-trial). The later railway exercise covers first-time adoption and non-software work.
