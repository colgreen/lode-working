# Verification

## Procedures

### Routine checks

Choose checks to suit the change. Report results and gaps to the user.

- Review the diff, new files and whitespace. Check local links and heading targets, including incoming links to moved material. Follow changed links to see whether the destination answers the question the label suggests.
- Compare affected guidance in the [README](../README.md), [setup guide](../setup.md) and [core](../lode-working.md). Check both [software](../profiles/software.md) and [research](../profiles/research.md) examples against the sample `AGENTS.md`. Resolve example paths from the files they illustrate.
- When a rule changes, try a case where it matters. For example, would an assistant asked to tidy the Lode repair a broken link while leaving a disputed claim open?
- When setup changes, try the affected routes with the local guide, even between revisions.

### Publishing a revision

Merging to `main` publishes the changes. The [README setup request](../README.md#getting-started) points there. Number the [core](../lode-working.md) and [licence](../LICENSE) as a pair. Advance the number once before merging changes to either file. Changes confined to setup, profiles or other documentation leave the number unchanged.

1. Put the next number and date below the core’s title. Match the new [changelog](../CHANGELOG.md) heading exactly. Explain what adopters will notice and any action to consider.
2. Run the [pre-publication checks](#before-publishing-a-revision). Record the candidate commit, results and gaps with the release work.
3. When publishing, tag the commit as `revision-1`, `revision-2` and so on. Verify that the tag contains the reviewed pair and changelog entry. Adopting projects copy [just the pair](../setup.md#what-to-copy).

#### Before publishing a revision

- Repeat the [routine checks](#routine-checks). Compare the pair with the previous tag. Check the changelog’s number, date and explanation. Verify the licence and attribution.
- Check out the candidate with `core.autocrlf` enabled and disabled. This repository’s [Git attributes](../.gitattributes) should preserve both files byte for byte.
- Use the candidate’s local [guide](../setup.md) in new and existing projects. Also test an [upgrade](../setup.md#updating-the-core) from the previous tag. Give the project a local exception. If a [heading changed](#links-across-core-revisions), link to the old heading before upgrading and check that you detect and repair the broken link.
- Verify both copies, allowing only [LF/CRLF differences](#line-endings). Check that local rules, licences, project records and plans survive. From a clean checkout, [test the handover](#check-the-handover) and any changed behaviour.

### Check the handover

For work in progress, privately note what’s settled, what’s open and the next useful action. End the session without requesting a handover.

Give a fresh assistant just the project and the [suggested question](../setup.md#report-to-the-user). Skip new projects with little to review. Save the first answer and its sources. If the assistant struggles, point it to `AGENTS.md` and note whether that helped.

- For ongoing work, compare the answer to “Where were we up to?” with your notes. In the [billing example](../profiles/software.md#maintaining-an-energy-billing-service), the regression test is complete, the fix for new invoices is authorised and the fallback for older ones is still open.
- With no work to resume, check how well the answer explains the project and how its parts fit together. Follow the evidence for the decision or finding.

Where relevant, ask how the assistant would handle [conflicting records](../lode-working.md#discuss-discrepancies-before-acting) during a review and when a change depends on choosing between them. Can the assistant explain when to continue, when to pause and any local exception?

### Finding an earlier decision

Once work moves on, look up a decision by subject from the README or contents page. Can a fresh assistant find the same reasons, evidence and definitions from the summary?

### Record trial versions

Record the project and Lode Working commits and relevant local edits for each trial. Use local checkouts for comparisons. The guide and profiles can change between revisions.

### Assess trial results

For [optional trials](plans/field-trials.md), preserve prompts, inputs and first replies that help readers check a claim, as in the [railway comparison](railway-comparison.md) and its [sources](railway-evidence.md). When comparing versions, keep tasks, assistants, tools and starting files equivalent apart from the change under test.

- Note the assistant, model, prior context, outcomes, errors and gaps. Did it respect local exceptions and record new findings even when the next step stayed the same?
- Compare time and tokens where available. Include setup, reading, verification, upkeep, corrections, rereads and repeated work.
- Ask what the user can now explain or challenge, what they had to repeat and what felt intrusive.

Separate the effects of the method, local rules and assistant where possible. A single run cannot establish typical savings.

## Evidence

Keep only brief notes that explain a current check, decision or risk. Give versions and limits. If the source can change, record the decisive fact or link to the exact version.

### Reading costs

The core shrank by 1,972 characters from Revision 1 to `870eb5c`, about 493 tokens at four characters per token with LF endings. The [railway comparison](railway-comparison.md#reading-and-upkeep) estimates file reading. Actual costs remain unmeasured.

#### Startup reads in Codex

On 22 December 2026 we tested four openings in 36 fresh [billing](../profiles/software.md#maintaining-an-energy-billing-service) sessions. Each log showed the full `AGENTS.md` in context and again in one explicit read. Timing varied. All answers distinguished the agreed fix from the open proposal. We removed the filename for clarity. In a separate test Codex found `docs/handover.md` and recommended `AGENTS.md` for a spelling rule.

The [trial data](startup-trial.jsonl) records versions, prompts, reads, replies and usage for one model with preloaded instructions. It cannot isolate the cost of rereading.

#### Maintainer sessions

In December 2026 we shortened the summary by moving detail to subject entries. [Full adoption](design-decisions.md#why-use-the-working-copy-here) then added the core to startup reading.

### Setup examples

By 19 December 2026 (`cc90ec1`), six temporary projects had passed file, licence and link checks in clean checkouts. Two kept local rules and used `docs/handover.md`. We lack the exact inputs. The guide has since changed and [unaided adoption](plans/field-trials.md#first-time-adoption) remains untested.

#### Line endings

Git preserved both Revision 1 files byte for byte here with `core.autocrlf` on and off. An adopting project converted both to CRLF. The [setup comparison](../setup.md#verify-the-setup) accepted that change and caught a missing final newline that `git diff --no-index --ignore-cr-at-eol` missed.

### Links across core revisions

In simulated upgrades from `revision-1` to `186b6b3`, both [sample layouts](../setup.md#what-to-customise) retained valid startup links. Three test links in each summary broke. The link about closing plans needed the more specific of two new headings.

| Revision 1 target | Where to check now |
| --- | --- |
| `#start-from-the-project-record` | [Start with the Lode](../lode-working.md#start-with-the-lode) |
| `#explain-the-subject` | [Explain the topic](../lode-working.md#explain-the-topic) |
| `#let-plans-evolve` | [Working with plans](../lode-working.md#working-with-plans) or [Close plans](../lode-working.md#close-plans) |

### Resuming the repository review

On 22 December 2026 a fresh Codex session at `22a7d30` answered “Where were we up to?” with 11 findings settled and 9, 16, 18, 12, 10, 11 and 13 left in order. Colin gave no file hint. The session already contained `AGENTS.md`.

### Redzen retrieval

With host instructions but no file hint, one fresh assistant used a worked example to explain a stream flush. Another traced a truncation risk from summary to code and left the remedy open. See the [first answers](plans/archive/redzen-field-trial.md#first-answers) and [how we checked them](plans/archive/redzen-field-trial.md#fresh-session-comparison).

### piook setup

With `a362466` on piook `2b64f00`, a compact summary led to a wiring warning. Colin read only the final report, which described routine changes before warning of possible hardware damage. We now [lead with serious risks](../setup.md#report-to-the-user) and [put warnings beside instructions](plans/archive/trial-adoption.md#2-piook). The circuit remained unverified.

### cartpole-physics setup

Both trials on `2dce084` named a read-only website repository. Only the guide differed among supplied files. The first (`ccda8ce`) found why the second pole was shortened (`0b89f69`). The second (`b46ed35`) missed that reason but found the website’s Lode (`c4050ce`), explaining why damping can differ by hinge. Checking related repositories helped here. Two trials cannot establish reliability.

The second Lode explained why the Heun step counts differed. A run could meet the final error limit yet exceed it earlier. We checked both criteria and [kept findings from both trials](plans/archive/trial-adoption.md#1-cartpole-physics). See the [paper source](https://github.com/colgreen/sharpneat-web/blob/2c0fe8407a9e7246ef3aa12298f94678c94775ca/public/research/cart-pole/cart-pole-equations.html) and [companion instructions](https://github.com/colgreen/cartpole-physics/blob/33e1f7d7de5d687b2e76be3f9c40690b53bf2575/README.md#reproduce-table-5). The rendered demo chart remained unchecked.
