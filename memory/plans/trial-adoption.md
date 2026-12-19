# Which trial Lodes should we keep?

19 December 2026 · [Method review](../lode-method-review-plan.md#field-trial) · **In progress**

## Current position

**Decision on 19 December.** Colin approved committing the [Revision 1 pair](../../CHANGELOG.md) and the reviewed [cartpole-physics setup](#1-cartpole-physics) on `lode-working-trial-02`.

**Next decision for Colin.** Whether to merge the cartpole-physics setup into `main`. Retiring worktrees and pursuing the WinForms proposal remain separate decisions. The piook and Redzen adoption reviews have yet to start.

**Why keep the work?** The trials recovered reasoning and evidence that another setup could miss. We can [update the shared instructions](../../setup.md#updating-the-core) independently. If a Lode proves hard to use, weigh the cost of improving it against starting again.

## One project at a time

All five worktrees were based on their project’s local `main` on 19 December. The first worktree in each project is `lode-working-trial`, the second `lode-working-trial-02`. The first trials of all three projects contain uncommitted work. Keep them intact while comparing them.

### 1. cartpole-physics

**Why trial 02?** The [second setup](../summary.md#cartpole-physics-setup) takes a reader straight to the reason the Heun counts differ. Its map connects code and tests to the website’s decisions, including why damping can differ by hinge. We kept its project instructions and proposed WinForms plan. The choice of velocity curves remains open.

**Prepared on 19 December.** The first trial and website remain untouched. In trial 02 we made three additions.

- `memory/physics.md` explains why the second pole was shortened and how the full length in `0b89f69` relates to the current centre-of-mass distance.
- The worked checks include the moving-pole example from §6.3, which exercises both damping terms together.
- `memory/experiments.md` links directly to the tracked 1 ms RK4 series for checking the peak error in the 426-step Heun run.

**Revision 1.** We copied the clarified [licence](../../LICENSE) and added the revision line to the shared instructions. The instructions otherwise match `b46ed35`. The changelog stays in Lode Working. The other four trial worktrees retain their original copies.

**Verification.** Trial 02 still starts at local `main` (`2dce084`). Both distributed files match the prepared revision byte for byte. All 123 internal links resolved. We ran both searches with the existing Release console and independently reproduced the three worked checks and the Heun peak errors at 426, 1,052 and 1,053 steps.

**Review copies.** The ignored `tmp/adoption-edits.diff` shows the changes to the two entries, the licence and the revision line. `tmp/adoption-vs-main.diff` includes the entire setup, including untracked files. Git verified both against the worktree at preparation time. Recheck the live files if anything changes.

### 2. piook

The [single setup](../summary.md#piook-setup) is unstaged at `2b64f00`. Keep the compact summary if it still leads readers to the wiring warning and the decoder evidence. Check that readers can distinguish what the synthetic examples establish from what remains unknown about the hardware and transmitted messages.

### 3. Redzen

The first setup is staged at `160b0ec`. The second is committed locally as `9af31cc`. Preserve both for the [fresh-session comparison](redzen-field-trial.md#current-position) before updating either. Favour the second for its evidence on file truncation and histogram errors. Does the extra detail help a fresh reader find and check an answer?

Review the README link to `memory/summary.md`. The [NuGet package](redzen-field-trial.md#first-setup) includes the README but omits the summary. A source-checkout path in plain text would work for both audiences.

## Before adopting a Lode

1. Recheck the worktree against its current `main`. Review the project instructions and any unique material from the other trial. Discuss discrepancies before choosing between accounts.
2. Agree which Lode Working revision to use. For an unnumbered copy, [compare and update the core and licence together](../../setup.md#updating-the-core), explain changes in behaviour and repeat the [setup checks](../../setup.md#finish-setup).
3. Leave new changes uncommitted. Show Colin the diff and any remaining concerns before deciding whether to merge into `main`. Record each decision and its reasons here. Adopting a Lode leaves the project’s proposed fixes for separate consideration.

After the first adoption, use ordinary work to see what a fresh session can recover, what the assistant keeps current unaided and how much effort upkeep takes. Feed concrete examples back into the [method review](../lode-method-review-plan.md#field-trial).
