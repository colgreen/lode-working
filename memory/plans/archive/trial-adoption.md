# Which trial Lodes should we keep?

19 December 2026 · [Method review](../../lode-method-review-plan.md#field-trial) · **Complete · Archived**

## Current position

**19 December.** All three projects adopted [Revision 1](../../../CHANGELOG.md) on their local `main` branches. We kept [cartpole-physics trial 02](#1-cartpole-physics), [piook’s single trial](#2-piook) and [Redzen trial 02](#3-redzen). Retiring worktrees and pursuing proposed fixes remain separate decisions.

**Why keep the work?** The trials recovered reasoning and evidence that another setup could miss. We can [update the shared instructions](../../../setup.md#updating-the-core) independently. If a Lode proves hard to use, weigh the cost of improving it against starting again.

## One project at a time

All five worktrees started from their project’s local `main` on 19 December. The first worktree in each project is `lode-working-trial`, the second `lode-working-trial-02`. The first cartpole-physics and Redzen trials still contain uncommitted work.

### 1. cartpole-physics

**Why trial 02?** The [second setup](../../verification.md#cartpole-physics-setup) takes a reader straight to the reason the Heun counts differ. Its map connects code and tests to the website’s decisions, including why damping can differ by hinge. We kept its project instructions and proposed WinForms plan. The choice of velocity curves remains open.

**Prepared on 19 December.** The first trial and website remain untouched. In trial 02 we made three additions.

- `memory/physics.md` explains why the second pole was shortened and how the full length in `0b89f69` relates to the current centre-of-mass distance.
- The worked checks include the moving-pole example from §6.3, which exercises both damping terms together.
- `memory/experiments.md` links directly to the tracked 1 ms RK4 series for checking the peak error in the 426-step Heun run.

**Revision 1.** We copied the clarified [licence](../../../LICENSE) and added the revision line to the shared instructions. The instructions otherwise match `b46ed35`. The changelog stays in Lode Working.

**Verification.** The 12 files in `216a47f` matched the reviewed diff against `2dce084`. Both distributed files matched the `revision-1` tag byte for byte. All 123 internal links resolved. We ran both searches with the existing Release console and independently reproduced the three worked checks and the Heun peak errors at 426, 1,052 and 1,053 steps.

**Adopted on 19 December.** At Colin’s request we fast-forwarded local `main` from `2dce084` to `216a47f`. The checkout was clean, both shared files matched the tag and all 123 links resolved on `main`. At the time of the merge, the earlier line-ending change and the adoption commit were both ahead of `origin/main`. Both trial worktrees remain intact.

### 2. piook

**Adopted on 19 December.** We committed the 11 reviewed files as `d2c4e57` on `lode-working-trial` and fast-forwarded local `main` from `2b64f00`. We kept the [compact Lode](../../verification.md#piook-setup) because its summary leads directly to the wiring warning, the decoder evidence and both proposed plans. Neither proposal is active.

**Warning placement.** Someone starting at the README’s “Connecting to a Raspberry Pi” heading could miss the earlier link. With Colin’s agreement we put the precaution beside the wiring text and first in the wiring proposal. [Raspberry Pi’s input guidance](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html#gpio) establishes the risk from 5 V. The actual circuit remains unknown, so the warning advises keeping the data line disconnected until compatibility is verified.

**What we could reproduce.** Using only the checkout, we replayed all eight synthetic cases with a temporary GCC harness on Windows. The decoder accepted the `0xF4` example and rejected the `0xF8` example. No capture establishes which the sensor sends. The Linux build and live hardware remain unchecked.

**Verification.** All 11 files matched the approved diff. Both worktrees were clean. In each checkout the shared files matched the published tag byte for byte and all 71 internal links resolved. The original wiring description, protocol and application remain unchanged.

### 3. Redzen

**Why trial 02?** In the [fresh-session comparison](../redzen-field-trial.md#fresh-session-comparison), its reader found the file truncation risk, checked the implementation and correctly left the proposed remedy open.

**What we kept from trial 01.** Its [first answer](../redzen-field-trial.md#trial-01) showed the value of a small worked example. We added it to `memory/io.md` and checked it against the Release library. After writing `M` and flushing, a later `an` completes `Man` as `TWFu`. Disposing after only `M` gives `TQ==`. We retained and reproduced trial 02’s finding that disposing twice appends the padded group again. The fuzzer checks output after one disposal, leaving both intermediate flushes and repeated disposal untested.

**Shared files.** We updated the instructions and their licence from `b5329e1` to [Revision 1](../../../CHANGELOG.md). It adds the default to leave changes uncommitted, gives serious risks priority in setup reports and proposals, and clarifies licence scope. Both Redzen proposals remain unchanged and inactive.

**README in the package.** Both trials included a relative link to `memory/summary.md` in the packaged README. The package omits that file. We changed the README to give the path in plain text, kept the working link in `AGENTS.md` and recorded the reason in `memory/build-and-package.md`. A fresh local `Redzen.16.0.0.nupkg` contained the revised README and no Lode.

**Verification.** Both shared files matched the `revision-1` tag byte for byte. All 230 internal links resolved and both Base64 encoder fuzzer tests passed. We checked the five edits against `9af31cc` and the full 17-file setup against `160b0ec`. Redzen’s source, tests and `LICENSE.txt` are unchanged.

**Adopted on 19 December.** With Colin’s approval we committed the five reviewed edits as `ff13eb3` on top of `9af31cc` and fast-forwarded Redzen’s local `main` from `160b0ec`. Both commits together matched the reviewed 17-file diff. The merged checkout and trial 02 were clean. Both shared files matched the tag on `main` and all 230 links resolved. Trial 01’s staged setup is untouched.

## Before adopting a Lode

1. Recheck the worktree against its current `main`. Review the project instructions and any unique material from the other trial. Discuss discrepancies before choosing between accounts.
2. Agree which Lode Working revision to use. For an unnumbered copy, [compare and update the core and licence together](../../../setup.md#updating-the-core), explain changes in behaviour and repeat the [setup checks](../../../setup.md#finish-setup).
3. Leave new changes uncommitted. Show Colin the diff and any remaining concerns before deciding whether to merge into `main`. Record each decision and its reasons here. Adopting a Lode leaves the project’s proposed fixes for separate consideration.

The [method review](../../lode-method-review-plan.md#field-trial) can now draw on ordinary work to assess what a fresh session can recover, what the assistant keeps current unaided and how much effort upkeep takes.
