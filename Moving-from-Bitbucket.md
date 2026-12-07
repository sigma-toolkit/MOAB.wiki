MOAB development moved from `bitbucket.org/fathomteam/moab` to this repository after the 5.7.0 release (30 November 2026). The Bitbucket repository is archived and read-only. Open new issues and pull requests here. [`MIGRATION.md`](https://github.com/sigma-toolkit/MOAB/blob/main/MIGRATION.md) has the full record, including which files were removed from history.

## Update your clone

The history was rewritten during the move to drop large binary files that existed only in old commits, which shrank the repository from about 361 MB to about 80 MB. **Every commit hash changed**, so clone again instead of pulling into a Bitbucket clone:

```bash
git clone https://github.com/sigma-toolkit/MOAB.git moab
```

To keep unpublished local branches, point the old clone at GitHub, fetch, and move those branches onto the new history:

```bash
git remote set-url origin https://github.com/sigma-toolkit/MOAB.git
git fetch origin
git rebase --onto origin/develop <old-base> my-branch   # <old-base>: the Bitbucket commit the branch started from
```

The default branch is `main`, and `develop` is still the development branch. Every Bitbucket branch and release tag kept its name.

## Where things went

| On Bitbucket | Here |
|---|---|
| Issues 1–195 | Issues #1–195, same numbers, so old `#N` references still work. Each one opens with a line naming its original author, because the import cannot set authors. |
| Merged and declined pull requests | Closed issues titled `[BB PR #N] …`, with discussion, approvals and the merge commit |
| Open pull requests | Not migrated; reopened by hand where still needed |
| Issue attachments | Assets on the [`bitbucket-attachments`](https://github.com/sigma-toolkit/MOAB/releases/tag/bitbucket-attachments) release |
| Downloads and tags | A [GitHub release](https://github.com/sigma-toolkit/MOAB/releases) for every version tag. Tarballs and checksums also stay on the [SIGMA downloads page](https://sigma.mcs.anl.gov/downloads/). |
| Bitbucket Pipelines | Moving to GitHub; tracked in [issue #971](https://github.com/sigma-toolkit/MOAB/issues/971) |

## Old links

Links to `bitbucket.org/fathomteam/moab/src/master/...` keep working against the archive, but they show the pre-move tree. To find the same file here, use `blob/main/` and the same path. Commit links cannot be translated, because the hashes changed. Search by commit message instead.
