# Maintainer summary

Lode Working extends Lode Coding beyond software. The agent maintains shared project knowledge so people can check the reasoning and new sessions can resume the work.

## Plans

**Publication pending.** On `review-20261220` the core still says Revision 1 but differs from the `revision-1` tag. Before merging to `main`, [prepare Revision 2](verification.md#publishing-a-revision).

1. Number and date the core and [changelog](../CHANGELOG.md) together. Compare [startup reading](verification.md#reading-costs) with `4dbd968`.
2. Run the [full checks](verification.md#before-publishing-a-revision) on the numbered candidate. Test the handover and changed behaviour with a fresh agent, including [when to state assumptions](core-comparison.md#asking-for-a-decision). [Local rehearsals](verification.md#revision-2-rehearsal) leave online setup unverified.

[Field trials](plans/field-trials.md) are optional. Longer-term upkeep remains unmeasured.

## Map

- [Design decisions](design-decisions.md) explain [why one core](design-decisions.md#why-one-core), when to pause and what to preserve.
- The [README design notes](design-decisions.md#how-the-readme-introduces-lode-working) and [word counts](verification.md#readme-length) show what we kept and cut.
- [Core trials](core-comparison.md) explain why we kept the [recap rule](core-comparison.md#billing) and [explicit safeguards for authorisation and uncommitted work](core-comparison.md#testing-shorter-safeguards).
- [Setup](../setup.md) covers installation and updates. [Billing](../profiles/software.md#maintaining-an-energy-billing-service) uses a plan. [Railway history](../profiles/research.md#writing-a-railway-history) resumes from a summary.
- [Verification](verification.md#routine-checks) covers [checker trials](verification.md#repository-checker-trials), [upgrade links](verification.md#links-across-core-revisions) and [trial adoptions](verification.md#trial-adoptions) in cartpole-physics, piook and Redzen. We [kept the evidence with the procedures](design-decisions.md#why-keep-verification-in-one-file).
- The [startup trials](verification.md#startup-reads-in-codex), [Redzen trials](redzen-trials.md) and [railway comparison](railway-comparison.md) show what fresh sessions recovered and where they went wrong.
- The archived [28 December 2026 review of core behaviour and verification](plans/archive/2026-12-28-core-behaviour-and-verification-review.md) connects five decisions across several drafts.

## Terminology

**Core** means the [shared instructions](../lode-working.md). A **profile** helps tailor local rules to a field. **Cognitive ownership** means the user can question, explain and take responsibility for the work.
