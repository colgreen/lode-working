# Shorten the README

**Closed · 28 December 2026.** The [README](../../../README.md) went from 977 words to 876. We kept the optimisation example and the explanation of the agent’s responsibilities. The original aim was 700–750 words. No further cuts were agreed.

## What changed

| Section | Words at `6ff83eb` | Words after review |
| --- | ---: | ---: |
| Introduction | 94 | 202 |
| [Would Lode Working help your project?](../../../README.md#would-lode-working-help-your-project) | 278 | 166 |
| [How it works in practice](../../../README.md#how-it-works-in-practice) | 218 | 216 |
| [Getting started](../../../README.md#getting-started) | 353 | 258 |
| [About this repository](../../../README.md#about-this-repository) and [Licence](../../../README.md#licence) | 34 | 34 |
| **Total** | **977** | **876** |

Counts include headings and the setup request. The 363 words recorded for Getting started during editing came from an intermediate draft. Both final sections stayed unchanged.

### Why the introduction grew

The [opening](../../../README.md) now illustrates the [range of knowledge a Lode can hold](../../design-decisions.md#how-the-readme-introduces-lode-working). The optimisation example shows the value of an investigation that leaves the code unchanged. Recording how performance varied with dataset size helps a future reader see when to reconsider the decision. The introduction also explains how writers can trace conclusions back to evidence. The railway history example stays in the [research profile](../../../profiles/research.md).

### How readers decide whether to adopt the method

Four first-person examples help readers recognise problems before they read about the agent’s responsibilities. The section closes by asking readers to consider how well they and their agent already find and use project knowledge.

Readers reach the shop importer dialogue after 373 words, down from 403. The agent consults the Lode unprompted. The updated entry preserves [the owner’s reasoning](../../design-decisions.md#example-selection) about why both versions needed delivery dates and why the team still plans to retire version 1.

### How readers get started

We kept the setup request and simplified the offline instructions. [What to tell your agent](../../../README.md#what-to-tell-your-agent) separates new and existing projects and explains what the [initial investigation](../../../setup.md#build-the-initial-lode) can reveal. [What to expect](../../../README.md#what-to-expect) lists the default files and explains the agent’s authority to reorganise the Lode and delete completed plans.

## Checks

We read the draft from the top and from the setup shortcut, compared both routes with the local setup guide and core, and ran the relevant [routine checks](../../verification.md#routine-checks). The [first-time adoption exercise](../field-trials.md#first-time-adoption) remains a separate, optional field trial.
