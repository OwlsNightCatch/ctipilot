# Done: stream `facts` (Part 1)

Nothing is committed. `git status` shows no change under `state/`, `entries/`, `runs/` or `retros/`. No command that writes pipeline state was run.

## Read this first

- **`tools/publish_run.py` is changed, and the brief did not name it.** `FIXED_PATHS` got `"state/cve_facts"`, one line. Without it a fire writes the facts and never commits them, and the tree stays dirty. `tools/test_publish_run.py` got the matching assertion (38/38 pass). Take it or revert it, but then a fire must stage the folder another way.
- **Three places still do not know the store or the new event. I did not touch them:**
  - `site/cve_history.py`: `WHAT_WORDS`, `_ORDER` and `WHY_WORDS` have no `weaker`. The site does not fail on it (checked: the event sorts last in its minute, the heading reads "Weaker", the reason is printed as the raw word). A CVE with `weaker` events alone gets the state `named` there. The site stream has to decide what such a CVE shows.
  - `CLAUDE.md` § Branching: the list of shared state files that `merge_state.py resolve` handles does not name `state/cve_facts/`.
  - `docs/architecture.md` (state table, tools table) and `docs/operating.md` (the line about auto-resolved paths) do not name the store or `tools/vuln_facts.py`.
- **D8 widens what ADR 0050 says.** 0050 says the history holds CVEs that a rule raised or a fire dropped. A `weaker` event is written for any CVE with a row. 0050 is accepted and I did not edit it. Whether that needs an amending record is the coordinator's call.

## Files

New: `tools/vuln_facts.py` (337 lines), `tools/fixtures/vuln/facts-records.json` (six raw records, 88 KB), `tools/fixtures/vuln/facts-kev.json` (three listings in the catalogue's shape).

Changed: `tools/vuln_engine.py`, `tools/vuln_sources.py`, `tools/vuln_feeds.py`, `tools/vuln_rows.py` (one function `readable`, the header), `tools/vuln_stream.py`, `tools/vuln_history.py`, `tools/merge_state.py`, `tools/vuln.py`, `tools/publish_run.py` (one line), `tools/test_vuln.py`, `tools/test_vuln_rows.py`, `tools/test_vuln_feeds.py`, `tools/test_publish_run.py`, `docs/adr/0084-...md` (filled, accepted), `docs/adr/README.md` (by `adr.py index`), `docs/pipeline.md` (the tree, the table of stream files, a new subsection "Facts of a CVE" after "Vulnerability rows", one row and one sentence in "CVE history"), `docs/vulnerability-layer.md` ("The facts beside the row", one paragraph in the history, one sentence).

Not changed: `ROW_KEYS`, `FILE_MAX` of the rows (4 MiB), any row, `.gitignore`.

## The decisions, and where each is built

| | Where |
|---|---|
| D1 store beside the rows | `vuln_facts.py`: `FOLDER`, `root_of`, `write`, `pick`, `line_of`. The file name is `vuln_rows.path_of(row)`. `FILE_MAX = 16 << 20`. `write` never raises and returns what it did not write. `vuln_stream.write_facts` wraps it once more. The merge: `merge_state.merge_cve_facts`, `CVE_FACTS_RE` |
| D2 no day constant | `vuln_facts.changed`: a line is written when its row is in the rows to write and was not on file, or when a line is on file and differs. Test `test_a_row_from_before_the_facts_never_gets_a_line_and_a_row_with_a_line_keeps_it_current`: an old row changes, its row file changes, the facts store does not hear of it |
| D3 every new row has a line, `unstated` | `vuln_facts.build`, `vuln_stream.rows_of` (a line for every row it makes). `vuln_facts._shape` and `check` hold the rule "`cvss` or `cvss` in `unstated`" |
| D4 no date on a score | `vuln_sources._stated_of`, `vuln_facts._scores`: no key for it exists |
| D5 the cut 50, 50, 50 | `vuln_sources.PRODUCTS_MAX`, `CPES_MAX`, `vuln_engine.STATED_MAX`. `cut` on the line counts the products left out. A cut range list sets `ranges_complete: false`. A cut CPE list has no mark, as D5 names none |
| D6 `ranges_complete` | `vuln_engine.stated_entry` and `stated`, beside `_Range`. They compare nothing and parse no version. `default` is kept |
| D7 `kev`, `links`, no new status word | `vuln_sources.kev_row` (`due`, `ransomware` as the catalogue writes them), `vuln_facts.build` and `with_listing`. `links.kev` is the reference in CISA's part of the record, `links.ref` the references tagged `exploit`, three at most |
| D8 `weaker` | `vuln_history.weaker`, `WEAKER`, `ORDER`, `stream_events`. `vuln_stream.lesser` and `read` (`out["weaker"]`), the stream file of a fire and the document of the watch carry it. `merge_state.HISTORY_ORDER`. See below for the old code |
| D9 left out | No EPSS, no `cpeApplicability`, no `unaffected` entry, no converted CPE name, no built address in a line. No backfill |

**KEV details without a new listing** reach the line through `vuln_facts.changed`: with the catalogue read, every line on file whose flaw is listed, or that holds `kev`, is compared with the catalogue, also when no read makes its row again. The test changes a due date on a flaw whose lead is closed, and fails when that pass is taken out.

**Text from outside.** `vuln_sources`: `CPE_NAME`, `PACKAGE`, `PURL`, `SEVERITY`, `VECTOR`, `address`, `fits` (pattern and length), `name`. `vuln_engine.stated_version` (one token, 80 characters, a digit, no wildcard). The whole line goes through `vs.safe`, so a string in the shape of a key is masked.

**Write order.** `close`, `watch` and `seed` first ask `vuln_rows.readable` (a damaged row file still moves nothing, the existing test holds), then write the facts, then the rows. After a crash between the two the next read finds the row missing, makes it again and writes the same line.

**The fire carries its lines** in the file it has, `work/<run-id>/cve-rows.jsonl`, as `{"facts": <file>, "line": {...}}` after the rows. Git ignores that file already, so `.gitignore` is untouched.

## The old code and `weaker` (D8)

Every merge runs the copy of `tools/merge_state.py` in the working tree, as a subprocess, after `git merge` has updated the files that do not conflict:

- The workflow `auto-merge-claude.yml` checks out `main` and merges the branch. Once this change is on `main`, the tool there knows `weaker`, whatever code the branch started on.
- A fire's `publish_run.sync` merges `origin/main` first and then calls `merge_state.py resolve` as a subprocess. New code and a history with `weaker` arrive in the same merge. `publish_run.py` imports neither module in its own process.
- The watch runs on a clone of `main`.

Old code never writes `weaker`, and a tree with old code never holds a history with it. So adding the kind to `vuln_history.ORDER` and `merge_state.HISTORY_ORDER` is enough. The selftest merges a `weaker` event of a watch and of a fire in both directions, and still refuses a kind that nobody knows. Not proven by a test: a real fire across the change. The argument is from the code of the workflow and of `publish_run.py`.

Readers that ask "does the history know this CVE" use `vuln_history.decided` now (the events without `weaker`): the test for a fire that broke off, the `exploited` event of a covered lead, and the KEV block of the state file. A CVE with `weaker` alone has the status `tracked`.

## The fork manifest

`config/fork-manifest.yaml` has `path: "state/"`, class `instance`. `Manifest.cls("state/cve_facts/2026/2026-12-31.jsonl")` gives `instance`, the same as for a row file. No new line is needed. `deploy-site.yml` watches `state/**`, and `vuln.py watch --paths` names the folder for the watch job.

## Commands

```
python3 tools/test_vuln.py          135/135 passed
python3 tools/test_vuln_rows.py     74/74 passed
python3 tools/test_vuln_feeds.py    34/34 passed
python3 tools/test_vuln_known.py    32/32 passed
python3 tools/merge_state.py --selftest   merge_state selftest: all checks passed
python3 tools/test_fork_sync.py     29/29 passed
python3 tools/adr.py check          83 records, 0 problems
python3 tools/vuln.py check         exit 0. "The rows: 25655 rows in 90 files, from 2026-11-27 on"
                                    "The facts: no line yet in state/cve_facts. The next read writes one for each row that is new, and a row without a line says nothing"
```

Also run: `tools/test_merge_state.py` 19/19, `tools/test_publish_run.py` 38/38, `tools/test_prompt_commands.py` 8/8, `site/test_cve_pages.py` 193 of 193, `check_run.py --all --fast` 0 fail. `site/test_build.py` was not run.

The tests cover every case the brief lists. Four of them were checked the other way round: with the behaviour broken in process, the test for the old row, for the KEV details and for `weaker` fails, and the rows survive a facts writer that raises.

## Sizes

The fixtures, one line each as written: two scores with KEV 1,475 bytes, no score 216, 300 products 8,171 (50 kept, `cut` 250), 300 ranges 5,646 (50 kept), odd fields 457, words and changes 820.

A dry run over the local cache of the CVE list, read only, nothing written: 32,268 records, no exception, no record without a line. The thirty days of the measurement (20,914 records): mean 841 bytes, median 520, 95th 2,166, largest 16,041. The largest day (2026-12-08) is 4.12 MiB, against the 16 MiB mark. The measurement expected 878 and 5.00 MiB, so the record's numbers are on the safe side. Over the whole cache the largest line is 22,157 bytes, an older record. No CPE name of the 29,107 failed the pattern: all that were left out fell to the cut or stood twice. 1 of 5,028 package URLs and 1 of 16,373 package names failed their pattern.

## Not done, or not proven

- No backfill, by decision. The store is empty until the first fire or watch on this code. Rows on file today never get a line.
- A fire whose `stream` ran on the old code and whose `stream-close` runs on the new one writes its rows without lines. Those rows then count as rows from before.
- A row whose facts file passed 16 MiB, or whose record `trim` could not take apart, has no line for good. The read says so (`FACTS NOT WRITTEN`, a line in `holes`).
- A row built from marks alone (an advisory without a CVE id, a flaw only the catalogue names) has `unstated: ["affected"]`, although the mark names a product. The brief says "the products of the record", so the mark's name stays on the row only.
- When a record was not read and a vendor's feed changes its own score, the old score of that feed stays on the line until the record is read again. EUVD's is replaced.
- `vuln.py replay` was not run against the network. Its tests pass, and it builds no lines.

## Open questions

1. Does the `weaker` event for a CVE that no rule raised need a record that amends 0050?
2. What does the site show for a CVE with `weaker` events alone, and which words does it use for the three reasons?
3. A cut CPE list is not marked anywhere. Is that wanted, or should the product say so?
4. Should `fixed_versions` repeat the upper bound of a range? It follows the design of the gap report and is 12.5% of the bytes of a product.

## Fix round

On the tree of `d5ee62c93` with the other streams' uncommitted work beside it. Nothing committed, pushed, stashed or reset. No command wrote under `state/`.

### A. After the merge

1. The record is 0084 in `tools/vuln_facts.py`, `docs/pipeline.md`, `docs/vulnerability-layer.md` and this file. Line 190 of the guide keeps main's 0082. No test named the number.
2. Everything was run again on the merged tree, see the table.

### B. The review

| Item | What was done |
|---|---|
| 1 (M1) | `merge_cve_history` takes the `weaker` event of a watch and that of a fire for one only with the same reason on the same day. The selftest has three cases (another reason on another day, another reason on the same day, the same reason on another day), each in five arrangements of base, ours and theirs. With the old line the cases fail. |
| 2 (M2) | A product carries `cpe_cut` and `ranges_cut`, each only where the cut left something out. `ranges_complete` stays false on a cut range list and is not touched by `cpe_cut`. The line-level `cut` stays. **Added beyond the order:** `versions_cut` for the list of single versions, which is cut at 50 as well. It is the most frequent of the three (52 records of the thirty days, against 9 and 5). `check` refuses a count that is zero, no number, beside a list shorter than 50, or beside `ranges_complete: true`. |
| 3 (M3) | `site/cve_history.py` and `site/test_cve_pages.py` only. A CVE with `weaker` events alone, which no entry names, has the state `weaker` ("Public status weaker"), with `since` and `reason` of its newest such event. The sentence on a page reads: "Public status weaker since <day>: <reason>. No rule raised the CVE and nothing was decided about it. This is no all-clear." The event has words (`WHAT_WORDS`, the three reasons in `WHY_WORDS`, `_ORDER`, the comment of `data/cve-history.json`). A CVE that an entry names stays `named` and shows the event. `vuln.py history` prints the same first line and ends with "No rule raised it and nothing was decided about it. A weaker public status is no all-clear." `STATE_WORDS` has a fifth word, so the three places in `site/build.py` that index it keep working. Such a CVE gets no page and no index row, as before. |
| 4 (M4) | 0084 has a paragraph on D7 and D8 and says what it amends in 0050. The status line of 0050 is `accepted, amended by 0084`. `adr.py index` and `check`: 84 records, 0 problems. |
| 5 (D27) | `ve.stated_entry` keeps the range of an entry with `changes[]`. One change to `unaffected` at the `lessThan` of the entry: clear. Every other shape: the range of the entry's own bounds, and the product is not complete. An entry whose bounds are no plain versions gives no range, as before. In the thirty days 1,850 affected entries carry `changes[]`: 1,409 are clear, 336 keep their range and are not complete (32 of them have the open end `*` with a fix inside), 105 give no range. **47 records (0.22%) still lose such a range**, down from 1,574 (7.5%). |
| 6 (D28) | Built as proposed, with one change. `vfa.Since` reads the first day from the store while the read picks its rows and lines, so no file is read twice. `vfa.changed` gives a row first seen on or after that day its line when the row is made again. **The change:** only in a read that reads its record. A fire judges its carried leads again without their records, and a line made then would say `unstated: cvss, affected` of a flaw whose record states both. A test found this. `vfa.owed` gives `check` the first day, the rows that are owed a line, and the lines that do not hold the score of their row (a newer line that could not be written). `check` prints them as words and still ends with 0: no file is wrong, and nothing can repair them but a read. Nothing smaller was found: a list of owed ids in `state/cve_stream.json` needs a merge rule of its own. |
| 7 (D29) | 0084 has the number and the method once, and the reopen mark is 350 MB (one file 16 MiB). My count is 273.5 MB, not 279: see the sizes. |
| 8, S2 | 0084 and both docs say that the longer line can be the older one, and that a KEV listing is not touched by it. |
| 8, S4 | The words are fixed in both docs and in `status`: `affected` in `unstated` means that the author's part names no product or the record was not read. The products of another party are still not read. |
| 8, S5 | `added` and `due` of a listing go through `_day` where the facts take them. A day that is none is left out, the rest of the listing stays. `kev_row` is unchanged, because the stream compares its `added`. |
| 8, S6 | The docs say the bound (60 and 80 characters, as on the row). Not raised: the row and the naming table read the same cut names. |
| 8, S7 | A `versionType` that is no plain word makes the entry unclear. The range stays without a scheme. |
| 8, S8 | **Built, and it reverses a case of round 1:** the facts merge leaves out a line that cannot be read and reports it, as the writer does. The row is then owed a line and `check` names it. A facts file can no longer stop a merge. If the coordinator wants the stop back, it is one function (`_fact_lines`). |
| 8, S9 | 0084: the 16 KB are the longest line of the sample and no bound, a record at every bound gives about 1.5 MB, 13.2% in place of 15.7%, 70.2% of the records have every product complete. |
| 8, notes | A version that the guard masks makes its product not complete. `check` names every file under the store that is no file of it (`.tmp`, `.txt`, a deeper folder). The message of a healed file says what happened. "Not in a line" names `platforms`, `modules`, `programFiles`, `programRoutines`, `repo` and the other parties' products. |
| 9 | One clause in `CLAUDE.md` § Branching, three places in `docs/architecture.md` (the step, the state table, the tool table with `vuln_facts.py`), one in `docs/operating.md`. No prune or check tool lists state paths one by one. |

### C. The commands

| Command | Last line | Exit |
|---|---|---|
| `python3 tools/test_vuln.py` | `135/135 passed` | 0 |
| `python3 tools/test_vuln_rows.py` | `76/76 passed` | 0 |
| `python3 tools/test_vuln_feeds.py` | `34/34 passed` | 0 |
| `python3 tools/test_vuln_known.py` | `32/32 passed` | 0 |
| `python3 tools/merge_state.py --selftest` | `merge_state selftest: all checks passed` | 0 |
| `python3 tools/test_merge_state.py` | `19/19 passed` | 0 |
| `python3 tools/test_publish_run.py` | `38/38 passed` | 0 |
| `python3 tools/test_fork_sync.py` | `29/29 passed` | 0 |
| `python3 tools/adr.py check` | `84 records, 0 problems` | 0 |
| `python3 tools/vuln.py check` | "The facts: no line yet in state/cve_facts. The next read writes one for each row that is new, and a row without a line says nothing" | 0 |
| `python3 site/test_cve_pages.py` | `203 of 203 checks passed` | 0 |
| `python3 tools/test_prompt_commands.py` | `8/8 passed` | 0 |
| `python3 tools/check_run.py --all --fast` | `summary: 37 pass · 3 warn · 0 fail · 16 acknowledged` (the warnings are a run record of the audit and the two skipped test groups) | 0 |
| `git status --short -- state entries runs retros` | prints nothing | 0 |

`site/test_build.py` was not run: `site/build.py` and its neighbours hold the half-done work of two other streams.

Three mutations of the owed rule (without the record condition, without the rule, without the guard for a withdrawn row) each fail `test_a_line_that_was_not_written_is_owed_named_and_written_when_its_row_is_made_again`.

### The sizes

Read-only over `.cache/vuln/days/cvelist.git` with the code as it stands: 32,268 records, 31,900 lines, none without a line, no exception, no line that `check` would refuse, and no line that lacks the score of the row built from the same record.

| | |
|---|---|
| Lines of the thirty days 2026-11-27 to 2026-12-26 | 20,914 |
| Mean line | 846 bytes (841 before the fix round) |
| Median, p95, p99 | 520, 2,166, 4,088 |
| Largest line of the thirty days | 16,041 bytes (`CVE-2026-143951`) |
| Largest line of the whole copy | 22,157 bytes (`CVE-2026-11332`) |
| Largest day | 2026-12-08, 4.14 MiB |
| Older records that changed (published before 2026-11-27) | 10,879 lines, mean 2,211 bytes |
| 12 months | 365 × (700 × 846 + 71 × 2,211) = 273.5 MB |
| Records with every product complete | 70.2% (64.0% before) |
| Records with `cut`, `versions_cut`, `cpe_cut`, `ranges_cut` | 14, 52, 9, 5 |

The review counts 279 MB with 2,490 bytes for an older line. I get 2,211 for the lines of records published before the thirty days, with the larger lines of this round. The difference does not move the reopen mark.

### The keys

A line: `id`, `cvss`, `kev`, `links`, `affected`, `cut`, `unstated`.
A score: `score`, `version`, `severity`, `vector`, `by`. `kev`: `added`, `due`, `ransomware`. `links`: `kev`, `ref`.
A product: `vendor`, `product`, `vendor_id`, `product_id`, `cpe`, `cpe_cut`, `package`, `purl`, `collection`, `default`, `ranges`, `ranges_cut`, `versions`, `versions_cut`, `fixed_versions`, `ranges_complete`.
A range: `scheme`, `introduced`, and `fixed` or `last_affected`.

A real line (`CVE-2026-86599`). The record has further entries with a wildcard as upper bound (`6.1.*` and the like), so the product is not complete:

```json
{"id":"CVE-2026-86599","cvss":[{"score":8.7,"version":"4.0","severity":"HIGH","vector":"CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:N/VI:N/VA:H/SC:N/SI:N/SA:N","by":"cna"}],"affected":[{"vendor":"RTI","product":"Connext Professional","package":"connext_professional","purl":"pkg:generic/connext_professional","default":"unaffected","ranges":[{"scheme":"custom","introduced":"7.4.0","fixed":"7.7.0.2"},{"scheme":"custom","introduced":"7.0.0","fixed":"7.3.1.8"}],"fixed_versions":["7.7.0.2","7.3.1.8"],"ranges_complete":false}]}
```

`CVE-2024-32122` (58 CPE names in the record) now has 50 names and `"cpe_cut":8`.

### Left

- **An owed line waits for the next change of its record.** Nothing reads a record again only for its line, so a row whose record never changes stays in the list of `check`. An active retry would add the owed ids to the records a read asks for, with a bound. Not built: it changes what a read reads, and nobody ordered it.
- **The products of another party in a record are not read** (3.3% of the records, 131 with CPE names). Reading them needs a key for who gave a product.
- **A range with a fix inside is wider than what is affected** (336 entries of the thirty days). The line says so with `ranges_complete: false` and `fixed_versions`. The 32 with an open end and one fix inside could be read as a range to that fix. D27 says to keep the entry's own bounds, so I did.
- **Path lists of other streams that do not name the store:** `prompts/cti-run.md` (the tree near line 220, the heading near 718, "What it stages" near 915) and `site/README.md` (the tree near line 144). `site/README.md` and other docs of the site may list four states of `data/cve-history.json`: there are five now.
- **`decisions.md` D5** still says that the cut bounds the longest line at 16 KB.
- Not changed, from the notes of the review: the CVSS version comes from the vector before the key, an address with a name and password in it passes as on the row, a merge checks no size, a KEV catalogue that comes short but above 1,000 rows writes `weaker` events, two fires that see one removal leave two events.
- The four open questions above: 1, 2 and 3 are answered by this round. 4 (`fixed_versions` repeats the upper bound) is open.

## Single versions that are ranges

D44, from must fix 3 of `review.site-data.md`. Nothing committed, nothing under `state/` written.

**The rule.** One pattern with a name, `SPAN` in `tools/vuln_engine.py`, asked through `ve.spans(text)`. An item of `versions` may hold two versions when
- the text starts with a digit (after an optional `v`) and a part behind a hyphen or a tilde starts so again (`3.1.9-3.6.3`, `V2.0~V3.1.1`, `2.0-1`, `2024-01-15`), or
- a dotted number stands on both sides of a hyphen or a tilde (`R1.0-R2.5`), or
- the text ends with a sign (`2.2+`, which reads as 2.2 and later. Added by me: 4 real items, the same failure).

Such an item stays in `versions` as the record writes it, and its product gets `ranges_complete: false`. Nothing is split or converted. The bounds of a range are not asked: `2.4.52-1ubuntu4.3` as `lessThan` is the usual case there.

**How I read "the item stays".** Items with white space, a comma, a sign of comparison or `*` never reached `versions`: the text guard refuses them, and their product was not complete before. That stays so. I did not widen the guard to store them.

**To which side it errs.** A revision or a build behind a hyphen (`2.0-1`, `15.5.1-055`, `5.0.109-260603`) and a date with hyphens count as two versions: nothing here can tell `3.5.0-5` from a range to version 5. One version: a pre-release (`1.0-beta`, `0.3.0-beta.1`), a build behind a plus, a letter behind (`16.12.4a`), a date without hyphens (`20250509`, `2026.09.10`), a name in front (`Fuji-16.9.5`).

**The test.** `test_a_single_version_that_may_be_two_stays_as_written_and_its_product_is_not_complete` in `tools/test_vuln.py`: 95 real texts from the local copy of the CVE list (17 ranges in one text, 17 that may be one, 61 single versions of different shapes), the shapes the order names, what never reaches the list, a range bound, and the line of the store. The six items of the five records the review names are among them and are all taken for two.

**The numbers,** thirty days 2026-11-27 to 2026-12-26, read-only over the local copy:

| | |
|---|---|
| Items of `versions` | 15,563 |
| Taken for two versions | 396 (2.5%): 338 with a dotted number on both sides, 58 a revision, a build or a sign at the end |
| **Products that change from complete to not complete** | **353** of 44,275 (32,961 before, 32,608 now), in 340 records |
| Of them with a CPE name, a package or a `product_id` | 11 |
| Records with every product complete | 68.6% (70.2% before) |
| The week 2026-12-18 to 2026-12-24 | 71 of 2,427 items, 69 products (the review: 70 of 2,300, 69 products) |
| Whole copy | 566 items, 447 products |

No product moved the other way, and no other key of a line changed. Mean line 846 bytes, as before.

**Docs.** One sentence in `docs/pipeline.md` where `ranges_complete` is defined, one sentence and the share (68.6%) in record 0084, and one clause in the list of `docs/vulnerability-layer.md`, which is this stream's guide. `docs/matching.md` is untouched.

**Commands.** `tools/test_vuln.py` 136/136, `test_vuln_rows.py` 76/76, `test_vuln_feeds.py` 34/34, `test_vuln_known.py` 32/32, `merge_state.py --selftest` all checks passed, `adr.py check` 86 records, 0 problems, `vuln.py check` exit 0, `git status --short -- state entries runs retros` prints nothing.

**Left.** The row of `versions` in the key table of `docs/pipeline.md` still says "the single versions the record calls affected": the order was one sentence. `site/schemas/vulns-facts.schema.json` says "Single affected versions" and belongs to another stream. D44 is not written into `decisions.md` yet.
