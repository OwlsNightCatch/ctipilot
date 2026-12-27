# Lane w3-trial: one trial fire through the new stream

Run `2026-12-27T1233Z-intel` in a scratch copy of the working tree. No research agents, no verifier.

## Result

- Full gate with `--pre-verify` (suites on): 76 pass, 5 warn, 0 fail. `rule-admissions`, `stream-leads` and `drop-reasons` pass.
- Full gate without `--pre-verify`: 74 pass, 2 warn, 4 fail. Three fails are the missing verifier block. The fourth was the copy: it lacked `.git/info/exclude`, so `test_fork_sync.py` saw two local files. With the file in place the suite passes 29 of 29.
- The five warnings are all shortcuts of the trial: three on the verifier block, `essential-coverage` (S1 to S4 did not run) and `source-urls` (sandbox).

## How the input was made

The cursor alone, set back four days, gave 0 due findings and 0 leads, because the seeded rows stood on file. I also removed the 22,983 rows with `seen` from 2026-12-20 on. So the counts below say nothing about a normal fire.

## What ran

| Step | Outcome |
|---|---|
| `stream` | 2,433 records, 3 due findings, 35 leads shown, 29 carried over. GitHub's used-up limit was a source line |
| Argo CD, `due-3ba8837a` | new entry with the block |
| MongoDB Ops Manager, `due-081de985` | `covered` refused with the missing CVE named, then an `update` with the block |
| Mitel MiCollab, `due-6577e871` | `wait` |
| `mismatch` (second copy, on the MongoDB finding, for the mechanics only) | became lead L36, dropped, not raised again |
| Leads | 28 dropped, 2 `carried`, 5 covered |
| `stream-close` | exit 1 while something was open, then exit 0. A second call wrote 0 row files |
| `watch`, then a second `stream` | the waiting finding came back once, all 36 carried CVEs once, one new CVE from the watch, no dropped or covered CVE. Both written findings stayed settled |
| `publish_run.py close` | ran. `push` was not run |
| Site build | no warning. The rule line stands on both entries. `/vulnerabilities/` shows the Argo CD CVE as published with a link to the entry |

The Argo CD and MongoDB pages were read with `curl`, because `fetch_source.py` resolves names itself and the sandbox has no DNS. The CVE to advisory mapping came from the stream's rows.

## Findings

1. **`site/cve_stream.py:723`, `rule_admission_html`.** An entry that triage published and that a later update gave the block reads "Admitted by the entry rule, not by triage". That is false for the MongoDB entry of 2026-12-26. Fix: when a record in `updates[]` names `rule_admission` in `fields`, print "Extended on <date> by the entry rule" with the reason. Add a test for an updated entry.
2. **`tools/check_run.py:7574`, `check_drop_reasons`.** It reads the notes and `triage.json`, not the notes of `stream-drop`. I dropped 27 leads, all 9.0 or higher and reachable without a login, with "patch cycle, no exploitation reported". Nothing asked, although `prompts/cti-run.md` Phase 2 item 8 calls that reason not enough. The site prints the sentence. `stream-drop` is older than this wave. Fix: feed the `dropped:gate` notes of `cve-stream.json` into `_generic_critical_drops`. That function also needs an unauthenticated mark, which the row's `way` (`NN.`) gives.
3. **`.claude/agents/cti-research.md:211`.** It asks for a ledger row `cve-stream` and names no transport. With `probe`, the word of the next bullet, `findings_close.py` refuses the file ("the planner made none"). `cve-record` passes. Fix: name `transport: cve-record` there, or let `unread_probes` accept `cve-stream`.
4. **`prompts/rule-admitted.md`, item 5.** The four Argo CD advisories print "No known CVE". The text does not say what to cite for the CVE id then. Fix: one sentence that allows the cve.org record for the id, which `CLAUDE.md` limits to a fixed version or a workaround today.
5. **Small, `site/cve_stream.py:105`.** A due finding that waits is labelled "Open lead" beside "Will be published, the entry rule admitted it".

## Not tested

- `kev_window_diff.py`, the feed probe and the revision watch could not read (no DNS), so the mark `also_kev_window` is untested.
- No due finding was exploited, so rule `exploited` and its change line are untested.
- Research agents, verifier loop, `push`, `live`.
