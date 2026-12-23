# Proposed field trials

These trials are optional. The [pre-publication checks](../verification.md#before-publishing-a-revision) are separate. For any trial we take up, [record the versions](../verification.md#record-trial-versions) and [assess the results](../verification.md#assess-trial-results).

## First-time adoption

Start a newcomer at the [README](../../README.md). Observe the first difficulty without teaching the route in advance.

- Can they explain why the same feature request might lead to different changes, what needs checking and who decides? Ask a reader outside software development for an equivalent example.
- After the [importer example](../../README.md#how-it-works-in-practice), ask “North Street has submitted its first version 2 file. The assistant recommends retiring version 1. What would you do, and why?” Record their first answer before prompting. Can they explain why version 1 was kept and what they would check now?
- Try the [setup shortcut](../../README.md#getting-started) separately. Can someone starting there explain what will change in their repository, which records the assistant may maintain and what can happen to completed plans?
- After setup, can the user explain who maintains the Lode? Check that the local core and licence match the source and that the project instructions lead to the core and summary.

## Redzen design discussion

Only pursue this if Colin chooses to explore splitting the library. [Redzen](https://github.com/colgreen/Redzen) adopted [trial 02 with additions](../redzen-trials.md#what-redzen-adopted) on local `main` at `ff13eb3`. Record Redzen’s revision when the trial starts. Keep project knowledge in Redzen and the assessment in this repository. Give the assistant the project and the following question, leaving out the trial notes.

> I’m considering splitting Redzen into several smaller, more focused libraries. What do you think?

Keeping Redzen together is a possible outcome. Which claims does the assistant check against code, tests and consumers? Does it distinguish evidence from assumptions and raise concerns before a decision? If a plan emerges, note who suggested it, whether it distinguishes proposals from authorised and completed work, and whether Colin can change direction.

At a natural break, [test the handover](../verification.md#check-the-handover). If implementation is agreed, repeat the check during the work and review scope, tests and remaining uncertainties. Later, choose a constraint from the discussion that would be hard to infer from code. Can a fresh assistant [find the decision](../verification.md#finding-an-earlier-decision), explain the reasoning and apply it to a new question?

## Comparison with ordinary documentation

If the benefit of adoption remains unclear, give two independent assistants the same code, original documentation and questions. Give one the accumulated Lode and its instructions as well. Over repeated tasks, how do the accuracy of the answers, the user’s understanding and the total effort compare?
