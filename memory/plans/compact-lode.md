# Shorten the maintainer notes

**Proposed · 28 December 2026.** Make it easier to find a check or understand a decision without reading through earlier reviews. The first decision is whether to separate verification procedures from supporting evidence.

## Verification

At `e664a6c`, [evidence](../verification.md#evidence) accounted for 71% of the 19 KB verification file. Moving it to a companion file would leave about 5 KB of [procedures](../verification.md#procedures). Keep the routine checks where [AGENTS.md](../../AGENTS.md) points to them. Link to findings where they help explain a check.

Review the [old counts of links to proposals](../verification.md#maintainer-sessions). Do the counts still help explain why we kept direct links? Retain a [reading cost](../verification.md#reading-costs) baseline and refresh the comparison when preparing Revision 2.

## Design decisions

The [design notes](../design-decisions.md) run to 22 KB. Trim the history of earlier reviews where the decision and its reasons suffice. Start with [why we keep some plans](../design-decisions.md#why-keep-some-plans). Could a link to the archived README review replace the account of the proposed newcomer exercise? Keep the example of having to recover [the reason for leaving an upgrade check implicit](../verification.md#links-across-core-revisions) from Git.

## Archived README review

Keep the [section counts](archive/shorten-readme.md#what-changed), the drop from 403 to 373 words before the dialogue and the [checks](archive/shorten-readme.md#checks). Replace repeated explanations with links to the [editorial decisions](../design-decisions.md#how-the-readme-introduces-lode-working).

## Checks

Preserve original trial records. Update affected links and run the [routine checks](../verification.md#routine-checks). Starting from the [summary](../summary.md), can a maintainer still find out why upgrades must check links outside `AGENTS.md` and which checks remain for Revision 2?
