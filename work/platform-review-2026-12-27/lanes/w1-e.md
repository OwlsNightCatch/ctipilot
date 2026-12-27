# Lane w1-e: Danfoss correction (1.1) and Microsoft IIS (1.7)

> **Commander's note, 2026-12-27:** the Danfoss record this report describes was not kept. The entry file and `state/coverage_backlog.md` were restored, and item 1.1 is deferred to a fire or an audit (see `ledger.md`). The registry part (1.7) stands.


Done 2026-12-27. One point is open for the commander: the run id of the record raises a gate warning.

## 1.1 Danfoss

**State before.** Not corrected. The last commit on the entry was `db2875b84` (audit of 2026-11-29), its last record 2026-11-29T14:50:36Z.

**Written.** One `correction` record at 2026-12-27T09:58:05Z on `entries/2026-08-28/claroty-danfoss-ak-sm-800a-code-of-the-day-rce.md`, run id `2026-12-27-platform-review`, fields `actions, body, cves`, no change line, written with `entry_record.py apply`.

- Action: the target is software 5.5.2, not "R4.3.1 or later". It still says to keep the unit off the internet.
- Takeaway: 5.5.2 closes CVE-2026-129713. 37 words before, 41 now (bound 40, inside the margin).
- `cves[]`: new row for CVE-2026-129713, with the values of the row in the October entry.
- A dated Correction section. `updated_at` did not move.

**Source.** The Danfoss page was not read today. `extract --fresh` failed: the sandbox does not resolve `www.danfoss.com`. No raw page body is on this machine. The record rests on the passage as committed evidence of fire `2026-12-23T0355Z-intel`: "This vulnerability bas been fixed in Danfoss AK-SM 8xxA Series software version 5.5.2." and "22 December,2026: Update".

- `revisions.json:213` (the tool's own line diff of the page)
- `findings.S1.yaml:34` (also "version 5.4.0 and earlier")
- `verification.iter1.s5.claims.yaml:18` and `verification.iter5.s3.claims.yaml:13` (verdict ok)

**Left as it was.** The Exposure line names only the three CVEs of 2025. It does not say that 5.4.0 and earlier is exposed to CVE-2026-129713. The source date stays 2026-11-20, as in the October entry. The brief limited the change to the action, the takeaway and the CVE row.

**Type.** The fix was stated on 22 December, after the entry's last record. By `cti-run.md` § "Updating an existing entry" step 2, a new patch is an `update`, which would need a change line and return the entry to the feed. The brief and the backlog row ask for a `correction`, and the tool and the gate accept it.

**Backlog.** The row moved from Open to Struck in `state/coverage_backlog.md` ("~~recorded~~ on 2026-12-27 as a correction record on ..."). Open is now empty.

### Open: the run id does not resolve

No entry carried a session id before. Earlier operator sessions that changed entries used an `-audit` id with a run record (example `2026-08-28T1500Z-audit`). The tool takes `2026-12-27-platform-review`, but `check_entry_updates` (`tools/check_run.py:1781`) looks the id up among the run records.

- `--all`: 1 WARN now, so the goal of 0 warn is missed.
- Run scope, read from the code and not run: a FAIL for any later fire or audit that updates this entry. Today's audit could be the first.
- The site copes: `run_link` in `site/build.py:5255` prints an unknown id as plain text.

Ways out:

1. Recommended: let `check_entry_updates` also accept an id of the form `YYYY-MM-DD-platform-review` when `docs/audits/<id>.md` exists, with a test in `tools/test_check_run.py` for both cases (report present, report missing), and one sentence in `docs/pipeline.md` § Entry lifecycle. The warning ends when the report of this build exists. Until then a stub of the report is needed on the tree.
2. An acknowledgment in `state/warning_acknowledgments.json`. It silences the WARN only, not the FAIL in run scope.
3. A run record of kind `audit` for this session. Not advised without a check: it would claim verification passes that did not run, and tools that select runs by kind `audit` would count it.

## 1.7 Registry

`product:microsoft-iis` is canonical: it is the key entries use in `entities[]`, it holds the older `first_seen` and it is the target of the COLDSTART relation. `product:microsoft-internet-information-services` is a tombstone with `merged_into: "product:microsoft-iis"`. Its name is now an alias of the canonical record. It had no aliases and no relations, and no relation pointed at it. No entry names the tombstone key, so no entry needs a change.

Effect, resolved over all entries: before 6 and 4 entries on two keys, after 8 on one key (2 entries carried both).

Not touched: `product:microsoft-windows-server-http-sys-iis` ("Microsoft Windows Server (HTTP.sys/IIS)"). It names the Windows Server component and is used beside `product:microsoft-iis` in the NemesIIS entry.

## Checks

- `check_run.py --all --fast`: exit 0, `summary: 34 pass · 3 warn · 0 fail · 30 acknowledged`. The three are the run id above and two "skipped (--no-build-tests)" lines that `--fast` causes.
- `state_edit.py check`: `state/cves_seen.json: canonical`, `sources/sources.json: canonical`, exit 0.
- `sync_products.py --check`: `ok · 1115 product entities (0 new) from 1166 affected_products[] spellings across 722 entries`.
- `test_sync_products.py` 8/8, `test_state_edit.py` 15/15, `test_coverage_lookup.py` 25/25.
- `validate_registry`: 0 errors before and after.

The gate ran on the shared tree while other lanes had uncommitted edits in `tools/check_run.py`.

Skills: none. The one gate warning had a visible cause, so `engineering:debug` was not needed.
