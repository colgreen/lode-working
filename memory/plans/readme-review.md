# README review · 21 December 2026

**README adopted · 21 December 2026.** The [revised README](../../README.md) is in place. The [checks with new readers](#checks-with-new-readers) and the [question about recording long-term direction in the core](#evidence-and-limits) remain open.

## Second review

**What would a capable assistant do differently because it had read the Lode?** The first draft explained how to preserve knowledge. A reader who trusts an assistant to inspect code and Git history could still wonder why that matters for the next change.

We kept the early setup link and used the [agreed purpose of the README](../design-decisions.md#repository-documents-and-audiences) to decide which details belong in the setup guide.

### 1. Introduce the method through its use

**Adopted.** The previous opening described documentation. Readers had to reach [How it works in practice](../../README.md#how-it-works-in-practice) to learn that the assistant consults and updates it. The [new opening](../../README.md) introduces both activities up front.

The initial proposal was to bring both actions into the opening.

> Lode Working is a way to build and maintain project knowledge with an AI assistant. As you work, the assistant consults and updates a shared record of how the project works, where you want it to go and why.
>
> This record is the **Lode**. You can check a decision yourself, bring a colleague up to speed or give a fresh assistant context for the next change.

The opening defines Lode Working and the Lode, credits Lode Coding and mentions research and writing briefly. The [railway history example](../../profiles/research.md#writing-a-railway-history) stays in the research profile.

### 2. Ask for a new feature

**Adopted.** In the earlier dialogue the user already suggested retiring the old importer. A careful assistant might check the import log anyway. Asking for a new feature shows why the project’s direction matters.

Two projects could have identical importers. One promises continued support for both formats. The other is moving every shop to version 2. In the [revised example](../../README.md#how-it-works-in-practice), the assistant uses that migration decision to question which versions need the new field.

### 3. Give the sceptical reader a fair test

**Adopted.** The [suitability section](../../README.md#would-lode-working-help-your-project) opens with what an assistant can learn from the project and the cost of reconstructing that understanding. The design pattern example illustrates why the project’s current state may reveal little about its intended direction.

- **Effort.** Code, tests and Git history can answer many questions. Repeating the search costs time and tokens. A short summary and links by topic let the assistant find the relevant evidence and check it.
- **Loss.** An investigation can be repeated. The reason for rejecting an approach may have been discussed only in a conversation nobody kept. Initial setup can expose the gap. It cannot reliably recover missing intent.
- **Direction.** A series of sensible local changes can prolong a design the team intends to retire. Agreed priorities give people and assistants a reason to question a familiar pattern.

We focused on active projects, where each investigation can inform later work. The README describes the value of investigating an established project with little documentation and recognises that setup can outweigh the benefit for a one-off task.

### 4. Show what the user can correct

**Adopted.** The user supplies a fact missing from the import logs. North Street’s migration has been postponed by six months. Recording why the team extended version 1 makes it clear to future readers that the retirement decision still stands.

### 5. Make setup demonstrate the benefit

**Adopted.** [Getting started](../../README.md#getting-started) covers existing repositories and empty folders. The copyable request follows the prerequisites. Users can supply context the assistant might miss and specify which records to keep.

[What to expect](../../README.md#what-to-expect) explains what changes in the repository and how future sessions work. We removed the suggested first question because it made ordinary use sound as though it required a special prompt. The [setup guide](../../setup.md#check-the-handover) covers verification.

[About this repository](../../README.md#about-this-repository) links to the maintainer Lode and design decisions. We kept this brief because the amount of review and trial material here could give a misleading impression of routine upkeep.

### Evidence and limits

One [cartpole investigation](../verification.md#cartpole-physics-setup) found a design reason in Git that another initially missed. In [Redzen](../verification.md#redzen-retrieval) a fresh assistant followed a summary warning to evidence and an open decision. Neither trial measured net token savings.

At `870eb5c` the [core](../../lode-working.md#start-with-the-lode) alone costs about 2,665 tokens per full read by the [repository estimate](../verification.md#reading-costs). Explain how selective reading can save tokens. Keep numbers out of the README. Use the [existing comparison](redzen-field-trial.md#review-points) to test repeated tasks. Include the initial reading, setup, verification and upkeep costs on each side.

**Separate core question.** The [summary guidance](../../lode-working.md#organise-the-lode-as-it-grows) covers purpose, current state and resumption. [Topic guidance](../../lode-working.md#explain-the-topic) covers decisions, reasons and constraints. Consider explicitly preserving agreed long-term direction where it affects future choices. The README can describe what people can record without promising an assistant will infer their strategy.

### Checks with new readers

Can a newcomer explain why the same feature request might lead to two different changes, what still needs checking and who decides? Ask a non-software reader for an equivalent example. Follow the setup shortcut separately and check that the user can tell what will change in their repository. These checks remain open.

## First review

These notes describe the original README at `870eb5c`. The [second review](#second-review) records which proposals we adopted.

Keep the North Street example and the candid advice about when to skip Lode Working. The page reads well paragraph by paragraph. The problem is how much of the method readers have to learn before they know what they need to try it.

I’d aim for **650–750 words**, down from about 1,180. A trial edit came to about 620 words. I’d give the example and the adoption choices a little more room.

| Section | Words now | Suggested treatment |
| --- | ---: | --- |
| Opening | 251 | Introduce the files, show one decision and offer a shortcut to setup. |
| Would Lode Working help your project? | 301 | Keep the decision test, the cost and the reasons to pass. |
| How it works in practice | 277 | Show how the assistant and user work together. Link to the details. |
| Start a project | 317 | Put prerequisites and user choices beside the request. End with a way to check the result. |
| Maintenance and licence | 36 | Keep both. They take little space. |

Counts include headings, table text and the request, excluding Markdown syntax and link destinations. The first mention of Git comes after 837 words and the request after 876.

### A. Show what changes in the next session

**High priority.** The opening explains what gets recorded. Only at the end of [the section on suitability](../../README.md#would-lode-working-help-your-project) do we learn that the assistant keeps the record current without prompting. That matters to anyone wondering who will maintain yet another set of documents.

I’d bring that responsibility forward and explain how the method works. Readers should be able to tell which files guide the assistant and where the “memory” lives.

> Lode Working gives your AI assistant a standing instruction to record what you learn, what you decide and why. That record is the **Lode**. It lives in your Git repository, usually as Markdown files. You can check the evidence yourself or ask a new assistant to pick up the work.

Give the example two voices around the existing quoted entry. This shows the assistant using the record to challenge a decision.

- **User** — “North Street has sent its first version 2 file. Can we retire the old importer?”
- **Assistant** — “The checklist says ‘File received’. Did it import successfully? Let’s check the log before removing the importer.”

Keep the Lode Coding credit and one non-software example. I’d choose the author tracing a disputed claim because readers can follow it into the [railway example](../../profiles/research.md#writing-a-railway-history). Drop the doorway example.

### B. Give readers a direct route to setup

**High priority.** Someone ready to start has to scan past three sections. Moving setup to the top would put instructions ahead of the reason to care. Add a **Start a project** link after the opening paragraph. Keep one copyable request in its [setup section](../../README.md#getting-started).

Readers arriving there need to know where to start the assistant, that it needs to read the guide and edit local files, and that it can initialise Git in an empty folder. Keep the distinction between `main` and a local checkout. Leave other setup routes to the [guide](../../setup.md) and [finding 10](review-2026-12-20-practice.md#10-choosing-a-setup-route).

### C. Put the user's choices beside the request

**High priority.** The page explains what happens to closed plans before introducing plans. Someone taking the shortcut would miss the explanation entirely. I’d move a shorter version of the two paragraphs on existing records and deletion to just before the request.

> You choose which existing records the assistant maintains and which it only consults. It can reorganise or remove Lode material. By default, it preserves useful findings, archives closed plans that still help explain the work and deletes the rest. You can set exceptions in `AGENTS.md`, such as “Archive every completed plan.”

Keep “Pick a decision you might have to revisit” as the test of fit. Explain the effort of reviewing changes and when a one-off task or good existing records make adoption unnecessary. Describe the benefit of investigating an established project once, under setup.

### D. Let the example carry more of the explanation

**Medium priority.** The [practical section](../../README.md#how-it-works-in-practice) highlights four new terms in its first two paragraphs. Cutting it altogether would lose the user’s role. Use North Street to explain cognitive ownership. The assistant raises concerns in time for you to act, and you can explain and take responsibility for the final decision. If records disagree, it [pauses work that depends on resolving the conflict](../../lode-working.md#discuss-discrepancies-before-acting) unless you delegate the choice.

Show that a small project can start with [a single summary](../../setup.md#build-the-initial-lode). Keep a sentence on plans and handovers. Leave the map, terminology, splitting files and periodic reviews to the guide and core.

### E. Finish with a useful first question

**Medium priority.** The setup section has 12 links but no quick way to tell whether setup worked. Return to the decision test.

> In a fresh session, name a past decision and ask “Why did we decide that? Where can I check?” Follow the evidence. If the assistant missed the project instructions, point it to `AGENTS.md` and try again.

For a new project, ask what the project is for and what, if anything, has been agreed. Treat a missing rationale as a possible gap in the records. Link to [checking the handover](../../setup.md#check-the-handover).

Keep one sentence explaining that the project’s `AGENTS.md` points to the local instructions and summary. Keep the report, serious warnings, user control over follow-up and the default to leave changes uncommitted. Explain that sharing requires including new files in a commit.

Replace the profile table and copying details with links to [local rules and profiles](../../setup.md#what-to-customise), the [core and licence](../../setup.md#what-to-copy) and [updates](../../setup.md#updating-the-core). Keep a route to this repository’s [own Lode](../summary.md) so readers can inspect a real example.

### Check the revision

Use the [first-session exercise](review-2026-12-20-practice.md#9-the-first-session) and [sharing check](review-2026-12-20-practice.md#12-sharing-the-result). Ask a newcomer to explain what the assistant maintains, why North Street still needs checking and what happens to a closed plan. Try the setup shortcut separately. Check that the same decisions are visible there. Preserve the existing section links or update incoming references.
