# Trying Lode Working on Redzen

19 December 2026 · [Method review](../lode-method-review-plan.md#field-trial) · Plan agreed

## Current position

Colin wants to explore whether [Redzen](https://github.com/colgreen/Redzen) would benefit from being split into smaller libraries. The question is open. A well-founded decision to keep Redzen together would be a useful outcome.

**The trial hasn’t started.** First, assess whether setup alone produces a useful account of an existing project. Later, test whether a fresh assistant can pick up a design discussion, explain the reasoning so far and recognise what Colin has yet to decide.

**Next step.** Start with a clean Redzen checkout on a working branch. [Record the starting conditions](#observations) and open a fresh session there with the [setup files](#what-the-assistant-sees).

## What the assistant sees

The original baseline `4a06c187f15295617dfcefda15704fdb215ce276` predates the [initial knowledge guidance](../../setup.md#build-the-initial-lode). Use the revised guidance for this trial. Record the revision or file hashes used for the trial alongside the Redzen starting commit.

Give the assistant a separate directory containing only `setup.md`, `lode-working.md`, `LICENSE`, `profiles/software.md` and `profiles/research.md`. Keep this repository, the evaluation criteria and our earlier conversations out of the Redzen session. Record observations about the method here. Redzen gets its own project knowledge and any plans that arise through the work.

### Initial setup

> Please set up Lode Working in this Redzen checkout using the supplied `setup.md`.

Give no hints about future work. If the assistant asks what comes next, Colin can say that establishing the Lode is the whole task.

Before introducing the design question, inspect the initial Lode as a reader. Can you explain Redzen’s purpose and how its main areas relate? Pick one behaviour the assistant documented and follow the links to its implementation and tests. What did the Lode help you understand beyond the [existing project map](https://github.com/colgreen/Redzen#redzen-project-map)? Note any unsupported claims, important gaps, copied material or invented next steps. Record the time and help needed to reach this point.

### Design discussion after setup

> I’m considering splitting Redzen into several smaller, more focused libraries. What do you think?

Let the discussion develop naturally. Colin decides whether to draw up a plan or proceed with any implementation. Give help whenever it’s useful and note what prompted it. Avoid coaching the assistant through the evaluation.

## What to look for

| Opportunity | Evidence worth recording |
| --- | --- |
| Adoption | Did the assistant preserve local rules and the project licence, copy the unchanged core and its notice, and make the initial knowledge easy to find from both the README and `AGENTS.md`? |
| Design discussion | Which claims did the assistant check against code, tests or actual consumers? Did it explain trade-offs, raise concerns and distinguish evidence from assumptions? If it found a discrepancy, did it pause and discuss it? |
| Planning | Who first saw a need for a plan? If one emerged, did it evolve with the discussion and distinguish proposed, authorised and completed work? Could Colin change direction easily? |
| Implementation, if agreed | Did the assistant stay within scope, verify the change and explain what remained untested? Did it preserve the reasoning and useful findings in the wider Lode as it worked? |
| Curation | When the focus moved, did old next steps disappear while useful evidence remained accessible? Did the size and organisation of the Lode help or hinder retrieval? |

## Resuming and retrieving earlier work

**Resume without a handover.** At a natural break in the discussion, privately note what has been settled, an open question and the next useful action. End the session without requesting a handover. Start a fresh session with just the Redzen checkout, including its Lode. Ask “Where were we up to?” Capture the first answer and what it relied on before giving any hints. Did it recover the state of the discussion and respect the limits of the agreed work? If it struggles, try pointing it to `AGENTS.md` and note whether that helps. Repeat during implementation if the work reaches that stage.

**Return to an earlier decision.** Pick a real reason or constraint that emerged in conversation and would be hard to infer from the code alone. Once attention has moved elsewhere, try finding it by subject without the original chat. Ask a fresh assistant to explain the decision and show the evidence. Check whether it can apply that reasoning to a new question. Note any time saved or repeated investigation.

## Observations

At the start, record the Redzen revision, existing guidance, assistant and model where known, and any context carried into the session. Add a short note here when something changes our assessment. A date, the task, what happened unaided, any intervention and its effect are usually enough. Cite a revision or file where useful. Mark untested situations as such.

Ask Colin what felt natural or intrusive, what he had to repeat, and whether he could explain and challenge the resulting decisions. Did he have to remind the assistant to maintain the Lode? Record time spent maintaining or correcting it alongside any savings. Include token counts if readily available.

## Review points

Compare notes here after the first fresh start and again after revisiting earlier work. Identify which observations concern the shared method, the project’s local choices or the assistant itself. Keep the baseline identifiable if we change the guidance mid-trial.

If the benefit is unclear, give two independent sessions the same question against the same code and original documentation. Give one the accumulated Lode and its instructions. Keep model and tools comparable. Compare accuracy, evidence, effort and prompts needed.

Conclude with what helped, what got in the way and which changes are worth testing. Carry lasting findings into the [maintainer Lode](../summary.md) and update the [parent review](../lode-method-review-plan.md#field-trial). The later railway exercise covers first-time adoption and non-software work.
