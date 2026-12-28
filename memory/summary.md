# Maintainer summary

Lode Working builds on Lode Coding and extends it beyond software development. The AI agent maintains the Lode as work proceeds. This shared record gives agents persistent project memory and lets people check the reasoning behind decisions independently.

## Plans

- **Publication pending.** The December reviews are complete on `review-20261220`. The core and setup guide have changed since the [23 December rehearsal](verification.md#revision-2-rehearsal). The core still carries the [Revision 1](https://github.com/colgreen/lode-working/tree/revision-1) label.
  - Before merging to `main`, [prepare Revision 2](verification.md#publishing-a-revision), update the [changelog](../CHANGELOG.md) and compare [startup reading costs](verification.md#reading-costs) with the baseline at `4dbd968`.
  - Run the [full checks](verification.md#before-publishing-a-revision) on the numbered candidate, including handover and behaviour tests with a fresh assistant. The online setup route remains unverified.
- **Optional [field trials](plans/field-trials.md).** We could observe a newcomer trying setup, follow a Redzen design discussion if Colin considers splitting the library, or compare the Lode with ordinary documentation.

## Map

- The [design notes](design-decisions.md) explain who each document serves, how we choose examples, [why we share one core](design-decisions.md#why-one-core), when to pause and what to leave for the next session.
- The [December README review](plans/archive/shorten-readme.md) compares section lengths and records the [checks](plans/archive/shorten-readme.md#checks). The [design notes](design-decisions.md#how-the-readme-introduces-lode-working) explain the editorial choices.
- The [setup guide](../setup.md) covers adoption. The [billing service](../profiles/software.md#maintaining-an-energy-billing-service) and [railway history](../profiles/research.md#writing-a-railway-history) show the method in use.
- [Verification](verification.md) covers routine checks, releases and trial results. The [upgrade tests](verification.md#links-across-core-revisions) show why we check links outside `AGENTS.md`.
- The [adoption record](verification.md#trial-adoptions) explains which Lodes cartpole-physics, piook and Redzen kept locally. The [Redzen trials](redzen-trials.md) and [railway comparison](railway-comparison.md) show what fresh sessions recovered. Longer-term upkeep remains unmeasured.

## Terminology

- **Core** means the [shared instructions](../lode-working.md). A **profile** adds guidance specific to a kind of work.
- **Cognitive ownership** means the user retains the understanding and judgement needed to explain, direct and take responsibility for the work.
- A **workstream** is a body of related work. A **plan** helps us explore, organise and resume that work. A **handover** prepares someone to pick it up.
