# Integration: v4.157

## Done

- **Banners:** `prompts/cti-run.md` and `prompts/quality-audit.md` line 3 read v4.157. `prompts/platform-review.md` stays at v4.156 because its banner names the version of its last edit (`prompts/cleanup-coordinator.md` stands at v4.66 the same way) and this change does not touch it. `prompts/verification.md` has no banner.
- **CHANGELOG:** head entry `## 4.157 — 2026-12-25`, with Why, What changed and What stays. `check_run.py` reads the first `## N.M —` heading, so a run record must say v4.157.
- **Constant:** `tools/check_run.py:3800` has `REVIEW_2026_12_25_FROM = (4, 157)`. It matches.
- **Retro decisions:** 20 written to `retros/dispositions/session_01L6RbRT2QeEauGKTr7kDpoJ.yaml` (8 adopted, 11 rejected, 1 deferred again: 2026-12-11T0355Z-intel#R6). The list as run is `scratch/I-dispose.sh`. The other five deferrals are untouched, so six stay deferred.

## Checks

| Check | Result |
|---|---|
| `compose_prompts.py --check` | in sync, four files |
| `test_prompt_commands.py` | 6/6 |
| `test_retro.py` | 14/14 |
| `check_run.py --all` | exit 0, 36 pass, 0 warn, 0 fail, 30 acknowledged |

## Points where a report and the tree or the table differ

1. `docs/audits/2026-12-25-platform-review.md` does not exist yet. The note on 2026-12-11T0355Z-intel#R6 names it, so it must ship in the same commit.
2. L3 calls `binarly-blog` open. Set S has since given it a feed health command, and the note says so.
3. L3 defers 2026-12-10T0355Z-intel#R5 until the parliament host reads again. The recipe now reads through a fallback, so that condition may be met. The row was left alone, as ordered.
4. L3 credits the hub post reader to the 12-13 audit. Its version is v4.121, used as the `--ref`.
5. `CLAUDE.md:27` still describes the dropped-hedge list. `CLAUDE.md` is covered by the operator proposal.

## After the cold review (R.md)

The CHANGELOG entry now matches the fixed tree: the drop rule without an automatic pass, the narrowed gate warning (9 of 232 lines, 5 known wrong), the map as an argument only, the build failure as exit 4 with `--accept-warnings`, the wider sheet, the failed watch names, and the byte table. `### What stays` names PD-11 as unchanged. The checks were run again with the same result.
