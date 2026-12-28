# Shorten the README

**Closed · 28 December 2026.** The [README](../../../README.md) went from 977 words to 876 at `e664a6c`. We kept the optimisation example and the explanation of the agent’s responsibilities. The original aim was 700–750 words. No further cuts were agreed.

## What changed

| Section | Words at `6ff83eb` | Words after review |
| --- | ---: | ---: |
| Introduction | 94 | 202 |
| [Would Lode Working help your project?](../../../README.md#would-lode-working-help-your-project) | 278 | 166 |
| [How it works in practice](../../../README.md#how-it-works-in-practice) | 218 | 216 |
| [Getting started](../../../README.md#getting-started) | 353 | 258 |
| [About this repository](../../../README.md#about-this-repository) and [Licence](../../../README.md#licence) | 34 | 34 |
| **Total** | **977** | **876** |

Readers reached the shop importer dialogue after 373 words, down from 403. We kept the setup request and simplified the offline instructions. The design notes explain the [opening](../../design-decisions.md#how-the-readme-introduces-lode-working), [choice of examples](../../design-decisions.md#example-selection) and [where readers learn about the agent’s authority](../../design-decisions.md#who-chooses-what-the-assistant-maintains).

To reproduce the counts, split the Markdown source at whitespace and count each item containing a letter or digit. This includes headings and the setup request.

## Checks

We read the draft from the top and from the setup shortcut, compared both routes with the local setup guide and core, and ran the relevant [routine checks](../../verification.md#routine-checks). The [first-time adoption exercise](../field-trials.md#first-time-adoption) remains a separate, optional field trial.
