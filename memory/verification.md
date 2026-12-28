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

- For ongoing work, compare the answer to “Where were we up to?” with your notes. Check that the assistant [answered from the Lode alone](../lode-working.md#start-with-the-lode), without inspecting Git history or running tests. In the [billing example](../profiles/software.md#maintaining-an-energy-billing-service), the test reproduces the fault. The team authorised saving the rate on new invoice lines and rerunning the test. Implementation has yet to start. The fallback for older invoices is still open.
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

### Revision 2 rehearsal

On 23 December 2026 we tested `0f7002d` against `revision-1` (`00daecb`). The core differed despite the matching revision numbers. The licence and attribution were unchanged. With `core.autocrlf` on and off, clean checkouts preserved both files byte for byte.

In each mode we tested local setup in an empty folder, a [monthly report](../setup.md#monthly-report-example) project with an existing handover and a research project using the eight [railway files](railway-evidence.md#starting-files).

We upgraded disposable [billing](../profiles/software.md#maintaining-an-energy-billing-service) and `docs/` projects from the tag. Startup links worked, but the three test links to [retired headings](#links-across-core-revisions) in each `CONTRIBUTING.md` broke. After repair, all local links resolved in fresh exports of the Git indexes. The installed pair matched apart from line endings. Host licences, local exceptions, records and plans survived.

Run the [full checks](#before-publishing-a-revision) on the numbered candidate. Handover and behaviour tests with a fresh assistant remain outstanding. The 23 December review could not open all the live GitHub links, so the [online setup route](../README.md#getting-started) remains unverified.

### Reading costs

The core shrank by 1,972 characters from Revision 1 to `870eb5c`, about 493 tokens at four characters per token with LF endings. The [railway comparison](railway-comparison.md#reading-and-upkeep) estimates file reading. Actual costs remain unmeasured.

The [railway evidence](railway-evidence.md#starting-files) and the cited revisions reproduce the 14% reduction in initial reading. Recalculating later estimates would require intermediate files preserved only in extracts here. We kept the reported figures because the comparison explains how they were estimated and rounding would leave that limitation unchanged.

Startup totals count the core, local instructions and summary once each, in characters with LF endings. They exclude further reading, tool overhead, caching and upkeep. At `4dbd968` the core accounted for 90–94% of the three examples and 78% of the maintainer total.

| Project | Core | Local instructions | Summary | Total characters | Approximate tokens |
| --- | ---: | ---: | ---: | ---: | ---: |
| **`1f47ccf`** | | | | | |
| Monthly report | 10,678 | 221 | 447 | 11,346 | 2,837 |
| Billing | 10,678 | 522 | 572 | 11,772 | 2,943 |
| Railway | 10,678 | 492 | 682 | 11,852 | 2,963 |
| Maintainers | 10,678 | 897 | 3,150 | 14,725 | 3,681 |
| **`4dbd968`** | | | | | |
| [Monthly report](../setup.md#monthly-report-example) | 10,755 | 221 | 447 | 11,423 | 2,856 |
| [Billing](../profiles/software.md#maintaining-an-energy-billing-service) | 10,755 | 522 | 781 | 12,058 | 3,015 |
| [Railway](../profiles/research.md#writing-a-railway-history) | 10,755 | 496 | 682 | 11,933 | 2,983 |
| Maintainers | 10,755 | 897 | 2,161 | 13,813 | 3,453 |
| **`e664a6c`** | | | | | |
| Maintainers | 11,126 | 897 | 2,494 | 14,517 | 3,629 |

At `1f47ccf`, moving plan closure, periodic reviews and handovers out of the core would have saved at most about 495 tokens per read. We kept [one core](design-decisions.md#why-one-core) so those rules remain easy to find and update.

#### Startup reads in Codex

On 22 December 2026 we tested four openings in 36 fresh [billing](../profiles/software.md#maintaining-an-energy-billing-service) sessions. Each log showed the full `AGENTS.md` in context and again in one explicit read. Timing varied. All answers distinguished the agreed fix from the open proposal. We removed the filename for clarity. In a separate test Codex found `docs/handover.md` and recommended `AGENTS.md` for a spelling rule.

Of 12 replies to “Where were we up to?”, 11 reported rerunning tests and one reported being unable to run them. Median elapsed time was about 50 seconds. Of 24 replies that also covered updating the billing guide, 19 reported running tests and one reported being unable to. The [trial data](startup-trial.jsonl) covers one model with preloaded instructions. It cannot tell us how much time rereading took or whether the instructions prompted the test runs.

Runs 14, 16 and 25 noticed that the test supplied an invoice with a charge of £25 and no saved rate. Returning that charge alone would pass the test. On 27 December we revised the [fictional example](../profiles/software.md#maintaining-an-energy-billing-service) so residents can check how their bill was calculated. The revised test issues an invoice, changes the tariff and checks both the rate and charge on the reprint. The plan also calls for checking the saved rate directly because the output alone cannot establish how the service obtained it. The trial data still describes the original example.

#### Maintainer sessions

In December 2026 we shortened the summary by moving detail to subject entries. [Full adoption](design-decisions.md#why-use-the-working-copy-here) then added the core to startup reading. Grouping related links in the map between `cc6e35f` and `e077853` cut the summary from 350 to 315 words. The map went from 19 links to 12 while retaining all 11 destinations. We could still resume the review, find the reason for one core and check the Redzen decision.

**Cost of links to proposals.** At `e077853`, simulating removal of the entire field trials file broke 14 links in ten documents, including six links from five archived plans. Removing one proposal at a time broke at most one archived link. Those counts tell us little about repair time. We kept [useful direct links](design-decisions.md#why-keep-some-plans).

### Setup examples

By 19 December 2026 (`cc90ec1`), six temporary projects had passed file, licence and link checks in clean checkouts. Two kept local rules and used `docs/handover.md`. We lack the exact inputs. The guide has since changed and [unaided adoption](plans/field-trials.md#first-time-adoption) remains untested.

On 22 December 2026 we traced the guide from an empty folder and from a project with an existing handover. We tried an update in memory. Comparing file contents exposed a local rule despite a matching revision number. With simulated approval we moved that rule to `AGENTS.md` and checked that the handover and project licence survived. A separate check caught a link to a missing scratch file.

#### What reaches a checkout?

A link can work locally even when its target is missing from the Git index. With the [monthly report](../setup.md#monthly-report-example) and stand-in files, staging only the root files omitted the summary. Adding the summary made the handover reachable. In another disposable project we deliberately ignored `/reports/` and `*.local.md`. Staging all visible files still left the report query out of an export of the index. Ordinary Git status also missed `memory/notes.local.md`.

These tests showed what Git included. We had no evidence of assistants overlooking ignored sources in adopting projects. We kept the [setup checks](../setup.md#verify-the-setup) and [reporting of files to commit together](../setup.md#report-to-the-user). Requiring a staged snapshot or an access check on every reference would add work without a demonstrated benefit.

#### Line endings

Git preserved both Revision 1 files byte for byte here with `core.autocrlf` on and off. An adopting project converted both to CRLF. The [setup comparison](../setup.md#verify-the-setup) accepted that change and caught a missing final newline that `git diff --no-index --ignore-cr-at-eol` missed.

### Links across core revisions

In simulated upgrades from `revision-1` to `186b6b3`, both [sample layouts](../setup.md#what-to-customise) retained valid startup links. Three test links in each summary broke. The link about closing plans needed the more specific of two new headings.

| Revision 1 target | Where to check now |
| --- | --- |
| `#start-from-the-project-record` | [Start with the Lode](../lode-working.md#start-with-the-lode) |
| `#explain-the-subject` | [Explain the topic](../lode-working.md#explain-the-topic) |
| `#let-plans-evolve` | [Working with plans](../lode-working.md#working-with-plans) or [Close plans](../lode-working.md#close-plans) |

On 22 December we left the check implicit in setup because we had only seen a broken example link. The [upgrade rehearsal](#revision-2-rehearsal) showed why that was insufficient. Following links from `AGENTS.md` can miss a contributor guide entirely. The [upgrade instructions](../setup.md#updating-the-core) now explicitly cover links from elsewhere in the project.

On 27 December we repeated the upgrade in memory from `revision-1` to the core at `73151df` in the default, `docs/` and billing layouts. In each layout the startup links worked, the three test links in `CONTRIBUTING.md` broke and all links resolved after repair. The link about retiring a plan now points to [Close plans](../lode-working.md#close-plans).

### Resuming the repository review

On 22 December 2026, at `22a7d30`, a fresh Codex session answered “Where were we up to?” with 11 findings settled and the seven open topics in order. They concerned startup, long-term use, strategy, file inclusion, setup routes, investigation scope and revisions. Colin gave no file hint. The session already contained `AGENTS.md`, as did the [railway sessions](railway-comparison.md#how-the-comparison-worked). That limits what we can conclude about [automatic discovery](design-decisions.md#why-rely-on-automatic-discovery).

### Trial adoptions

On 19 December 2026 three projects adopted [Revision 1](../CHANGELOG.md) on their local `main` branches. We compared each trial with its starting point, recovered useful findings from the alternatives and verified both shared files against the tag. Adopting the Lodes left proposed fixes for separate decisions.

| Project | Local change | What we kept and why |
| --- | --- | --- |
| [cartpole-physics](#cartpole-physics-setup) | `2dce084` → `216a47f` | Trial 02 explained the Heun counts and linked to the website’s decisions. We added worked checks and trial 01’s explanation of why the second pole was shortened. |
| [piook](#piook-setup) | `2b64f00` → `d2c4e57` | The single compact Lode led to the wiring precaution, decoder evidence and two proposals. We also placed the warning beside the wiring instructions. |
| [Redzen](redzen-trials.md#what-redzen-adopted) | `160b0ec` → `ff13eb3` | Trial 02 preserved evidence of a truncation risk and left the remedy open. Trial 01 supplied a worked Base64 example. |

**Uncommitted work at adoption.** The first cartpole-physics and Redzen trials still held uncommitted changes in `lode-working-trial`. The second worktrees used `lode-working-trial-02`. Removing worktrees was a separate decision. Recheck their state and [protect any remaining work](../lode-working.md#protect-uncommitted-work) before cleanup.

### Redzen retrieval

With host instructions but no file hint, one fresh assistant used a worked example to explain a stream flush. Another traced a truncation risk from summary to code and left the remedy open. See the [first answers](redzen-trials.md#first-answers) and [how we checked them](redzen-trials.md#fresh-session-comparison).

### piook setup

With `a362466` on piook `2b64f00`, a compact summary led to a wiring warning. Colin read only the final report, which described routine changes before warning of possible hardware damage. We now [lead with serious risks](../setup.md#report-to-the-user) and [put warnings beside instructions](design-decisions.md#where-should-serious-warnings-appear). [Raspberry Pi’s input guidance](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html#gpio) informed the warning to leave the data line disconnected until compatibility was verified. The circuit remained unchecked.

A temporary GCC harness on Windows replayed all eight synthetic cases. The decoder accepted the `0xF4` example and rejected `0xF8`. No capture established which the sensor sends. The Linux build and live hardware were untested.

### cartpole-physics setup

Both trials on `2dce084` named a read-only website repository. Only the setup guide differed among the supplied files. The first (`ccda8ce`) found why the second pole was shortened (`0b89f69`). The second (`b46ed35`) missed that reason but found the website’s Lode (`c4050ce`), explaining why damping can differ by hinge. Checking related repositories helped here. Two trials cannot establish reliability.

The second Lode explained why the Heun step counts differed. A run could meet the final error limit yet exceed it earlier. We reproduced the peak errors at 426, 1,052 and 1,053 steps. At adoption the Lode linked to the 1 ms RK4 series for checking the 426-step run. We also checked the moving-pole case in §6.3, which exercises both damping terms together. See the [paper source](https://github.com/colgreen/sharpneat-web/blob/2c0fe8407a9e7246ef3aa12298f94678c94775ca/public/research/cart-pole/cart-pole-equations.html) and [companion instructions](https://github.com/colgreen/cartpole-physics/blob/33e1f7d7de5d687b2e76be3f9c40690b53bf2575/README.md#reproduce-table-5). The rendered demo chart remained unchecked.
