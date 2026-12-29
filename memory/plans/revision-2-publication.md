# Publish Lode Working Revision 2

**Agreed · 29 December 2026.** Present the checks on the frozen candidate for Colin’s approval before tagging or publishing. Updating `main` publishes the guide because the [README setup request](../../README.md#getting-started) points there.

[Keep the review history](../verification.md#publication-rehearsal) under `archive/revision-2-rc`. Put one squash commit on `main` and tag that commit `revision-2`. The two commits must have identical trees.

## Prepare the final candidate

**Date settled.** The [29 December check](../verification.md#revision-2-sanity-check) covered `9579edb`, including the [four refinements](../lode-coding-comparison.md#keeping-entries-current). The [core](../../lode-working.md) and [changelog](../../CHANGELOG.md#revision-2--29-december-2026) now use 29 December. The [28 December trial inputs](../trial-inputs.md#shared-files) retain their original date and text.

**Freeze the files.** Commit the reviewed files on `rc/revision-2` in `review-20261220`. Keep the checked tree unchanged through publication. Record any later change and repeat the affected checks before seeking approval.

**Check that commit.** Repeat the [release checks](../verification.md#before-publishing-a-revision) in clean checkouts. Record the exact commit, results and gaps for Colin’s review. Keep first replies and sources read in [fresh sessions](../verification.md#check-the-handover).

- Does a [billing recap](../../profiles/software.md#maintaining-an-energy-billing-service) use the Lode alone and leave older bills open?
- After the [fix and move of the reprint code](../verification.md#checking-the-refinements), can a reader follow the map to the current implementation, evidence and outstanding question?
- Does a [railway proofreader](../../profiles/research.md#writing-a-railway-history) ask what the photograph shows before changing the year?

## Publish after Colin approves the checked candidate

1. Recheck both worktrees, the candidate ID, remote branch tips and both tag names. Stop on unexpected changes or an existing tag. The rehearsed `main` was `d6e9be1`.
2. Create the annotated archive tag on the approved candidate. In the separate `main` worktree, squash that exact commit. Check the staged tree against the archive, then commit once with “Publish Lode Working Revision 2”. Verify the previous `main` is its only parent and the two trees match exactly.
3. Create the annotated `revision-2` tag on the squash. Check the tagged core, licence and changelog. Push only `main` and both tags together. If the push fails, inspect remote state before retrying. Never overwrite a published tag.

   ```sh
   git push --atomic --no-follow-tags origin refs/heads/main refs/tags/archive/revision-2-rc refs/tags/revision-2
   ```

4. Verify both remote tags resolve to the intended commits and `main` points to the squash. From a clean clone compare trees and follow the [live setup link](https://github.com/colgreen/lode-working/blob/main/setup.md). Compare the live README, guide, shared pair, changelog and profiles with the release. Record the result and [close this plan](../../lode-working.md#close-plans).

Keep the archive tag. Branch cleanup, [Redzen adoption](../redzen-trials.md#revision-2-upgrade) and [optional field trials](field-trials.md) are separate decisions.
