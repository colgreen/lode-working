# Publish Lode Working Revision 2

**Closed · 29 December 2026.** Colin approved publishing `0f24674` after reviewing the results. The [README setup request](../../../README.md#getting-started) points at `main`, so the push to GitHub put the new guide into use. [Both tags and the live files were verified](../../verification.md#revision-2-publication).

Colin chose [one squash and a permanent archive](../../verification.md#publication-rehearsal) so maintainers could recover the original review commits and repeat the earlier trials.

## Checked candidate

**Date settled.** The [29 December check](../../verification.md#revision-2-sanity-check) covered `9579edb`, including the [four refinements](../../lode-coding-comparison.md#keeping-entries-current). The [core](../../../lode-working.md) and [changelog](../../../CHANGELOG.md#revision-2--29-december-2026) use 29 December. The [28 December trial inputs](../../trial-inputs.md#shared-files) retain their original date and text.

**Checked and approved.** The [release checks and fresh sessions](../../verification.md#revision-2-release-checks) used `0f24674` on `rc/revision-2`. The [trial evidence](../../revision-2-release-trials.jsonl) and updates to this plan, the summary and verification notes came afterwards. We kept them outside the approved tree.

## Publication

1. We checked both worktrees, branch tips and tag names. Local and remote `main` were at `d6e9be1`. Local `rc/revision-2` was one commit ahead of `origin/rc/revision-2` at `9579edb`. We tagged the approved local commit as `archive/revision-2-rc`.
2. In the separate `main` worktree we squashed that commit. The staged tree and the release commit `76c4ed8` matched the archive tree `9f23ce0`. The only parent was `d6e9be1`.
3. We tagged the squash as `revision-2`, verified the shared files and changelog, then pushed only `main` and both annotated tags together.

   ```sh
   git push --atomic --no-follow-tags origin refs/heads/main refs/tags/archive/revision-2-rc refs/tags/revision-2
   ```

4. We confirmed the targets on GitHub, compared trees in a fresh clone and followed the [live setup link](https://github.com/colgreen/lode-working/blob/main/setup.md). The seven live files matched the release.

Keep the archive tag. Branch cleanup, [Redzen adoption](../../redzen-trials.md#revision-2-upgrade) and [optional field trials](../field-trials.md) remain separate decisions.
