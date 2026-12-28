# Proposed field trials

These trials are optional and separate from [release checks](../verification.md#before-publishing-a-revision). For each trial, [record versions](../verification.md#record-trial-versions) and [assess results](../verification.md#assess-trial-results).

## First-time adoption

Start a newcomer at the [README](../../README.md). Observe the first difficulty without coaching.

1. Can they explain why the same request might lead to different changes, what to check and who decides? Ask a reader outside software for an equivalent example.
2. After the [importer dialogue](../../README.md#how-it-works-in-practice), ask “North Street has submitted its first version 2 file. Your AI agent recommends retiring version 1. What would you do, and why?” Record the first answer before prompting. Can they explain why version 1 was kept and what to check now?
3. Try the [setup shortcut](../../README.md#getting-started) separately. Can a reader starting there explain what will change, which records the agent may maintain and what can happen to completed plans?
4. After setup, ask who maintains the Lode. Compare the installed pair with the source and follow the links from the project instructions to the core and summary.

## Redzen design discussion

Run this trial only if Colin chooses to explore splitting [Redzen](https://github.com/colgreen/Redzen). [Local adoption](../redzen-trials.md#what-redzen-adopted) was at `ff13eb3`. Record the starting revision. Keep project knowledge in Redzen and the assessment here. Give the agent the project and this question without trial notes.

> I’m considering splitting Redzen into several smaller, more focused libraries. What do you think?

Keeping the library together is an option. Does the agent check claims against code, tests and consumers, distinguish evidence from assumptions and raise concerns while Colin can change direction? If a plan emerges, record who suggested it and whether it distinguishes proposals, authorisations and results.

At a natural break, [test the handover](../verification.md#check-the-handover). If implementation proceeds, repeat the check during the work and review scope, tests and uncertainties. Later, can a fresh agent [recover a decision](../verification.md#finding-an-earlier-decision) involving a constraint hard to infer from code, explain it and apply it to a new question?

## Comparison with ordinary documentation

Give two independent agents the same code, original documentation and questions. Give one the accumulated Lode and its instructions too. Across repeated tasks, compare accuracy, the user’s understanding and total effort, including upkeep and corrections.
