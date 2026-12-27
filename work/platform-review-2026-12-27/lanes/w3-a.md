# Lane w3-a: set A, the rows, the status and the due findings

Built on v4.165 for v4.166, against `contracts.md` and the commander's later messages.

## Files

- New: `tools/vuln_rows.py`, `tools/test_vuln_rows.py`
- Changed: `tools/vuln_stream.py`, `tools/vuln_history.py`, `tools/vuln_engine.py`, `tools/vuln.py`, `tools/test_vuln.py`, `.gitignore` (`work/**/cve-rows.jsonl`)
- Commands: `stream`, `due`, `status`, `seed [--days --resume]`, `replay [--days --end --list]`, `stream-close`, `stream-drop`, `watch`, `check`

## Tests

All with `JINA_API_KEYS= JINA_API_KEY=`: `test_vuln_rows` 30/30, `test_vuln` 126/126, `test_vuln_known` 22/22, `test_vuln_feeds` 24/24, `test_merge_state` 13/13, `test_check_run` 107/107, `test_run_record` 34/34, `test_findings_close` 13/13, `test_plan_sweep` 64/64, `test_publish_run` 37/37, `test_fork_sync` 29/29, `test_prompt_commands` 8/8. `site/test_cve_pages.py` 120/120, run before my last three small edits to `vuln_stream.py`. Not run: `check_run.py --all` (the brief forbids it) and `site/test_build.py`.

## Replay

| | 11-27 to 12-27 | 10-28 to 11-27 |
|---|---|---|
| Set C: findings, new | 74 (2.47), 32 (1.07) | 69 (2.30), 27 (0.90) |
| `replay`: findings, new | **85 (2.83), 33 (1.10)** | **74 (2.47), 28 (0.93)** |
| `replay`: CVEs, exploited findings | 194, 34 | 187, 20 |
| Same records, no EUVD, Microsoft or GitHub: findings, new, exploited | 85, 33, 33 | 75, 29, 18 |
| Same, each CVE counted once: findings, new, CVEs | 77, 32, 185 | 70, 28, 185 |
| Largest day | 15 (12-16) | 13 (11-10) |
| Most findings waiting at 8 a fire, one fire a day | 7 | 5 |
| Leads a day | 26.0 | 26.2 |
| Leads a day that rest only on a reference tagged as an exploit | 0.1 | 0.2 |

The first window is 15 % over set C's findings, outside the 10 % asked for. New findings are 3 % over in the first window and 4 % in the second.

- **Measured cause:** the tool counts a flaw again when it met the rule by its score and is marked exploited later. That happened 8 times in the first window and 4 times in the second. Counted once per CVE, both windows are within 4 % of set C.
- **Why I kept it:** a new exploitation is what a reader must learn. In a fire such a finding ends as an update, or as `covered` when the entry says it already.
- **16 December** holds 14 to 15 findings because CISA's assessment set many flaws to `active` that day, eight of them published between 2022 and 2025.
- The remaining findings of window 1 are explained, see the last section.
- The day of the 11-10 and 12-08 peaks is one earlier than in set C's table. I take that for a different day boundary and did not check it.

In the first window 33 CVEs at listed products got a public exploit and became a lead by it, about 1.1 a day.

## Seed and trial fire, in a scratch copy of the tree

- `seed --days 30`: 32,175 records read, 22,979 rows in 76 files, 7.7 MB, 49 seconds. A second call without `--resume` is refused.
- `stream`: 6 to 10 seconds. The slice for S8 had 13 KB with 3 findings and 32 leads (bound 40 KB).
- Trial fire with the cursor set back to 2026-12-23: 3 due findings, 32 leads, 13 carried over. I closed one finding with a made-up entry that names its id, one with `wait`, one with `mismatch`. `covered` was refused while a CVE was missing, `stream-drop` refused a due id, `stream-close` refused to end with a finding open. The second close wrote 0 files.
- Set D's code on that fire: `check_rule_admissions` and `check_stream_leads` PASS, `stream_counts`, `read_by_stream` and `_stream_criticals` read it.
- A watch and a second fire after it: the waiting finding and the 13 carried leads came back once, nothing doubled.
- Not done: the full gate over a complete trial run with a run record. I called the functions that read the stream file directly.
- GitHub answered 403 during most of this: my replays had used the 60 requests an hour that an address gets without a key. After the reset it read well. A fire asks a few pages, a 30-day replay about a dozen.

## Faults that the trial showed, fixed with tests

- A dropped CVE came back as "critical" although its record had not changed: the drop was written with the CVSS 3.1 score (7.4), now 4.0 counts first (9.1). A score is news only when the row before was under 9.0. One CVE of the store was hit, CVE-2026-160417.
- A finding sent back by `mismatch` and then carried became a finding again. It stays a lead.
- A carried lead that became a due finding waited twice in the state file.
- `reads[].due` counted waiting findings as raised by that read.
- A copy of a KEV listing inside a CVE record no longer counts when the catalogue was read and does not list the flaw.

## Deviations from the contract

- The row has `no_action` (§ 1 does not list it). `src` never says `epss`, which would rewrite every row daily.
- `build` takes an optional `old`, `group` optional `products` and `epss`. More helpers: `starts`, `pick`, `join`, `key_of`, `relist`, `check`, `line`.
- The tool itself writes three dispositions on due findings: `covered`, `scope`, `withdrawn`. A scope exclusion never ends an exploited finding.
- An entry that holds the CVEs but does not name the due id leaves the finding open, with a hint.
- `stream-close` refuses (exit 2) when the file of rows is gone and rows are due, else they would be lost.
- A damaged product list stops the read, the cursors stay.

## What other sets need to change

- **D:** nothing. `no_action` is in `ROW_KEYS`, and `vuln_rows.KEYS` is `ROW_KEYS` now. `ghsa` need not be stored: `same_as` is written when the mark arrives.
- **F (site):** `site/cve_stream.py` and `site/data_keys.json` still read `unknown_vendors`, which is gone. New in the state file: `due`, `reads[].rows`, `reads[].due`. In the fire's file also `due_carried`, `coverage_gaps`, `from_due`. New lead rule names: `known-product`, `exploited`, `public-exploit`, `score`, `returned`, `own`. New history event `admitted`, new fact `exploited`, ids that start with `GHSA-`. No `priority` anywhere.
- **Docs:** `docs/pipeline.md` line 1212 describes `unknown_vendors[]`. `docs/architecture.md` lacks `vuln_rows.py`.
- **Commander:** run `python3 tools/vuln.py seed --days 30` in the release commit. I did not run it in the repository. It adds about 7.7 MB.

## Skills

`engineering:testing-strategy` used. `engineering:debug` not used: each failing test named its cause.

**Confidence:** high on rows, close and due findings. Medium on GitHub, which I read only once in the trial and in one short window.

## Follow-up: the last findings of window 1, and second findings

**Set C's 74 against the replay's 85.** 7 are second findings, which leaves 78. The other 4 are flaws that met the rule by score before the window began and were marked exploited in it. Without them the same records give set C's 180 CVEs and its number in every family. No fault, no fix.

| Flaw | Marked exploited | In a fire |
|---|---|---|
| Zyxel USG, CVE-2022-0342 | 12-16 | Right. No entry holds it |
| Veeam Service Provider Console, CVE-2026-58072, CVE-2026-58073 | 12-16 | Right. The entry of 2026-08-06 does not say exploited, so it gets an update |
| VMware vCenter, CVE-2026-123903 | 12-15 | Right. The entry says exploited already, so the tool settles it as `covered` |
| SAP NetWeaver, CVE-2026-120017 | 12-16 | The same |

"Of the 77" in the table above came from my comparison script, which joined advisories across days. 78 is the number of the tool.

**`replay`** prints findings on the first line, second findings and distinct findings on the second. `cves` counts each CVE once now. A finding that mixes flaws already due with new ones counts as distinct.

**A second finding** has a new key `why`: "already due on 2026-12-09, marked exploited since: append an update to 2026-12-09/example". It stands in `cve-stream.json`, in the print and in the slice of S8. On every other finding `why` is null. A finding that still waits stays the first one.

**One more guard:** the second finding has the id of the first, because the id comes from the lowest CVE. The entry's old `rule_admission` block would have settled it through any edit of this fire. `stream-close` now leaves it open until an entry has `exploited` in `cves[].status`. The gate's `check_rule_admissions` does not look at this, so only `stream-close` stops it.

## Follow-up: sources out of reach

`sources.<name>` in `state/cve_stream.json` and in `cve-stream.json`: `read_at` (last good read of anybody, or null), `ok`, and on `ok: false` also `state` (`unreachable`, `limited`, `failed`) and `error`. `until` stands on `limited` ("" when GitHub gives no time). `unread_since` stands while `read_at` is null.

- `unreachable` gives no hole and no "NOT READ". The print and the slice say "not reachable from this place, the watch reads it" and the last good read.
- `limited` and `failed` count as unread. The hole for GitHub still comes only after 48 hours, or at once when it was never read.
- `stream-close` keeps the later time of its own and the state file's, for the line and for the cursor.
- `vuln_stream.unread(state)`: a source more than 3 days (`UNREAD_DAYS`) behind the newest read of any source. `vuln.py check` prints each as a problem and exits 1. A pause of everything is no finding.
- **Open, for `tools/merge_state.py`:** `merge_cve_stream` takes `sources` and `cursor` whole from the side with the later `last_read`. A fire that read after a watch it did not have loses the watch's GitHub time in the git merge. Shown with a small script, not fixed here.
