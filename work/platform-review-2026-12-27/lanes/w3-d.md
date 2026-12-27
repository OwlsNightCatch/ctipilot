# Lane w3-d: the vulnerability stream, set D pipeline

Built on v4.165 for v4.166, against § 11 of `contracts.md`. While I worked, set A put `tools/vuln_rows.py` and its new `tools/vuln_stream.py` into the tree. My shapes are checked against both as they stood at the end, set A was still editing.

## What changed

- `tools/merge_state.py`: `CVE_ROWS_RE`, `merge_cve_rows`, `join_row`, `in_shape`, `id_order`, `ROW_KEYS`, `join_due`, `mergeable`. `resolve` merges the row files, also when both sides made the file. `merge_cve_stream`: the higher `version` wins before the later `last_read`, `due[]` is joined, `unknown_vendors` goes. `merge_cve_history`: the event `admitted`, `GHSA-…` ids, and an unknown event is refused (it crashed). `join_unknown` and `UNKNOWN_IDS` are gone.
- `tools/publish_run.py`: `state/cves` in `FIXED_PATHS`.
- `tools/plan_sweep.py`: `STREAM_SOURCES`. The EUVD window, its memory, its scope marks and the `euvd` block of `probe.json` are gone. `enisa-euvd` and `github-advisory` are in no slice and are not probed.
- `tools/check_run.py`: `check_rule_admissions` (label `rule-admissions`). Two older checks lived on what left S1 and were repaired, see below.
- `site/content_model.py`: `rule_admission` in `ENTRY_DEFAULTS`, `RULE_ADMISSION_KEYS`, `rule_admission_problems(fm)`, called by `validate_entry`.
- `tools/findings_close.py`: S8 and S9 may close a `due-…` item without a page. A ledger row of S8 may rest on a good read of the stream.
- `tools/run_record.py`: the facts line counts due findings by outcome and those carried. `fill` adds the sources the stream read to `probe.quiet`.
- `tools/coverage_lookup.py`: `check` names the due finding or lead of this fire that holds a CVE. A flaw admitted after a drop reads ADMITTED, not DROPPED. `GHSA-…` ids work.
- `tools/test_fork_sync.py`: `init` removes every row file. The tool needed no change.
- The test file of each.

## The merge of a row

Later `mod` gives text and score, with the vector always from the same side as its score. `src`, `poc` and `exploited.by` add up in the order of § 1. Earliest `seen`, `exploited.since`, `rule_at` with its rule, `gone`. Both directions give the same bytes, and `vuln_rows.write` rewrites none of them (contract test).

## Deviations from the contract

1. **`mod` is a day, so two reads of one day tie.** Then the side that moved from the base wins, unit by unit. If both moved, a fixed order decides.
2. **A score that only EUVD gives survives a later record without a score.** It is a mark, not a word of the author.
3. **An older `version` keeps nothing of its cursor, even when it read later.** It wrote no rows, so the next fire reads that window again.
4. **The gate accepts an id of `due_carried[]`** (set A's list of findings over the bound). Composing one early is no error. It warns only about `due[]`.
5. **The gate also warns when a finding says `entry:` or `update:` and that entry is gone**, because a verifier can drop it after `stream-close`.
6. **The block needs a CVE in `cves[]`** and may stand on any kind of entry, since the entry that covers a flaw can be a `threat`.

## Two checks that would have gone wrong silently

- **`essential-coverage`.** `enisa-euvd` is an essential source. A fire without a lead or due finding spawns no S8, so nobody would have attempted it and every quiet fire would have warned. `fill` now lists what the stream read under `probe.quiet`, and the check counts it. An unread EUVD still warns.
- **The generic-drop check** ("name the precondition") took scores from S1's EUVD window. It reads them from `cve-stream.json` now, old slices included.

## Tests

Keys blanked, no network: merge_state 13/13, plan_sweep 64/64, publish_run 37/37, check_run 107/107, findings_close 13/13, run_record 34/34, coverage_lookup 26/26, fork_sync 29/29. Unchanged and passing: entry_record 43/43, prompt_commands 8/8, claim_ledger 69/69, state_edit 15/15, threat_model 44/44. `site/test_build.py` passed after the new field.

`tools/test_vuln.py` belongs to set A and fails while set A edits. One of its lines tests `vt.join_unknown`, which no longer exists.

## Measured on December's fires (read only)

- S1's slice: the EUVD section was 11,731 of 57,360 characters in the median of the 25 fires that had one, 22.5 percent of all their S1 text, with a median of 32 record lines. It is gone. S1's pool goes from 153 to 151 records, S2 to S4 are unchanged.
- `check_run.py --fast` on the fires of 12-25, 12-26, 12-27 and the audit of 12-20: no message of the new check. The fire of 12-25 has one FAIL, `labelled-lines` on the SEPPmail entry, which this set does not touch. I did not run the gate on a clean copy of HEAD to compare.
- The store has no `rule_advisory` entry, so "pass unchanged" is proved by the existing tests of that check, which I did not edit.
- 3,000 rows on both sides merge in 0.13 seconds.
- Not done: a trial fire end to end. It needs set A finished.

## For the other sets

- **A:** `LEDGER` in `vuln_stream.py` repeats `plan_sweep.STREAM_SOURCES`. Either one is enough. Remove the `join_unknown` line in `tools/test_vuln.py`.
- **E:** the audit has no S8 and no longer gets the EUVD window through S1's slice. `prompts/quality-audit.md` should say where G1 looks instead (`fetch_source.py enisa-euvd window --hours N` still works, or the rows). `prompts/research-missions.md` line 7 (S1's mission) still names EUVD, and it is printed at the top of S1's slice. `prompts/check-run-fixes.md` needs the rows `rule-admissions` FAIL and WARN.
- **F:** the entry page needs a line for `rule_admission`, as `rule_advisory_html` has.
- **G:** `docs/pipeline.md` § frontmatter needs the key `rule_admission`. `probe.quiet` now also holds the records the stream read.
- **Nobody's set:** `tools/entry_record.py` lets a new `rule_advisory` id carry an `action` change line on an entry older than 30 days. `rule_admission` gets no such right. An exploited flaw returns by the kind `exploited` anyway, so I propose no change.

## Skills

`engineering:testing-strategy`. `engineering:debug` was not used: the failing tests were found by reading them.

**Confidence:** high on merge, gate and planner. Medium on the fit with set A until its tests pass and the trial fire has run.

## Follow-up from set A: `no_action` and `ghsa`

`no_action` stands last in `ROW_KEYS`. True on either side wins, unless the side with the later `mod` took it back from the base. On one day either side can take it back. `ghsa` merges as a union, but `vuln_rows.build` never writes it to a row, so it is not in `ROW_KEYS`, and `vuln.py check` would report it as an unknown key. `test_merge_state.py` 14/14, `test_vuln_rows.py` 30/30.

## Follow-up from set A: each source keeps its own last good read

`join_sources` in `tools/merge_state.py` merges `sources` and `cursor` source by source. The later `read_at` counts, with its cursor. `ok`, `state`, `error`, `until` and `unread_since` come from the side that tried later. `from`, `commit` and `commit_date` go with the CVE list. No file says when a failed read was tried, so the time of that side's last read stands for it (`last_read`, or the newest row of `reads[]`). `unread_since` goes once a good read is known.

This holds between two files of one `version`. Against an older version the newer file's sources and cursors stay whole, because the older code wrote no rows for what it read.
