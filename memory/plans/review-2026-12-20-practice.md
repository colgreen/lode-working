# Adoption and maintenance review · 20 December 2026

**Proposed · Findings 9–16.** See the [review and discussion order](review-2026-12-20.md#discussion-order) for priorities, scope and status. The main adoption risk is a setup that looks complete in one workspace but fails to guide the next assistant. I recommend testing an ordinary first question from the intended checkout.

## 9. The first session

The [README](../../README.md) gives a useful test of whether to adopt. The example request comes after roughly 800 words, a long route for someone ready to start. The [startup description](../../README.md#how-it-works-in-practice) assumes the assistant reads the project instructions and follows the links. The copied core cannot cause an assistant to discover `AGENTS.md`. The first [handover question](../../setup.md#check-the-handover) tests project understanding unaided, but the question about resuming work names that file. It can miss a failure to discover the instructions.

**Options.** Moving all the instructions up front would hide the useful discussion of effort and suitability. **I recommend** an early jump to [Start a project](../../README.md#start-a-project). Beside the request, explain that the assistant needs to read the guide and local files, follow linked instructions and edit the project. Give a plain fallback for assistants that need directing to `AGENTS.md`. Link the first-session check from there.

**Check.** Ask “Where were we up to?” first, as [already planned for Redzen](redzen-field-trial.md#resuming-and-retrieving-earlier-work). If needed, name the file on the second attempt. A good second answer then points to a discovery problem. Failure on both attempts warrants inspecting the links and content.

## 10. Choosing a setup route

The [sample request](../../README.md#start-a-project) works best with a recognisable Git project. In an empty directory it gives no purpose for the [new README and summary](../../setup.md#new-repository). A writer with an existing folder of chapters outside Git fits neither stated starting point. An interrupted installation with the shared files but no useful summary could be mistaken for an [update](../../setup.md#updating-the-core), which preserves the existing Lode. The symptoms differ, but each route assumes facts the guide has yet to establish.

**Options.** More recipes for each layout would lengthen setup. **I recommend** a short check before choosing the route. Establish the intended project root, whether Git already covers the work and whether a usable Lode exists. In a blank project, ask for the purpose if it is unknown. For an existing folder outside Git, establish which files belong together before initialising a repository. For incomplete setup, compare and preserve existing material and finish only the missing steps.

**Check.** Try the request in an empty folder, beside an existing manuscript and after copying only the pair. There should be no invented project, accidental inclusion of unrelated material or needless replacement of a working file.

## 11. The cost of initial investigation

[Build the initial Lode](../../setup.md#build-the-initial-lode) says to read the available documentation and explain each main area. The permission to judge depth comes later. In an established project with years of records, the open-ended reading can dominate adoption. Another assistant may sample a few files and present its findings as a complete account. [Redzen](redzen-field-trial.md#second-setup) went from roughly 2,600 to 4,800 words outside plans. Both setups produced useful answers. The [cartpole comparison](../verification.md#cartpole-physics-setup) shows how even a substantial second investigation missed reasoning found in the first.

**Options.** A compulsory planning round would add friction for small projects. **I recommend** replacing the open-ended reading instruction with a stopping test. Can a reader explain how the main parts fit together and check one important claim independently? Once the answer is yes, restrict further work to significant gaps and areas where mistakes would be costly. Link to good explanations already available. If that still implies a large investigation, offer a narrower scope. Say which areas were sampled or left unchecked in the existing report and record material limits beside affected claims.

**Check.** In a well-documented repository, the user should be able to identify the extra understanding obtained, the source checked and the limits of coverage without reviewing a second manual.

## 12. Sharing the result

[Finish setup](../../setup.md#finish-setup) correctly allows untracked files and leaves committing to the user. [Scratch guidance](../../setup.md#scratch-space) asks for a check from a clean checkout. A newcomer can conflate a fresh session in the same directory with a fresh copy of the project. The former can see work that will be absent from the latter. This also affects daily work when a change to a tracked summary refers to a new untracked entry.

**Observed.** In a disposable Git repository I used the sample startup instructions and monthly summary with placeholder query and test files. All five links worked locally. With setup unstaged, the tree recorded from the index was identical to the starting tree. Selecting the changed root files left both README and agent links pointing to an absent `memory/summary.md`. Selecting the summary as well completed the tree. This tested file inclusion only.

**Options.** Automatic staging would still leave a gap before sharing and could disturb the user's choices. **I recommend** retaining the default. Explain that the setup remains local until the user includes the files in a commit and shares it. Identify new files to review together in the report. Check the selected or committed snapshot when available and state which one was tested. A setup-only request still ends with the report.

**Check.** Someone following the report can tell which checkout will work now and what must be included to give a colleague the same starting point.

## 13. Identifying an installation

The [changelog](../../CHANGELOG.md) identifies the core and licence as a pair. The [release policy](../summary.md#publishing-a-revision) deliberately allows the guide and profiles to evolve independently. Between `ccda8ce` and `b46ed35` only the guide changed among the five trial files. The [second cartpole setup](../verification.md#cartpole-physics-setup) discovered a related Lode the first missed. A pair alone cannot explain which adoption steps were taken.

There is a second ambiguity for testers. At `71eba83` the shorter core still says Revision 1 pending publication. Following the README's literal `main` request would select a different guide and core given the branch positions reviewed. This is consistent with the release policy. It can invalidate a comparison.

**Options.** Versioning every file independently adds little. **I recommend** keeping pair numbering and using the README's local checkout route for candidate tests. Record the checkout commit with the trial, as the earlier trials did. When [updating](../../setup.md#updating-the-core), check for local rules that override the changed behaviour as well as comparing the two files. Preserve deliberate exceptions.

**Check.** A tester can name the exact guide and pair used. An adopter with a local commit policy can explain which behaviour will apply after an update.

## 14. Maintaining this repository

The [maintainer instructions](../../AGENTS.md) direct agents editing the repository to the [summary](../summary.md) and identify the canonical file for adopters. They never say which of its working practices govern maintenance here. They require consistent examples, but an editor could meet that requirement without recording why an adoption rule changed. A session answering a question without editing gets even less direction. The [routine checks](../verification.md#routine-checks) are findable via the map, but the maintainer must recognise when to use them.

**Options.** Copying the [adopter opening](../../setup.md#new-repository) verbatim would import “leave this file unchanged” into the project that edits it. Following the entire draft would let a change under review alter the next editor's instructions. It would also add about 2,811 tokens for sessions that otherwise have no need to read it. **I recommend** a short, deliberate local choice. Use the summary for project work, maintain decisions and current plans as the work proceeds, and point to the checks for affected guidance. Treat the canonical text as the product under review. If the intention is to exercise the full method here, specify the applicable version and the editing exception instead.

**Check.** Starting from the maintainer instructions alone, an agent can say what it must maintain after changing a setup rule, where to verify the examples and why it may edit the shared source.

## 15. Finding the next decision

The [current focus](../summary.md#plans) points to the shorter core and reading estimates. The summary's method review link under Plans goes to a [current position](../lode-method-review-plan.md#current-position) describing past results. The actual comparison instructions are under [Later checks](../lode-method-review-plan.md#later-checks). The [Redzen plan](redzen-field-trial.md#current-position) says the design discussion has yet to start, while the [parent](../lode-method-review-plan.md#field-trial) makes it conditional on Colin's interest. A returning reader must reconstruct which work can proceed. All the links involved resolve.

The method and Redzen plans occupy 16,494 and 18,246 bytes respectively in Git. About 13,360 characters precede the method's field trial. Loading that much to locate the next exercise would already cost more than reading the whole core. The [design decisions](../design-decisions.md) also span 22 bold questions with no individual heading targets. The handover link in [the method review](../lode-method-review-plan.md#5-what-survives-when-a-plan-closes) lands at the top of the file. The answer is question 21.

**Options.** Splitting every file over the [16 KB guideline](../../lode-working.md#organise-the-lode-as-it-grows) would leave the same navigation problem. **I recommend** first pointing each active summary item to the live decision or next check. Keep its details in one plan. Make the conditional status clear. Give frequently cited reasons a few descriptive headings. As work closes, keep the findings in [verification](../verification.md) and link to the original answers as evidence. Retire duplicated instructions for completed exercises. Judge splits by whether a question leads directly to the relevant passage. The byte target adds little to that test.

**Check.** From the summary, find the next comparison and what is awaiting a decision without reading past trial transcripts. From the map, find the reason to keep handover details with the work after the plan closes.

## 16. Testing the method over time

[Two fresh Redzen sessions](redzen-field-trial.md#fresh-session-comparison) gave useful answers. Each read a different Lode, chose a different finding and had host maintainer instructions in context. Both used versions predating Revision 1. The [setup checks](../verification.md#setup-examples) establish useful properties of copies and links. Neither exercise establishes whether routine work improves the Lode unaided, whether a user can challenge a later decision, or whether the shortened instructions save effort overall. It would be easy to optimise the one thing we can already count.

**Options.** Waiting for the Redzen design discussion makes the test depend on a separate project decision. **I recommend** bringing forward the [existing railway exercise](../lode-method-review-plan.md#later-checks). It covers first adoption and non-software work. Keep the Redzen opportunity open.

1. Start one newcomer at the README. Observe the first difficulty without teaching the route in advance.
2. For the wording comparison, give fresh sessions equivalent starting files with the published and draft cores respectively. Keep the assistant, tools and requests comparable. Supply the notice, change subject and end without requesting a handover. Keep expected answers outside the project.
3. Ask a new reader to explain the dates by subject, then ask a fresh assistant about a misleading caption. Look for the source trail, unprompted upkeep, an appropriate pause and the effect of a subsequent decision. Ask the user what they can now explain and what they had to correct.
4. Compare first answers, missed work, user interventions and material read or rewritten. If the question is whether adoption pays at all, use the [existing comparison with ordinary documentation](redzen-field-trial.md#review-points) separately.

**Proposed test of success.** Prefer the shorter wording if the important behaviour survives without shifting work onto the user. Investigate concrete failures before adding rules. A single run can reveal a failure or a promising example. It cannot establish typical savings.
