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

Changed: `tools/vuln_engine.py`, `tools/vuln_sources.py`, `tools/vuln_feeds.py`, `tools/vuln_rows.py` (one function `readable`, the header), `tools/vuln_stream.py`, `tools/vuln_history.py`, `tools/merge_state.py`, `tools/vuln.py`, `tools/publish_run.py` (one line), `tools/test_vuln.py`, `tools/test_vuln_rows.py`, `tools/test_vuln_feeds.py`, `tools/test_publish_run.py`, `docs/adr/0082-...md` (filled, accepted), `docs/adr/README.md` (by `adr.py index`), `docs/pipeline.md` (the tree, the table of stream files, a new subsection "Facts of a CVE" after "Vulnerability rows", one row and one sentence in "CVE history"), `docs/vulnerability-layer.md` ("The facts beside the row", one paragraph in the history, one sentence).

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
