# Design decisions

**Who decides whether to adopt Lode Working?** The user needs to weigh the benefit against the upkeep before asking an assistant to set it up. The [README](../README.md#would-lode-working-help-your-project) explains why preserving decisions and project direction helps on continuing projects and when the effort may outweigh the benefit. A completed plan may still be a team’s record of approval. We flag possible deletions in [Getting started](../README.md#getting-started) and explain the defaults during [setup](../setup.md#existing-repository) so users can decide what belongs in the Lode and which plans to keep. Local rules let them do this without adding an approval step for every project.

**Why one core?** Software and research projects share the same ways of resuming work and keeping knowledge current. Keeping these practices in one place avoids duplication. Profiles explain what to record and how to verify it in each domain.

Every session reads the core. The [setup guide](../setup.md#finish-setup) holds the steps used only during adoption. The exception allowing a draft plan during initial setup stays beside the [usual permission rule](../lode-working.md#working-with-plans) so the two instructions agree. Reviews, plan closure and handovers happen throughout a project. For now, their procedures are short enough to keep in the core. A separate file would add another step to installation and updates, and an assistant could miss a rule by overlooking a link.

**Why assume Git?** Keeping the work and the Lode in the same Git repository lets people review related changes together and recover earlier versions. The Lode still needs to explain decisions without requiring readers to search the commit history.

**Why point readers to the Lode from the README?** The Lode is part of the project. Anyone reading the source should be able to find the decisions and evidence behind it. [Both Redzen trials](plans/archive/trial-adoption.md#3-redzen) showed how a link that works in a checkout can break in a package. A link to the source repository or a plain path there keeps the summary discoverable in both places.

**Why a local copy?** Rewriting the shared instructions for each project risks losing or distorting important behaviour. An unchanged copy travels with the project and can be compared directly with a newer version. Project rules and explicit exceptions stay in `AGENTS.md` and survive [updates to the core](../setup.md#updating-the-core). If a difference might be deliberate, ask before replacing it. This works even when the original revision is unavailable.

**Why sequential revisions?** The Redzen trials used instructions that predated the default to leave changes uncommitted. Recognising that difference required comparing files. A number lets a reader identify the installed pair offline and find the relevant changes later. A date alone can be ambiguous when several revisions appear on the same day.

**Why spell out the licence scope?** In the cartpole-physics trial, `lode-working.LICENSE` was the only licence file at the repository root. Its [scope and attribution](../LICENSE) identify both projects of origin and clarify that adoption leaves the licensing of the host project and its accumulated knowledge unchanged.

**Why investigate during setup?** An existing project may contain years of useful knowledge even when no further work is planned. [Building the initial Lode](../setup.md#build-the-initial-lode) gives readers an immediate way to understand the project, see how its parts relate and check important claims. A new project can grow from what little is known at the outset.

**Who decides what sensitive information to keep?** The user does. Personal financial records may be the whole purpose of a project. A blanket exclusion or an assumption that the repository will eventually be public could defeat that purpose. The assistant should [raise concrete concerns](../lode-working.md#decide-what-to-keep) while the user can still act on them.

**Why Markdown by default?** People and assistants can read and edit it with ordinary text tools. Other formats can make particular information easier to use. For example, a large table may be easier to filter as a CSV file. [Link to it and explain it](../lode-working.md#explain-the-topic) so readers can find and interpret it without duplicating the data.

**Why familiar names?** People can move between projects and know where to look for the summary, map, terminology and plans. [Splitting them out individually](../setup.md#from-one-file-to-several) lets a small project start with one file. The assistant can organise subject matter around the work itself.

**Why keep the summary short?** Every session reads it. A few hundred words often give enough context to resume. The [map and headings](../lode-working.md#start-with-the-lode) let the assistant follow a question into the detail it needs. The user and assistant can judge when reading more is worth the tokens, for example to check a dependency before changing a rule.

**Why keep scratch space separate?** A fresh checkout must work without disposable files. [Project-level scratch space](../setup.md#scratch-space) keeps one-off scripts and rough notes outside the Lode so they can be discarded without weakening the safeguards for maintained entries.

**Why leave changes uncommitted?** The user should have the opportunity to review the work before it enters project history. Staging can help with review, so the assistant may stage its own changes while respecting the user’s existing selections. A request to commit or explicit delegation authorises a commit.

**Why protect uncommitted work?** Reviewing a deletion in Git can reveal the last committed version of a file while giving no hint that a newly added paragraph was lost. [The safeguard](../lode-working.md#protect-uncommitted-work) covers edits as well as whole files. An agent can still undo its own changes during a task when it can isolate them safely.

**When does a discrepancy require a pause?** We can describe a disagreement accurately while its resolution remains open. Tell the user what differs and why it matters, drawing attention to urgent findings promptly. [Pause work that depends on a choice](../lode-working.md#discuss-discrepancies-before-acting) so the user can reconsider the underlying decision. Respect explicit delegation and keep changes visible. A user can agree on the right outcome while still deciding whether to implement it. The [billing example](../profiles/software.md#maintaining-an-energy-billing-service) records both the decision and the request to proceed so the next assistant knows which work it can resume without asking again.

**Why suggest periodic reviews?** Routine upkeep can leave whole subjects untouched. An assistant that encounters outdated or duplicated guidance can explain what prompted a [wider review](../lode-working.md#review-the-lode-periodically) and suggest where to start. An old entry may still be the only record of why a decision was made.

Repository owners decide how to keep the Lode current when changes happen outside the assistant’s work. Rechecking every earlier finding would waste much of the effort the Lode saves. The assistant [checks dependencies and evidence as needed](../lode-working.md#start-with-the-lode), such as confirming the current API contract before changing a caller, and [records what it learns](../lode-working.md#revise-entries-as-you-learn).

**Who decides how to conduct a review?** The assistant maintains the Lode. The user decides how closely to participate. A user can delegate routine repairs and still want to weigh the evidence before retiring an old decision. The usual [collaboration and delegation rules](../lode-working.md#explore-consequential-choices-before-acting) cover both choices. Collecting non-urgent questions lets an unattended review continue without assuming authority to settle them.

**Why suggest a plan?** The need often emerges mid-conversation. A draft gives both collaborators something to refine and a way to resume later. The assistant normally [offers to write one](../lode-working.md#working-with-plans) when that benefit becomes apparent.

**Why stop after setup?** The [Redzen findings](plans/redzen-field-trial.md#first-setup) showed how adopting the method could turn into a series of decisions about existing problems. A user should be able to adopt it without taking on any of that work. Initial setup may leave proposals for later consideration. Even if the user discards them all, the Lode should still explain every significant finding.

**Why keep handover details with the work?** A session can cover several workstreams, and each can span many sessions. During this review the summary pointed to a discussion while the plan already pointed to the field trial. Keeping the detailed next step in the plan gives us one place to update it. The summary points there or holds the details itself for work without a plan. A [handover](../lode-working.md#handovers) checks that this is enough for the next person or agent.

**Why keep some plans?** The wider Lode records reasoning and results as we work, so most [plans](../lode-working.md#close-plans) are temporary. A plan can still explain how the parts of an undertaking fitted together. Keeping those accounts in `memory/plans/archive/` leaves current work easy to find. The [map](summary.md#map) gives readers a route back to them.

**Where should serious warnings appear?** The summary reaches an assistant starting a session. The README reaches people exploring the project. In [piook](plans/archive/trial-adoption.md#2-piook), a reader going straight to the wiring instructions could miss both. A [brief warning](../lode-working.md#keep-the-lode-current-as-you-work) where someone is about to act can reach that reader while keeping the full explanation and evidence in one place.

The core prompt draws on the original prompt's direct assignment of responsibility and its timing for updates. The non-coding extension preserves dated events when the history is part of the deliverable. [Original Lode Coding prompt](https://github.com/fjzeit/lode/blob/main/prompts/SystemPrompt.txt)

## Repository documents and audiences

| Document | Purpose | Primary audience |
| --- | --- | --- |
| [`README.md`](../README.md) | Introduce Lode Working, explain its benefits and limitations, and help readers decide whether to adopt it and how to get started. | Prospective and existing users |
| [`lode-working.md`](../lode-working.md) | Define the method and how to apply it throughout a project. | Agents in projects using Lode Working |
| [`setup.md`](../setup.md) | Explain how to introduce Lode Working into a project and update an existing installation. | Agents setting up or updating Lode Working |
| [`AGENTS.md`](../AGENTS.md) | Set the rules and conventions for maintaining this repository. | Agents maintaining Lode Working |
| [`memory/`](summary.md) | Preserve project knowledge, design decisions, their rationale, supporting evidence and ongoing plans. | People and agents maintaining Lode Working |

The README should give readers enough understanding to assess Lode Working and get started. Leave detailed operating instructions to the core and setup guide.
