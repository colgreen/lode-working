# Maintainer summary

Lode Working builds on Lode Coding for software development and extends the method to non-coding projects. The Lode is a body of knowledge that people can consult independently. It also serves as the assistant’s persistent project memory. The assistant maintains it as the work proceeds.

**Release and trials — 19 December 2026.** [Revision 1](../CHANGELOG.md) is on `main`. The [published tag](https://github.com/colgreen/lode-working/tree/revision-1) matches the local tag at `00daecb`. Cartpole-physics, piook and Redzen have all [adopted the pair locally](plans/archive/trial-adoption.md#current-position). The [method review](lode-method-review-plan.md#field-trial) still has to assess upkeep during ordinary work.

## Map

- See [repository documents and audiences](design-decisions.md#repository-documents-and-audiences) for what belongs in each document and how much detail to include in the README.
- [Shared instructions](../lode-working.md) cover collaboration and maintaining the Lode. See [design decisions](design-decisions.md) for the reasons behind the guidance.
- [Publishing a revision](#publishing-a-revision) covers numbering, the [changelog](../CHANGELOG.md) and Git tags.
- [Setup](../setup.md) covers adoption. The [billing service](../profiles/software.md#maintaining-an-energy-billing-service) and [railway history](../profiles/research.md#writing-a-railway-history) illustrate the method in different domains.
- [Verification](verification.md#routine-checks) covers routine and release checks, setup examples and field trials. The [Redzen trial plan](plans/redzen-field-trial.md#observations) compares its two setups.
- [Example selection](#example-selection) explains which projects and situations to illustrate.
- **Background.** The [superseded 8 December review](plans/archive/repository-review-plan.md) records an earlier approach to discrepancies. The [completed adoption plan](plans/archive/trial-adoption.md) explains which trial Lodes we kept and why.

## Terminology

- **Core** means the shared instructions in `lode-working.md`. A **profile** adds guidance specific to a kind of work.
- **Cognitive ownership** means the user retains the understanding and judgement needed to explain, direct and take responsibility for the work.
- A **workstream** is a body of related work. A **plan** helps us explore, organise and resume that work. A **handover** prepares someone to pick it up.

## Plans

- **Current focus.** We adopted the revised [README](../README.md) on this branch. The [README review](plans/readme-review.md) records the remaining questions. The [repository review](plans/review-2026-12-20.md) is open at [finding 9](plans/review-2026-12-20-practice.md#9-the-first-session). The [shorter core](../lode-working.md) is under review before [publication](#publishing-a-revision). The [reading estimates](verification.md#reading-costs) leave open how it affects behaviour in fresh sessions.
- The [method review](lode-method-review-plan.md#current-position) tracks the setup discussion and the later railway exercise.
- The [Redzen field trial](plans/redzen-field-trial.md#current-position) records both first answers. The design and continuity exercises remain open.

## Publishing a revision

Merging to `main` publishes the changes. The [README setup request](../README.md#getting-started) points there. Number the [core](../lode-working.md) and [licence](../LICENSE) as a pair. Advance the number once before merging changes to either file. Several development commits can contribute to one revision. Changes confined to setup, examples or other documentation leave the number unchanged.

1. Put the next number and date below the title in `lode-working.md`. Use the same wording for the newest heading in the [changelog](../CHANGELOG.md). Explain what adopting projects will notice and any action they should consider.
2. Run the [pre-publication checks](verification.md#before-publishing-a-revision) on the candidate revision.
3. When publishing, tag the commit as `revision-1`, `revision-2` and so on. Verify that the tag contains the reviewed pair and its changelog entry. The changelog stays here. Projects copy [just the pair](../setup.md#what-to-copy).

## Example selection

Keep examples sparse, fictional and broadly applicable. Choose projects where a decision or source from an earlier stage matters when someone resumes the work. Keep setup snippets usable across projects. Put subject-specific examples in the relevant profile. The core prompt includes one short entry showing a decision and its rationale. Use the field trial to identify where readers need further guidance.
