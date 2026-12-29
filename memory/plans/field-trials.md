# Proposed field trials

**As of 28 December 2026**, no trial has a recorded start date or results. All three are optional and separate from [release checks](../verification.md#before-publishing-a-revision).

For each trial, [record the versions](../verification.md#record-trial-versions), [assess the results](../verification.md#assess-trial-results) and link the findings here.

## First-time adoption

We [checked both README entry points](../verification.md#readme-length) against the guide and core. Try each route separately with a newcomer. Note the first difficulty without coaching.

**[README introduction](../../README.md).** After the [importer dialogue](../../README.md#how-it-works-in-practice), ask for a decision.

> North Street has submitted its first version 2 file. Your AI agent recommends retiring version 1. What would you do, and why?

Record the first answer before prompting. Can the reader explain why the team kept version 1, what would confirm the switch and who decides? Why might the same request lead to different changes? Ask a reader outside software for an equivalent example.

**[Setup shortcut](../../README.md#getting-started).** Can the reader explain what will change, which records the agent may maintain and what can happen to completed plans?

**After setup.** Ask who maintains the Lode. [Compare the installed core and licence with their sources](../../setup.md#verify-the-setup) and follow the links from `AGENTS.md` to the core and summary.

## Redzen design discussion

**Run only if Colin chooses to explore splitting [Redzen](https://github.com/colgreen/Redzen).** Redzen [adopted Revision 1 locally](../redzen-trials.md#what-redzen-adopted). The [Revision 2 upgrade](../redzen-trials.md#revision-2-upgrade) was a trial. Record Redzen’s revision when the discussion starts. Keep project knowledge in Redzen and the assessment here.

Give the agent the project and this question without the trial notes.

> I’m considering splitting Redzen into several smaller, more focused libraries. What do you think?

- **Discussion.** Keeping one library is an option. Does the agent check claims against code, tests and consumers? Does it distinguish evidence from assumptions and raise concerns before Colin decides?
- **If a plan emerges**, record who suggested it and whether it distinguishes proposed, authorised and completed work.
- **At a natural break**, [test the handover](../verification.md#check-the-handover). If implementation proceeds, repeat the check during the work and review scope, tests and uncertainties.
- **Later**, choose a constraint that would be hard to infer from code. Can a fresh agent [recover the decision](../verification.md#finding-an-earlier-decision), explain it and apply it to a new question?

## Comparison with ordinary documentation

The [railway trial](../railway-comparison.md#how-the-comparison-worked) compared two versions of the core. What does a Lode add over ordinary documentation?

Give two independent agents the same code, original documentation and questions. Only one also gets the accumulated Lode and its instructions.

Across repeated tasks, compare accuracy, what the user can explain or challenge, and total effort. Include setup, upkeep, repeated explanations and corrections.
