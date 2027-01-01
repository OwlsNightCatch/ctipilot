# Review of stream `facts` (Part 1, commit `744102e0e`, read at `602a3817f`)

Reviewer: an independent pass on 2026-12-31. I did not read `done.facts.md`. I changed no file of
the repo and no state. Scratch stood in `$TMPDIR/ctipilot-dNgn9I`. Line numbers are those of `HEAD`.

## Verdict

**Not ready to land. Four must-fix items, all small.** The store itself is sound: the rows never
wait for it, old rows get no line, a second read writes nothing, and every score, CPE name, package
and range on 31,900 real lines stands in its record as written. What blocks is beside the store: the
history merge deletes a true `weaker` event, a cut CPE list is silent, a `weaker` event alone makes
two outputs say "Named in a finding", and no decision record states the new event.

## How I tested

- **Real records.** The cache `.cache/vuln/days/cvelist.git` gave 32,268 CVE records
  (read with `GIT_NO_LAZY_FETCH=1`, no fetch). 31,900 are published and give a line. I built every
  line with `vs.trim` and `vfa.build` and compared it with a second reading of the raw record that I
  wrote myself (scores, CPE names, packages, ranges, ids). Then I read 22 records by hand (table below).
- **Runs.** The test world of `tools/test_vuln.py` (`stream_world`) in scratch folders: watch, fire
  with close, a second read, eleven ways to spoil a facts file.
- **Merges.** `merge_path` in both directions, `resolve` in a scratch repository, and a scratch
  repository in which a branch with the old `merge_state.py` merges after the change.

## Must fix before this lands

### M1. A merge of the history deletes a true `weaker` event

`tools/merge_state.py:1105-1110` removes the watch's event when two neighbours of one CVE have the
same kind and exactly one is from a watch. That rule was written for `lead`: two leads in a row are
one fact. Since `weaker` stands in `HISTORY_ORDER` (`:1075`) it holds for `weaker` too, and two
`weaker` events in a row are two facts.

Seen: one line with `weaker (kev-removed)` by `2026-12-25T1200Z-watch` and `weaker
(no-public-exploit)` by `2026-12-28T0355Z-intel`, the same on base, ours and theirs. `merge_path`
returns the line with the fire's event only. The merge runs over every line of the file at each
conflict on `state/cve_history.jsonl`, so the first later conflict deletes it. `docs/pipeline.md`
says "an event is never edited or removed". The selftest covers only the same removal seen twice.

Fix: for `weaker`, drop the watch's copy only when `why` and the day of `at` are equal. Add the case
above to the selftest.

### M2. A cut CPE list is not marked

`tools/vuln_sources.py:268` keeps `cpes[:CPES_MAX]`. Nothing on the product or the line says that
names were left out, and `ranges_complete` stays `true`. A consumer that matches by CPE name reads
"not listed" where the record lists it.

Seen on real records: 68 products of 60 records (0.19%). `CVE-2024-32122` (FortiOS) has 58 CPE names,
the line has 50 and `"ranges_complete":true`. `CVE-2026-0283` has 231. The test
`test_the_cut_bounds_a_line_and_is_marked` (`tools/test_vuln_rows.py:1325`) asserts the 50 and no
mark. D5 marks the product cut and the range cut and is silent on this one.

Fix: a count on the product (for example `cpe_cut`), named in both docs. It must land with the
store, because a line written without it is corrected only when its record changes.

### M3. A CVE with a `weaker` event alone is called "Named in a finding"

`python3 tools/vuln.py history CVE-2099-20001` on a CVE that no rule raised and no entry names
prints `CVE-2099-20001  Nobody Quiet Thing: Named in a finding` (`tools/vuln_history.py:476`, through
`site/cve_history.py:189`, where no deciding event and no entry gives `named`). The site build
puts the same CVE into `data/cve-history.json` with `"state":"named"`, and that file's comment says
`named` is "an entry only names it". It gets no page and no index row (`site/build.py:12027`).

`site/cve_history.py` does not fail on the new kind. It has no words for it (`WHAT_WORDS` `:49`,
`WHY_WORDS` `:54`, `_ORDER` `:61`, `COMMENT` `:65`), so a page shows "Weaker" and the raw reason.
`vuln.py status` is right: `tracked`.

Fix, one of two: the site side learns `weaker` in the same push (state of a line without a deciding
event and without an entry is not `named`), or `timeline` and the build leave such a line out until
it does. `site/` is not this stream's, so the coordinator decides who does it.

### M4. No decision record states the new event

`grep weaker docs/adr/*.md` finds nothing. 0050 still says the file "holds one line for each CVE
that a rule raised or a fire dropped". It now also holds a CVE that nothing raised. 0084 links 0050
and says nothing about D7 and D8. The repo rule asks for a record in the same commit.

Fix: a paragraph in 0084 with `--amends 0050` semantics, or a short record of its own: no new
status word, one event `weaker` with three reasons, written for any CVE with a row, decides nothing.

## Should fix

**S1. A range with `changes[]` is dropped, and most of them are clear.**
`tools/vuln_engine.py:303` answers `unclear` for every entry with `changes[]` and keeps no range.
In the thirty days 2026-11-27 to 2026-12-26, 1,850 affected entries carry `changes[]`. 1,464 (79%)
have one change, `unaffected`, at the exclusive end: it repeats `lessThan`. 1,574 records (7.5%)
lose a range for it. D6 asks for `ranges_complete: false`, not for the loss. Suggested: keep the
range, and call it complete when the only change stands at `lessThan`. Decide before landing, for
the reason of M2.

**S2. Of two changed lines the longer one stays, and that can be the older one.**
`tools/merge_state.py:1242`. Seen: both sides make a file, one read saw two scores, the later read
saw one after the author withdrew the other. The merge keeps two. The cursor moves on, so nothing
reads that record again until it changes. A removed KEV listing heals at the next read of the
catalogue, a removed score or CPE name does not. 0084 and the docs name the rule and not this
consequence. A line has no date to decide by (D4), so at least say it.

**S3. A line that could not be written is lost for good, and nothing counts it.**
Seen with the facts folders read-only for one read: the old row moved to 9.1 and its line still says
9.8, the new row has no line. Two reads later both are unchanged, and `vfa.check` returns `[]`. The
same follows a file at the mark, a record whose `stated` is `None`, and a fire whose read ran on the
old code. The row "from before" and the row "whose line failed" cannot be told apart. Suggested: keep
the ids that are owed a line in `state/cve_stream.json` and try again, or let `check` name rows first
seen after the first line that have none, and lines whose first author score differs from the row's.

**S4. `unstated: affected` says more than the code knows.**
`docs/pipeline.md:1275` and `vfa.say` say "no source that was read states". The code reads the
author's part of the record only (`tools/vuln_sources.py:296`). 1,044 records (3.3%) name products
in another party's part, 131 with CPE names. Of the 35 lines with `affected` in `unstated`, 16 have
such products (`CVE-2022-37434`: 17 products by one supplier). A row made from the KEV catalogue or
from an advisory without a CVE id has a product on the row and `affected` in `unstated`. Fix the
words ("the author's part of the record names no product, or the record was not read") or read the
other parts with their giver, as the scores are read.

**S5. `kev.added` has a length and no pattern.** `tools/vuln_sources.py:522` takes
`v["dateAdded"][:10]`. `"<script>x"` and `"not a date"` reach the line. `due` goes through `_day`.
Fix: the same for `added` where the facts take it.

**S6. Vendor and product are cut at 60 and 80 characters without a mark.**
`tools/vuln_sources.py:268`. 200 products and 14 vendors of the 31,900 lines differ from the record
by the cut. `docs/pipeline.md:1281` says "As the record writes them". Say the bound, or raise it.

**S7. A `versionType` that does not fit its pattern is dropped, and the range stays complete.**
`tools/vuln_engine.py:305`. `CVE-2026-59415` writes `Enterprise Support Only`. The line gives the
range without a scheme and `ranges_complete: true`. One in 31,900. Such an entry should be unclear.

**S8. A damaged line on one side stops the merge.** `_fact_lines` raises `MergeError`, `resolve`
ends with 1, and the workflow fails loud. The writer drops such a line. So a facts file can hold up
a fire's merge, which the design promises for nothing about the facts. It is the rule of the rows,
and no code here writes such a line, so it needs a decision more than a fix.

**S9. Numbers in 0084.**
- "bounds the longest line at 16 KB" is the largest of the sample, not a bound. The largest real line
  in the cache is 22,157 bytes (`CVE-2026-11332`). A record at every bound gives 1.44 MB (the test
  itself asserts under 2 MiB). Twelve such records on one day cost that day's lines.
- The 12 months: 700 new rows a day at 841 bytes and 71 older ones at 2,490 bytes are 279 MB, not
  259. Older records that change are three times as large. That is 93% of the reopen mark.
- "which saves 15.7%" counts the date of a score, which D4 already left out. 13.2% remain.
- Not in the record: with D6 as built, 64.0% of the records of the thirty days have every product
  complete. The measurement says 85.9% with its looser reading. `default: affected` costs 18.7
  points, `changes[]` 7.5.

**S10. Lists of paths that do not name the store.** `CLAUDE.md:107` (the files a merge resolves),
`docs/architecture.md:182`, `:254`, `:389-391` (state table, tool table without `vuln_facts.py`),
`docs/operating.md:363`, `prompts/cti-run.md:220`, `:718`, `:915` ("What it stages"),
`site/README.md:134`. The prompt and `CLAUDE.md` belong to another stream. Covered already:
`publish_run.py` `FIXED_PATHS`, `watch --paths` (so `cve-watch.yml`), `deploy-site.yml` (`state/**`),
`config/fork-manifest.yaml:104` (`state/`, class `instance`, and `fork_sync.emptied` removes the files
like the rows).

## Notes

- **Known:** `0082` for this record in `docs/pipeline.md:1261`, `docs/vulnerability-layer.md:103`,
  `tools/vuln_facts.py:18`. The first two are dead links until they say 0084.
- The CVSS version comes from the vector, then from the key, never from the record's `version`
  field. No real record differs. A made one (key 3.1, vector 4.0) gets `"version":"4.0"`.
- A version in the shape of a key becomes `"[masked]"` in `versions`, with `ranges_complete: true`.
- An address with a name and password in it passes (`purl`, `collection`, `links.ref`). That is the
  manner of the rows' `ref`. A token shape is masked.
- Dropped without a word in "Not in a line": `platforms`, `modules`, `programFiles`,
  `programRoutines`, `repo` (the last on 14,692 products, where a git range needs it).
- `introduced: "0"` stands for `unspecified`, `n/a`, `*`, empty or missing in 273 ranges. Documented.
- `fixed_versions` holds every exclusive end. With two branches one of them is an affected version.
- A stray `*.tmp` under `state/cve_facts/` would be staged with the folder, and `check` does not see
  a file that is no `.jsonl`.
- "FACTS NOT WRITTEN: … The line is gone, the others were written" names a write that happened.
- A merge checks no size. Two sides under the mark can give a file above it. Not near today.
- A KEV catalogue that comes short but above 1,000 rows now writes `weaker` events that stay.
- Two fires that see one removal leave two `weaker` events.
- The score of a vendor's own feed is dropped when the record has an author's score, also when the
  two differ. The row does the same.

## The brief and D1 to D9, point by point

| Point | State | Remark |
|---|---|---|
| D1, a store of its own beside the rows | built | `state/cve_facts/<YYYY>/<day>.jsonl` and `older/<YYYY-MM>.jsonl`, the path rule of the rows, mark 16 MiB |
| D2, only from now on, no day constant | built | no constant in the code, a test asserts it. Proven in scratch (below) |
| D3, `unstated` | built | the words say more than the code reads (S4) |
| D4, no date on a score | built | |
| D5, the cuts and their marks | built for products and ranges | **the CPE cut has no mark (M2)**, names cut at 60 and 80 (S6) |
| D6, `ranges_complete` | built, stricter than needed | `changes[]` drops the range (S1), an unfit `versionType` stays complete (S7) |
| D7, no new status word, `kev` and `links` | built | `kev.added` without a pattern (S5), not on record (M4) |
| D8, one event `weaker`, three reasons | built | **the merge deletes one (M1)**, two outputs misname the CVE (M3), not on record (M4) |
| D9, what is left out | built | further keys are left out and not named (note) |
| The reader (`line_of`, `status`, `check`, `readback`) | built | `status` on a real row of today: "Facts: no line. The row is older than the facts, or its line could not be written" |
| The approved edit in `tools/publish_run.py` | built | `state/cve_facts` in `FIXED_PATHS`, nothing else changed there |
| Record and docs | built | gaps in M4, S2, S4, S6, S9 |

## Break attempts

| What I did | What happened | |
|---|---|---|
| Store removed, then old rows changed: new score, new KEV listing, a listing taken back, a KEV detail | Only `state/cves/2026/2026-12-23.jsonl` changed. No facts folder was made. One `weaker (kev-removed)` event | holds |
| The same read a second time | No byte and no mtime changed under `cves/` or `cve_facts/`. Still one event | holds |
| 12 new rows | 12 lines with the same ids. A second read wrote nothing | holds |
| A fire: a KEV detail changes, another listing is taken back | Nothing in `state/` before the close. The close writes the line's `due` and `ransomware`, removes `kev` of the other, one event. A second close and a watch after it change nothing | holds |
| Facts file unreadable (mode 000), above 16 MiB, damaged lines, conflict marks, binary, deeply nested, lines of other shapes, the file is a folder, `state/cve_facts` is a file, folders read-only | In every case the rows were written and the read ended well, with a line "FACTS NOT WRITTEN" | holds |
| The same, two reads later | The line that failed is never written, a stale line stays stale, `check` says nothing | S3 |
| 300 products | 50, `cut: 250` | holds |
| 300 ranges, 300 single versions | 50, `ranges_complete: false` | holds |
| 300 CPE names | 50, `ranges_complete: true`, no mark | **M2** |
| 51 CPE names, 50 of them one name | 2 names (repeats go before the cut) | holds |
| A record at every bound (50 products, 50 ranges, 50 CPE names, 200 characters) | One line of 1,444,783 bytes | S9 |
| `affected` no list, `cna` a string, no `containers`, `metrics` of another shape | `trim` raises as before the change and the row counts as unread. `containers: {}` gives `unstated: [cvss, affected]` | as before |
| A version as number, list, mapping, 5,000 characters, with newline, control sign, tab, direction mark, fullwidth digits, shell text | The product stays, `ranges_complete: false`, nothing of it on the line | holds |
| A version in the shape of a key | `versions: ["[masked]"]`, complete `true` | note |
| A CPE name that is none, an address that is no `http`, more than 3 exploit links | Left out, 3 links at most | holds |
| An address with name and password | Passes unchanged | note |
| Key `cvssV3_1`, `version: "3.1"`, vector `CVSS:4.0/…` | The line says `4.0` | note |
| One score from four parts of the record | One per giver, equal repeats of one giver are one | holds |
| KEV row with `dateAdded` `"<script>x"` or `"not a date"` | Both reach `kev.added` | S5 |
| A CVE that no rule raised loses its exploit tag | One `weaker (no-public-exploit)`. A second watch and a fire add none. Status `tracked`, on no list | holds |
| `vuln.py history` and the site build for that CVE | "Named in a finding", `state: "named"` | **M3** |
| Facts merge, both directions: different lines, a line twice, another key order, an unknown key, CRLF, a line deleted on one side, a file emptied on one side | The same bytes both ways. A deleted line comes back | holds |
| Facts merge with a damaged line, conflict marks or a wrong id | `MergeError` both ways, `resolve` exits 1 | S8 |
| Facts merge, the newer line shorter than the older | The older line stays | S2 |
| History merge: `weaker` by a watch and `weaker` by a fire, other reasons, other days | The watch's event is gone | **M1** |
| History merge: one removal seen by a fire and a watch | One event, the same bytes both ways | holds |
| A fire of the old code merges after the change, as the workflow and as `publish_run` do it | The merged tree holds the new `merge_state.py`, `resolve` exits 0, the `weaker` line stays. The old copy alone raises `MergeError … ('weaker')` | holds |
| Spoiled store: a line without a row, a line with half its keys, a wrong order, a file of another name, a folder of another year | `check` exits 1 and names five of them. A `.tmp` and a `.txt` file are not named | note |

## The records read by hand

Compared for each: every score (number, version, vector, severity, giver) with the `metrics` of all
parts of the record, every product with vendor, product, CPE names, package, address and each
version entry of the author's `affected`, the tagged links, and the KEV keys.

| Record | What the record holds | What the line holds |
|---|---|---|
| `CVE-2003-20002` | 1 product, 1 version entry, 2 scores | 1 product, 1 range, complete, 2 scores |
| `CVE-2024-23132` | 9 products, 45 version entries, 45 CPE names, 2 scores | 9 products, 45 ranges, 45 CPE names, 9 complete, 2 scores |
| `CVE-2025-10263` | 20 products, 20 version entries, 2 scores, 33 products by another party | 20 products, 2 ranges, 2 complete, 2 scores. The other party's products are not on it (S4) |
| `CVE-2009-2631` | 2 products, 2 version entries, no score | 2 products, 2 ranges, none complete, `unstated: [cvss]` |
| `CVE-2005-2096` | 1 product `n/a`, no score, 1 product by another party | no product, `unstated: [cvss, affected]` (S4) |
| `CVE-2025-25038` | 1 product, 1 score, 4 links tagged `exploit` | 1 product, 1 range, complete, 1 score, 3 links |
| `CVE-2022-25622` | 82 products, 82 version entries, 1 score | 50 products, `cut: 32`, 48 ranges, 48 complete, 1 score |
| `CVE-2024-32122` | 1 product, 4 version entries, 58 CPE names, 1 score | 1 product, 4 ranges, **50 CPE names**, complete, 1 score (M2) |
| `CVE-2019-25783` | 1 product, 1 version entry, 2 scores, 1 exploit link | 1 product, 1 range, complete, 2 scores, the link |
| `CVE-2022-51036` | 1 product, version `0` alone, 2 scores, 1 exploit link | 1 product, no range, not complete, 2 scores, the link |
| `CVE-2022-41616` | 1 product, 1 version entry in words, 1 score | 1 product, no range, not complete, 1 score |
| `CVE-2018-25445` | 1 product, 1 version entry, 1 score | 1 product, 1 range, complete, 1 score |
| `CVE-2024-11217` | 2 products, 7 version entries, 1 CPE name, 1 score | 2 products, no range, 1 CPE name, none complete, 1 score |
| `CVE-2017-20291` | 1 product, 1 version entry, 1 score | 1 product, no range, not complete, 1 score |
| `CVE-2022-37434` | 1 product `n/a`, 1 score, 1 exploit link, 17 products by another party | no product, `unstated: [affected]`, 1 score, the link (S4) |
| `CVE-2023-2593` | 9 products, 1 version entry, 8 CPE names, 1 score | 9 products, 1 range, 8 CPE names, 1 complete, 1 score |
| `CVE-2020-3580` | 1 product, 1 version entry, 1 score, on the KEV catalogue | 1 product, not complete, 1 score. KEV in four states: catalogue not read gives `kev {added}` and `links.kev`, listed gives `{added, due, ransomware}`, read and not listed removes both, neither read leaves the line |
| `CVE-2019-0216` | 1 product, 1 version entry, no score | 1 product, 1 range, complete, `unstated: [cvss]` |
| `CVE-2010-20126` | 1 product, 1 version entry, 2 scores, 1 exploit link | 1 product, 1 range, complete, 2 scores, the link |
| `CVE-2025-9994` | 1 product, 1 version entry, 1 score | 1 product, 1 range, not complete, 1 score |
| `CVE-2026-104374` | 1 product, 1 single version, 2 scores | 1 product, 1 version, complete, 2 scores |
| `CVE-2018-25103` | 1 product, 1 version entry, 1 score, 1 product by another party | 1 product, 1 range, complete, 1 score |

All 22 are as the record states them, apart from the three marks. Over all 31,900 lines my second
reading found: every score equal. Every range and version string in the record, apart from
`introduced: "0"`. `vendor_id` always the naming code's answer, `product_id` given 36,485 times and
never where the name is ambiguous. One package name and one package address dropped for their
shape (`CVE-2026-141356`, `CVE-2026-130013`). Five scores of 0.0 kept with severity `NONE`.

Size, the thirty days 2026-11-27 to 2026-12-26: 20,914 lines, mean 841 bytes, median 520, largest
16,041. The measurement says 878, 522 and 15,977 before the cuts. Largest day 2026-12-08: 4.12 MiB
in 2,753 lines, against a mark of 16 MiB.

## The commands

| Command | Last line | Exit |
|---|---|---|
| `python3 tools/test_vuln.py` | `135/135 passed` | 0 |
| `python3 tools/test_vuln_rows.py` | `74/74 passed` | 0 |
| `python3 tools/test_vuln_feeds.py` | `34/34 passed` | 0 |
| `python3 tools/test_vuln_known.py` | `32/32 passed` | 0 |
| `python3 tools/merge_state.py --selftest` | `merge_state selftest: all checks passed` | 0 |
| `python3 tools/test_merge_state.py` | `19/19 passed` | 0 |
| `python3 tools/test_publish_run.py` | `38/38 passed` | 0 |
| `python3 tools/test_fork_sync.py` | `29/29 passed` | 0 |
| `python3 tools/adr.py check` | `84 records, 0 problems` | 0 |
| `python3 tools/vuln.py check` | says of the store: "The facts: no line yet in state/cve_facts. The next read writes one for each row that is new, and a row without a line says nothing" | 0 |
| `git status --short -- state entries runs retros` | prints nothing | 0 |
