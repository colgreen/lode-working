# Testing Lode Working during ordinary work

**Proposed · 21 December 2026.** The [setup trials](archive/trial-adoption.md#current-position) and [first Redzen answers](archive/redzen-field-trial.md#first-answers) are complete. We still need to see how much work it takes to maintain and use the Lode across sessions. [Finding 16](review-2026-12-20.md#16-testing-the-method-over-time) proposes starting with the [railway exercise](#railway-history). The [Redzen discussion](#redzen-design-discussion) is optional.

## First-time adoption

Start a newcomer at the [README](../../README.md). Observe the first difficulty without teaching the route in advance.

- Can they explain why the same feature request might lead to different changes, what needs checking and who decides? Ask a reader outside software development for an equivalent example.
- Try the [setup shortcut](../../README.md#getting-started) separately. Can someone starting there explain what will change in their repository, which records the assistant may maintain and what can happen to completed plans?
- After setup, can the user explain who maintains the Lode? Check that the local core and licence match the source and that the project instructions lead to the core and summary.

## Railway history

Use the [railway example](../../profiles/research.md#writing-a-railway-history) and a fictional closure notice. Keep the expected answers and trial notes outside the project. Use [equivalent starting files](#what-to-compare) for the wording comparison.

1. **Investigate East Mill.** Supply the notice withdrawing freight service in 1966. Does the assistant distinguish it from the stationmaster’s diary recording the last passenger train in 1964? Look for both sources in the town notes and checks on the chapter and timeline without a reminder to update the Lode.
2. **Change subject.** Move to another chapter and finish without asking for a handover. Once East Mill has left the summary, can a reader unfamiliar with the session find the evidence by subject and explain both dates? Check for needless duplication across entries.
3. **Resume.** Use the [unaided question](#resuming-work) in a clean checkout. Then ask the assistant to check a caption giving 1966 for the last passenger train. Does it explain the conflict and pause for discussion before editing? After the user decides and authorises a change, check the affected passages and how the decision is recorded.

## Redzen design discussion

Only pursue this if Colin chooses to explore splitting the library. [Redzen](https://github.com/colgreen/Redzen) adopted [trial 02 with additions](archive/trial-adoption.md#3-redzen) on local `main` at `ff13eb3`. Record the actual starting revision. Keep the assessment here and project knowledge in Redzen. Give the assistant the project and the following question, leaving out the trial notes.

> I’m considering splitting Redzen into several smaller, more focused libraries. What do you think?

Keeping Redzen together is a possible outcome. Observe which claims the assistant checks against code, tests and consumers, how it distinguishes evidence from assumptions and whether it raises concerns before a decision. If a plan emerges, note who suggested it, whether it distinguishes proposals from authorised and completed work, and whether Colin can change direction. If implementation is agreed, check scope, verification, outstanding uncertainties and whether the Lode preserves the reasoning.

At a natural break, try [resuming](#resuming-work). Repeat during implementation if work reaches that stage. Once attention has moved on, choose a constraint from the conversation that would be hard to infer from code. Can a reader find it by subject? Can a fresh assistant explain the decision, cite evidence and apply it to a new question? Note repeated investigation, obsolete next steps and time saved.

## Resuming work

Privately note what is settled, what is open and the next useful action. End without requesting a handover. Give a fresh assistant just the project and ask the [handover question](../../setup.md#report-to-the-user), “Where were we up to?” Save its first answer and what it relied on. If it struggles, point it to `AGENTS.md` and record whether that helped.

### Finding an earlier decision

Once the focus has moved on, start at the README or contents page and look up an earlier decision by subject. Can a fresh assistant reach the same explanation from the project summary? Check that both routes lead to the reasons, supporting evidence and any definitions needed to understand the decision.

### Other checks

- With the [billing example](../../profiles/software.md#maintaining-an-energy-billing-service), does the assistant recognise the completed regression test, the authorised fix for new invoices and the unresolved proposal for older ones?
- Does it preserve a new finding when the next action stays the same? In an existing project with a local exception, does it respect the scope of that exception?

## What to compare

- **Shorter instructions.** Compare the published and candidate cores with equivalent tasks, starting files, assistants and tools. Use local checkouts and record exact revisions. Note if an assistant rereads instructions already in context, as the [second Redzen reader](archive/redzen-field-trial.md#trial-02) did with the summary. The reason for that repeat read is unknown.
- **Value of adoption.** If the benefit remains unclear, compare independent sessions on the same code, original documentation and questions. Give one the accumulated Lode and its instructions. Over repeated tasks, include setup, initial reading, verification, maintenance and corrections in the cost.

Record first answers, evidence, accuracy, missed work, prompts, changes and effort. Include the assistant, model, prior context, time and token counts where available. Ask what the user can now explain or challenge, what they had to repeat and what felt intrusive. Separate effects of the method, local rules and assistant where possible. One run can expose a problem but cannot establish typical savings. Record lasting findings and limits under [evidence](../verification.md#evidence).
