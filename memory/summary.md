# Maintainer summary

Lode Working extends Lode Coding beyond software. The agent maintains shared project knowledge so people can check the reasoning and new sessions can resume the work.

## Plans

**Next — Colin’s review of [Revision 2](../CHANGELOG.md#revision-2--28-december-2026).** The [numbered candidate](verification.md#revision-2-candidate) passed the release checks. We reviewed the [commit references](design-decisions.md#which-commit-references-help) and [reconstructed all 12 trial cores without Git history](verification.md#checking-the-trials-without-git-history). Start with the [recap comparison](core-comparison.md#billing).

**Resume in `review-20261220` on the local `rc/revision-2` branch.** The [candidate trial records](revision-2-trials.jsonl), [input guide](trial-inputs.md) and [two historical cores](trial-cores.json) are committed here. Colin may make further checks and refinements before release.

- **Wait for Colin’s approval before tagging or publishing.** At release, [archive the final candidate](verification.md#publication-rehearsal) as `archive/revision-2-rc`, squash once onto `main`, compare trees and [tag the squash](verification.md#publishing-a-revision) as `revision-2`. Verify both remote tags and check the live guide.
- **Redzen.** The [trial worktree](redzen-trials.md#revision-2-upgrade) has an uncommitted core update. Permanent adoption and review of the five [stale README references](redzen-trials.md#stale-descriptions-of-the-readme) are separate decisions.

[Field trials](plans/field-trials.md) are optional. Longer-term upkeep remains unmeasured.

**For discussion when planning Revision 3.** [Encourage wider use](design-decisions.md#uses-beyond-software-and-research) in event planning, creative work and personal record-keeping.

## Map

- [Design decisions](design-decisions.md) explain [why one core](design-decisions.md#why-one-core), when to pause and what to preserve.
- The [README design notes](design-decisions.md#how-the-readme-introduces-lode-working) and [word counts](verification.md#readme-length) show what we kept and cut.
- [Core trials](core-comparison.md) explain why we kept the [recap rule](core-comparison.md#billing) and [explicit safeguards for authorisation and uncommitted work](core-comparison.md#testing-shorter-safeguards).
- [Setup](../setup.md) covers installation and updates. The [software examples](design-decisions.md#why-two-software-examples) show how to choose a local rule and [what the billing test proves](core-comparison.md#what-the-test-proves). [Billing](../profiles/software.md#maintaining-an-energy-billing-service) uses a plan. [Railway history](../profiles/research.md#writing-a-railway-history) resumes from a summary.
- [Verification](verification.md#routine-checks) covers [checker trials](verification.md#repository-checker-trials), [upgrade links](verification.md#links-across-core-revisions) and [trial adoptions](verification.md#trial-adoptions) in cartpole-physics, piook and Redzen. We [kept the evidence with the procedures](design-decisions.md#why-keep-verification-in-one-file).
- The [startup trials](verification.md#startup-reads-in-codex), [Redzen trials](redzen-trials.md) and [railway comparison](railway-comparison.md) show what fresh sessions recovered and where they went wrong.
- The archived [28 December 2026 review of core behaviour and verification](plans/archive/2026-12-28-core-behaviour-and-verification-review.md) connects five decisions across several drafts.

## Terminology

**Core** means the [shared instructions](../lode-working.md). A **profile** helps tailor local rules to a field. **Cognitive ownership** means the user can question, explain and take responsibility for the work.
