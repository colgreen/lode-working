# Lode Coding and Lode Working Revision 2

FJ Zeit’s [Lode Coding](https://fjzeit.github.io/lode) and [Lode Working](../lode-working.md) both aim to preserve cognitive ownership. The user makes the decisions and takes responsibility for the result. The agent maintains project knowledge as the work proceeds.

## Where the methods differ

| Question | [Original Lode Coding prompt](https://github.com/fjzeit/lode/blob/7a21c1c1f47d45eeeb851f5a2c85d5e8abecd78f/prompts/SystemPrompt.txt) | Lode Working |
| --- | --- | --- |
| Who uses the Lode? | [The agent is the primary reader.](https://github.com/fjzeit/lode/blob/7a21c1c1f47d45eeeb851f5a2c85d5e8abecd78f/prompts/SystemPrompt.txt#L8) | People and agents can consult it independently of past conversations. |
| What warrants an entry? | [Record everything worth implementing.](https://github.com/fjzeit/lode/blob/7a21c1c1f47d45eeeb851f5a2c85d5e8abecd78f/prompts/SystemPrompt.txt#L7) | We [broadened the test](https://github.com/colgreen/lode-working/blob/4a06c187f15295617dfcefda15704fdb215ce276/memory/lode-method-review-plan.md#L37) to cover findings that lead to no change, such as why we [ruled out an optimisation](../README.md). |
| How does the agent show what it knows? | [Demonstrate understanding at startup.](https://github.com/fjzeit/lode/blob/7a21c1c1f47d45eeeb851f5a2c85d5e8abecd78f/prompts/SystemPrompt.txt#L73-L77) | [Share relevant knowledge while the user can steer a decision](../lode-working.md#explore-consequential-choices-before-acting). In the [importer example](../README.md#how-it-works-in-practice), the migration plan changes the advice. |
| What if code and documentation disagree? | [Favour the code and seek confirmation before correcting the Lode.](https://github.com/fjzeit/lode/blob/7a21c1c1f47d45eeeb851f5a2c85d5e8abecd78f/prompts/SystemPrompt.txt#L15) | [Preserve both accounts](design-decisions.md#when-does-a-discrepancy-require-a-pause). Observed behaviour alone can’t establish what users were promised. |
| How does the agent hand work over? | [Prepare a temporary briefing on request.](https://github.com/fjzeit/lode/blob/7a21c1c1f47d45eeeb851f5a2c85d5e8abecd78f/prompts/SystemPrompt.txt#L70-L71) | Keep the [plan or summary](../lode-working.md#leave-the-next-session-a-starting-point) ready so work can resume even after an unexpected interruption. |

## Keeping entries current

On 29 December 2026 the original prompt still matched the upstream copy. Comparing its wording with the [28 December candidate](verification.md#revision-2-candidate) led us to make four points explicit.

- **Describe what holds now.** Recording that retries were added leaves readers guessing [which failures trigger a retry](https://github.com/fjzeit/lode/blob/7a21c1c1f47d45eeeb851f5a2c85d5e8abecd78f/prompts/SystemPrompt.txt#L47-L68). Keep dated evidence when the sequence matters, as in the [railway history](../profiles/research.md#writing-a-railway-history).
- **Update before moving on.** The candidate said when to record a decision. As in the [8 December draft](https://github.com/colgreen/lode-working/blob/8ddfcb3adc43f7f5f9ae1a8a1aadc75e9b5da53b/lode-working.md#L37), [update the entry after implementation too](../lode-working.md#revise-entries-as-you-learn). Otherwise the next reader may try to fix a fault that’s already resolved.
- **Explain reusable practices.** The [original layout](https://github.com/fjzeit/lode/blob/7a21c1c1f47d45eeeb851f5a2c85d5e8abecd78f/prompts/SystemPrompt.txt#L17-L33) gives practices a separate file. We can keep them with the topic that explains when and why they help. A [correct reprint can conceal a missing rate](core-comparison.md#what-the-test-proves), so check storage and output separately.
- **Check the structure after major changes.** [Does the Lode still reflect the system?](https://github.com/fjzeit/lode/blob/7a21c1c1f47d45eeeb851f5a2c85d5e8abecd78f/prompts/SystemPrompt.txt#L35-L40) Can readers [find earlier knowledge](../lode-working.md#leave-the-next-session-a-starting-point)? When we [moved the reprint code](verification.md#checking-the-refinements), every link worked but the guide sent readers to the wrong file.
