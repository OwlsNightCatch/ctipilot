# T4c: the age limit of C3, and returned corrections in the fire review

Files changed: `tools/entry_record.py`, `tools/check_run.py` (docstring of `check_change_lines` only), `tools/fire_review.py`, and their three tests.
Tests: `test_check_run.py` 94/94, `test_entry_record.py` 40/40, `test_fire_review.py` 10/10, `test_claim_ledger.py` 61/61.
Store: `check_run.py --all --no-link-check`: `37 pass · 0 warn · 0 fail · 30 acknowledged`. A first run failed on one flaky test that is not of this set, see "Surprises".

## 1. C3a, the age limit. Shipped

- One constant, `CORRECTION_RETURN_DAYS = 30` (`entry_record.py`, above `_past_return`). The gate has no copy: `check_change_lines` calls `record_problems` of the same module.
- `_past_return` measures from the entry's `discovered_at` to the record's `at`, to the second. Exactly 30 days still returns.
- `record_problems` applies it, so `add`, `amend`, `apply` (also `--check`) and the gate judge alike, before and after the record is committed.
- Older entry: no line is asked for. A line is refused with "the entry was first published ..., more than 30 days before this correction (...): a correction of an entry that old does not return it to the feed. Leave the change line out (`amend --change-kind none` removes one)".
- An old correction that raises the priority prints the NOTE of v4.162 ("if the world changed and not the entry, this is an update"). An update of an old entry needs its line as before.
- `apply` now fixes the record's `at` when it plans, and writes that same moment. Before, it judged one moment and wrote a later one, which could differ at the limit.
- Tests: `test_a_correction_returns_only_an_entry_of_the_last_thirty_days` (29 days, 31 days, exactly 30, 30 days and one second, a lowered priority inside and outside, each through `add`, `amend`, a typed record and a committed record), `test_the_age_limit_leaves_updates_and_raised_priorities_alone`, `test_apply_takes_the_line_of_a_correction` (extended by an entry of 31 days), `test_the_gate_refuses_the_line_of_a_correction_on_an_old_entry` (end to end in a git store).
- `test_diff_names_changed_fields` lost the line T4b had added, because its entry is from May.

Replay over the 266 reader-facing corrections since 2026-10-01, before and after states from a scratch clone, 0 without a before state:

| | Without the limit | With 30 days | Most on one day with it |
|---|---|---|---|
| since 2026-10-01 | 80 (T4b's number) | **9** | 5 (10-11) |
| since 2026-10-26 | 17 (T4b's number) | **2** | 1 |

- 10-21 (31 before) and 12-20 (8 before) fall to 0.
- The two since 10-26: Fortinet hardening release (11-15, 23 days old), Node2Shell (11-08, 15 days old).
- **For the operator:** the limit keeps out 15 of the 17 corrections the first question was about, not only the review days. Ages of the 15: 30 (a few hours past the limit), 31, 39, 47, 71, 93 to 217 days. Other limits, since 10-01 / most on one day / since 10-26: 45 days 13 / 6 / 5, 60 days 15 / 6 / 6, 90 days 20 / 9 / 7. I built 30 as decided.

## 2. `fire_review.py`, `updates()`. Shipped

- A `correction` with a `change` block passes, `internal` records and quiet corrections stay out. The type stands in the line: `- returned [correction, action] <id> (high): <line>`, and for an update `- returned [update, fix] ...`. The count reads `2 returned to the feed, 1 of them corrections, 1 quiet`.
- Test: `test_updates_print_with_their_change_lines`. Real store since 12-20: 5 returned and 1 quiet, all updates.

## 3. What else assumes that only an update carries a line

No tool breaks. `claim_ledger._record_claim` (`:213`), the IOC scan and the reader-text scan of the gate read `change` on every type. `content_model` accepts it on every type.

`content_model.entry_activity_ts` now takes the `at` of a returned correction. Its tool callers do the right thing with it:

| Caller | Effect of a returned correction |
|---|---|
| `build_prior_coverage.py:81` | the entry re-enters the 14-day index. `last_development` still names updates only, which is right |
| `check_run.py` dedup window | same window as the index |
| `coverage_lookup.py` `check` | `last activity` shows it |
| `lookup.py`, `recall_check.py` | newest first, `--since` finds it |

An old correction has no line, so it moves nothing there, as in v4.162.

Places that still read `updated_at` or `type: update` on purpose or without harm, none in my files:

- `coverage_lookup.py:311` ("dated after its last update"), `revision_watch.py:503` and `:576`, `claim_ledger.py:857` and `:869`: a correction is no development. Right as they are.
- `threat_records.py:638`: orders hits by `updated_at`. Harmless.
- `coverage_lookup.py:810`: the comment says "newest activity first", the code sorts and prints `updated_at`. Small mismatch, see below.

## Needed elsewhere

1. `prompts/CHANGELOG.md`, the two placeholders: `@@C26@@` is **2 with it**, `@@C01@@` is **9 with it, at most 5 on one day**.
2. `docs/adr/0060`, the placeholder `@@COUNT@@` in Consequences: "With the limit the rule would have returned 9 entries since 2026-10-01, at most 5 on one day, and 2 of the 17 since 2026-10-26."
3. `tools/build_prior_coverage.py`, module docstring: "OR its `updated_at`, which only a non-internal `update` record moves" becomes "OR its last activity (`content_model.entry_activity_ts`), which a non-internal `update` moves, and a correction that returned the entry". And "while a correction or improvement alone does not re-enter it" becomes "while an improvement or any other correction does not re-enter it".
4. `tools/coverage_lookup.py:810` and `:812`, optional: `cm.entry_activity_ts(e) or ""` in place of `e.get("updated_at") or e.get("discovered_at") or ""`.
5. `prompts/quality-audit.md` item 16, where it names the updates that returned: "and the corrections that did".

The other texts (`docs/pipeline.md`, 0060, `check-run-fixes.md`, both prompts) already state the limit as built, and the constant's name and place are right.

## Surprises

- `tools/test_publish_run.py` is flaky (3 failures in 8 runs, gate runs included), and `tool-tests` of the gate fails with it. The failing test, read in one of the three: `test_a_run_without_a_critical_finding_says_so_and_a_dead_publish_is_named`. Two `_live(r, "ok")` calls follow each other. When both fall into the same second, the second amendment changes nothing, the tool prints "working tree clean", and the assertion on "amendment pushed" fails. Fix in the test: drop `and "amendment pushed" in out`, or let a second pass before the second call.

Scratch `/tmp/pr-T4c` deleted. No new command, config key or top-level path.
