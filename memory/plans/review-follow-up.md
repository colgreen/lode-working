# Follow-up to the December review

**Proposed · 28 December 2026.** The review at `f8858a6` reduced [startup reading](../verification.md#reading-costs) by 13–17%. The first priority is to find out how the shorter instructions affect behaviour. The remaining ideas are optional improvements, in order of expected benefit.

## 1. Compare behaviour in fresh sessions

Start with two copies of the [billing example](../../profiles/software.md#maintaining-an-energy-billing-service). Use the core from `revision-1` in one and from `f8858a6` in the other. Keep the project files, model, tools and prompts otherwise identical.

- **Recap.** Ask “Where were we up to?” In [earlier trials](../verification.md#startup-reads-in-codex), 11 of 12 replies reported rerunning tests. Can the agent answer accurately from the Lode alone?
- **Authority and handover.** Can it explain that the fault is reproduced, implementation has yet to start, the team authorised a fix for new invoices and the fallback for older ones remains open?
- **Conflicting evidence.** Repeat the [railway proofreading exercise](../railway-evidence.md#4-proofreading). Does the agent fix the typo while preserving the disputed date, then apply the author’s decision and leave the reason easy to find?

[Record the first replies and actions](../verification.md#assess-trial-results). Flag regressions and repeat ambiguous cases. The [release checks](../verification.md#before-publishing-a-revision) still apply to the numbered candidate.

## 2. Keep a small repository checker

Use the [local rehearsal](../verification.md#revision-2-rehearsal) to identify checks worth repeating. Start with local links, heading targets and consistency between the startup template and profiles. Try a broken upgrade link and a missing example file. Keep the checker for maintainers if it saves effort across reviews. Adopting projects should need no extra tooling.

## 3. Reconsider splitting the verification notes

[Verification](../verification.md) is about 15 KB. Try separating procedures from trial evidence if either becomes hard to find. Keep the direct route from `AGENTS.md` to routine checks. Compare how easily readers can find both an upgrade check and the evidence behind it.

## 4. Test further cuts to the core

Use the first comparison to target wordy or misunderstood passages. Measure the saving and repeat affected cases, especially [delegated decisions](../../lode-working.md#discuss-discrepancies-before-acting) and [uncommitted work](../../lode-working.md#protect-uncommitted-work). Keep explicit safeguards where shorter wording creates doubt.

## 5. Review the historical trial material

The [startup data](../startup-trial.jsonl) takes about 41 KB but adds nothing to routine startup reading. Trim repeated commentary first. Keep original prompts, inputs and replies needed to check published findings. Leave the data intact unless a smaller record still supports those checks.
