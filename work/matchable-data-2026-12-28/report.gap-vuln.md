# Gap analysis of the vulnerability layer (step 1b)

Read only. Repo at `1d1d9d042` on `claude/steady-heron-r7m2`, 2026-12-28. Nothing in
the repo was changed except this file. No command that writes state was run. The
measurements on raw CVE records used the local cache of the CVE list
(`.cache/vuln/days/cvelist.git`, outside git) and scratch scripts outside the repo.
No network request was made.

Words used below: a **record** is a CVE record in CVE Record Format 5. A **mark** is
what one of the other sources says about a CVE (`tools/vuln_feeds.py:10-18`). A
**row** is one line under `state/cves/`.

## The findings that change the plan

1. **The new facts make a row about 3.2 times as large, and no cap of practical
   size keeps the largest day file under the reader's limit.** A row is 345 bytes
   today. Every score with its vector adds 182 bytes on average, the products with
   ranges add 656. The file of 2026-12-08 (2,774 rows, 1.10 MB) would be 4.58 MB,
   and `vuln_rows._read` refuses a file over `FILE_MAX = 4 << 20`
   (`tools/vuln_rows.py:38`, `:250-251`). With a cap of 4,000 bytes on the products
   of one row it is still 4.31 MB. `state/cves/` would grow by about 266 MB a year
   instead of 84 MB. ADR 0074 names 200 MB and the 4 MiB as its reopen conditions.
   Numbers: section 13.
2. **"No existing row is rewritten" needs a rule in code, because rows are rewritten
   every day for their own reasons.** `build()` rebuilds a row from its record and
   its old line whenever the record or a mark changes. Without a gate, every old
   row that changes would gain the new keys. The gate is one comparison on `seen`,
   which `build` and the merge both keep. Section 3.
3. **`rows_since` is not a constant.** It is the day of the oldest day part inside
   the 90 days the site keeps (`site/cve_stream.py:453`). It starts to move on
   2027-02-25. A first day of the new facts must be a constant of its own.
4. **The site publishes a whitelist of row keys** (`_KEPT`,
   `site/cve_stream.py:363`). A new key in the row reaches `data/vulns/` only when
   it is added there. `way`, `auto`, `impact`, `seen` and `mod` are not published
   today.
5. **The engine has no range reader that Part 1 can call.** The reading of
   `versions[]` stands inline in `_by_version` and needs an installed version and a
   rule of the naming table (24 editions). A plain conversion is a new, small
   function. Section 5.
6. **A weaker status is silent today in three places**, and the history accepts only
   five event kinds, in three closed lists. Section 7.
7. **Every fact Part 1 wants is in memory already.** No fact needs a new
   request. Most are read and dropped in `vuln_sources.trim` and
   `read_kev_rows`. Section 2.
8. **Ids:** the names code finds a `product:` id for 10,387 of 58,694 products that
   records name (17.7%) and a `vendor:` id for 43,053 (73.4%). The row builder holds
   a `Names` object without table and registry today, so it finds no product id
   until the full one is passed in. Section 6.

## 1. The row

### Keys and order

`tools/merge_state.py:1113-1114` holds the keys "in the order they are written in":

```
ROW_KEYS = ("id", "pub", "seen", "mod", "vendor", "product", "more", "title", "score", "way", "exploited", "poc", "auto", "impact",
            "ref", "src", "known", "rule", "rule_at", "same_as", "gone", "no_action")
```

`tools/vuln_rows.py:40` takes them over (`KEYS = ROW_KEYS`). The doc table is
`docs/pipeline.md` § Vulnerability rows (lines 1176-1215).

| Key | Value | Written at |
|---|---|---|
| `id` | CVE id, or GHSA id of an advisory without a CVE | `vuln_rows.py:116` |
| `pub` | day of publication. Decides the file | `:114`, `:116` |
| `seen` | day of the first read. Kept from the old row | `:116` (`old.get("seen") or today`) |
| `mod` | newest day of change of record or mark | `:116` |
| `vendor`, `product`, `more` | the one product the row names, and how many more names the record has | `:101-107` (`names_of` `:53-56`, `known.pick`, `tools/vuln_known.py:101-106`) |
| `title` | at most 120 characters | `:117` |
| `score` | `[number, version, by]`, the one preferred score | `:109`, `_scores` `:59-71` |
| `way` | three letters of that score's vector: attack vector, privileges, user interaction | `:109`, `vuln_feeds.way` `tools/vuln_feeds.py:166-172` |
| `exploited` | `{by: [...], since: day}`, `by` from `kev`, `cisa`, `euvd`, `msrc` | `:118`, `_exploited` `:74-88` |
| `poc` | who names a public exploit: `cisa`, `cna`, `ref` | `:111`, `:118` |
| `auto`, `impact` | CISA's SSVC: `yes`/`no`, `partial`/`total` | `:119` |
| `ref` | one advisory address, at most 200 characters | `:120` |
| `src` | the sources that named the flaw, from `cve`, `kev`, `epss`, `euvd`, `msrc`, `github` | `:112`, `:121` |
| `known` | the first group of `config/well-known-products.yaml` | `:108`, `:121` |
| `rule`, `rule_at` | the rule the row met first and the day. Set by the reads, carried by `build` | `:123` |
| `same_as` | on a GHSA row: the CVE that stands for it | `:123`, `vuln_stream.py:213` |
| `gone` | the day the record was rejected or the advisory withdrawn | `:97-99` |
| `no_action` | `true` when Microsoft says customers have nothing to do | `:122` |

A key without a value is left out: `build` drops `None`, `""`, `[]`, `{}` at
`vuln_rows.py:125`, and `in_shape` (`merge_state.py:1125-1126`) drops `None`, `[]`,
`{}`. `false` and `0` stay.

### Serialization

`vuln_rows.line` (`vuln_rows.py:324-325`):
`json.dumps(in_shape(row), ensure_ascii=False, separators=(",", ":")) + "\n"`.
One object a line, no spaces, UTF-8, keys in `ROW_KEYS` order, then unknown keys
sorted. A file holds its rows in the order of `id_order` (`merge_state.py:1075`) and
is written whole through a `.tmp` file (`vuln_rows.py:313-320`).

Files (`path_of`, `vuln_rows.py:235-237`): `state/cves/<YYYY>/<YYYY-MM-DD>.jsonl` by
day of publication from `FIRST_DAY = "2026-11-27"` on (`:37`), and
`state/cves/older/<YYYY-MM>.jsonl` for an older CVE that changed. `files()` takes
every `*/*.jsonl` below the folder (`:240-242`), so any other `.jsonl` file one level
below `state/cves/` would be read as rows.

### From a source record to a row

1. `vuln_stream.read()` (`tools/vuln_stream.py:228-414`) reads the six sources. The
   CVE list is a git clone, and `CveList.records(blobs)` gives `(id, trim(raw))`.
   `vuln_sources.trim` (`tools/vuln_sources.py:277-308`) is the only place that sees
   the raw record.
2. The other sources become marks: KEV through `read_kev_rows`
   (`vuln_sources.py:448-460`) and `kev_mark` (`vuln_stream.py:153-154`), EUVD through
   `_euvd_marks` (`vuln_feeds.py:190-202`), Microsoft through `_msrc_marks`
   (`:241-251`), GitHub through `_github_marks` (`:274-290`).
3. `rows_of` (`vuln_stream.py:166-206`) calls
   `vw.build(rec, marks, today, products, old)` for every record read (`:176`) and
   `vw.build({"cve": i}, said, ...)` for a flaw that only a mark names (`:181`). A
   KEV listing found while the CVE list could not be read is built the same way
   (`:408`), and `replay` builds rows of its own (`:1436-1437`).
   In the second case there is no record: `read = "state" in rec` is false
   (`vuln_rows.py:96`) and the facts of the record come from the old row.
4. `to_write` (`vuln_stream.py:209-215`) keeps the rows that differ from the line on
   file (`vw.same`, `vuln_rows.py:128-131`, which ignores `seen` and `mod`).
5. `vw.write` (`vuln_rows.py:298-321`) is called at three places: `close`
   (`vuln_stream.py:1106`, a fire), `watch` (`:1236`, the workflow without an agent)
   and `seed` (`:1349`). `vuln.py titles` (`retitle`, `tools/vuln.py:1203-1236`)
   rewrites one key of existing rows.

### Three real rows

`state/cves/2026/2026-12-10.jsonl:130`:

```
{"id":"CVE-2026-105519","pub":"2026-12-10","seen":"2026-12-27","mod":"2026-12-22","vendor":"Microsoft","product":"Windows 10 Version 1607","more":19,"title":"Microsoft Internet Information Services Remote Code Execution Vulnerability","score":[8.1,"3.1","cna"],"way":"NNN","exploited":{"by":["kev","cisa","euvd","msrc"],"since":"2026-12-10"},"auto":"no","impact":"total","ref":"https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-105519","src":["cve","kev","euvd","msrc"],"known":"operating-systems"}
```

`state/cves/2026/2026-12-27.jsonl:260`:

```
{"id":"CVE-2026-160317","pub":"2026-12-27","seen":"2026-12-28","mod":"2026-12-27","vendor":"Tektronix","product":"Series DPO","title":"Tektronix Series DPO SetSFPAdapterInfo daemon os command injection","score":[10.0,"4.0","cna"],"way":"NNN","src":["cve","euvd"],"rule":"severe-over-the-network-without-a-login","rule_at":"2026-12-28"}
```

`state/cves/2026/2026-12-23.jsonl:731`:

```
{"id":"GHSA-f37j-mqhm-fvh9","pub":"2026-12-23","seen":"2026-12-27","mod":"2026-12-23","product":"npm:@novu/application-generic","title":"Novu: Environment-scoped API keys can read sibling-environment workflows","score":[4.3,"3.1","cna"],"way":"NLN","ref":"https://github.com/advisories/GHSA-f37j-mqhm-fvh9","src":["github"]}
```

### The rows in numbers, at HEAD

23,543 rows, 8,117,122 bytes, 344.8 bytes a row. 21,415 in 32 day files (2026-11-27
to 2026-12-28), 2,128 in 48 files under `older/`. 81 rows are GHSA advisories.
Largest file: `2026/2026-12-08.jsonl`, 2,774 rows, 1,095,378 bytes. The comment at
`vuln_rows.py:38` still says 958 KB.

How often a key is there: `id`, `pub`, `seen`, `mod`, `title`, `src` 23,543.
`product` 23,532. `vendor` 22,637. `score` and `way` 20,635, so 2,908 rows have no
score. `auto` and `impact` 18,752. `ref` 12,487. `known` 3,742. `more` 3,591. `poc`
3,447. `exploited` 88. `no_action` 15. `rule` 12. `gone` 0. `same_as` 0.

`score` by: `cna` 17,996, `cisa` 2,639. Versions: 3.1 11,299, 4.0 9,160, 3.0 176.
`exploited.by`: kev+cisa+euvd 74, euvd alone 7, all four 4, cisa alone 2, kev+cisa 1.
`seen` is 2026-12-27 on 23,312 rows (the day of the seed) and 2026-12-28 on 231.

## 2. What the code holds when a row is written

The raw record exists only inside `trim` (`vuln_sources.py:277-308`). `build` sees
what `trim` returns: `cve, state, published, updated, assigner, title, text, ssvc,
kev, cvss, ref, affected`, and `poc`, `solutions`, `workarounds`, `configurations`
when they have a value (`:305-308`). So "read and dropped" below means: in memory in
`trim`, gone before `build`.

| Wanted fact | State today | Where |
|---|---|---|
| Every CVSS metric of the CNA and ADP containers: score, vector | **Read and kept.** `rec["cvss"]` is a list of `[baseScore, vectorString, by]`, `by` is `cna`, `cisa` or `other` | `vuln_sources.py:282-297` |
| Its version | **Derivable from what is kept**: `ve.version_of(vector)` (`vuln_engine.py:668-672`). The metric's own key (`cvssV3_1`) is read and dropped | `vuln_sources.py:296` |
| Its severity (`baseSeverity`) | **Read and dropped.** 1,465 of 29,640 metrics (all CVSS 2.0) do not have it | `:296` |
| Who gave it, by name | **Read and reduced.** The short name of an ADP container becomes `cisa` or `other`. 10 of 29,640 metrics are `other` | `:284` |
| Its date | **Does not exist per metric** in the record format. The container's `providerMetadata.dateUpdated` is in memory and never read. It is on every CNA container and on 19,094 ADP containers | not read |
| Vector of an EUVD score | **Read and dropped** after `way` is taken from it | `vuln_feeds.py:199`, `_score` `:175-185` |
| Vector of a Microsoft score | **Read and dropped** the same way | `vuln_feeds.py:249` |
| Vector of a GitHub advisory score | **Read and dropped** the same way | `vuln_feeds.py:290` |
| KEV `dateAdded` | **Read and kept**, from the catalogue (`added`) and from the record's ADP container (`rec["kev"]`) | `vuln_sources.py:453`, `:291` |
| KEV `dueDate`, `knownRansomwareCampaignUse` | **Read and dropped.** The whole catalogue is parsed, and four fields of a listing are kept. Other code reads the ransomware field for its own page (`tools/fetch_source.py:680`, `tools/kev_window_diff.py:293`) | `vuln_sources.py:453-454` |
| Address behind a KEV listing | **Read and dropped.** The ADP `kev` metric carries `dateAdded` and `reference` (an address of the catalogue with the CVE id), in all 71 measured cases. The catalogue itself has no address per listing | `vuln_sources.py:290-291` |
| Reference tags (`exploit`) | **Read, reduced to one word, address dropped.** `_poc` returns `ref` when any reference of the CNA or an ADP container is tagged so | `vuln_sources.py:270-274` |
| Address behind EUVD's claim | The EUVD id is **in memory** (`it["id"]`, checked at `vuln_feeds.py:192`) and dropped. The page prefix exists as `fs.EUVD_PAGE` (`tools/fetch_source.py:2735`) | `vuln_feeds.py:190-202` |
| Address behind Microsoft's claim | **Kept** as `ref` for Microsoft's own CVEs (`fs.MSRC_CVE_PAGE + cve`) | `vuln_feeds.py:250` |
| CISA's SSVC `exploitation` `none`, with its day | **Read and kept in `rec["ssvc"]`** (`none`, `poc`, `active`, and `at`). The row keeps `active` (as `cisa` in `exploited.by`), `poc` (as `cisa` in `poc`), and nothing for `none` | `vuln_sources.py:234-239`, `vuln_rows.py:79-80` |
| `affected[]`: `vendor`, `product`, `packageName`, `platforms`, `defaultStatus`, `versions[]` | **Read and kept**, CNA container only, as the author wrote them | `vuln_sources.py:299-300` |
| `affected[].cpes`, `collectionURL`, `packageURL`, `repo`, `modules`, `programFiles` | **Read and dropped** by the `keep` tuple | `vuln_sources.py:299` |
| `cpeApplicability` | **In memory, never read.** In 7,894 CNA containers, in no ADP container | not read |
| `affected[]` of ADP containers | **In memory, never read.** In 30 of 23,139 records | not read |
| GitHub advisory: package, vulnerable range, first patched version | **In memory in the raw advisory**, reduced to `ecosystem:name` | `tools/fetch_source.py:3654-3659`, `vuln_feeds.py:286` |

**Nothing needs a new network request.** What needs care instead:

- A flaw that only a mark names gets `build({"cve": id}, ...)` with no record
  (`vuln_stream.py:181`, `:408`). Every fact of the record must then come from the old
  row, as `auto`, `impact` and `title` do today (`vuln_rows.py:117-119`).
- `record_of(row)` (`vuln_stream.py:157-163`) makes a record out of a row for a flaw
  nobody read now. It returns `affected: []` and one score without a vector.
- `rec["cvss"]` is used by position in three places (`vuln_rows.py:62`,
  `tools/vuln.py:327`, `vuln_engine.py:675-686`). Its shape must not change. More
  facts of a metric need a new key of `trim`.
- The estate layer stores matched `affected` rows in `state/vuln/facts.jsonl`
  (`tools/vuln.py:255-261`, `:346`). A longer `keep` tuple would change those stored
  rows in an instance. A new key of `trim` beside `affected` leaves them alone.
- `_slim` (`vuln_stream.py:1362-1367`) keeps only vendor and product of `affected`
  for `replay`. Replay rows will not carry the new facts. Replay judges rules, so
  that is harmless, and it means replay cannot measure the new facts.

### What the records carry (23,139 records of the rows on file)

- **CVSS metrics:** 29,640. Per record: none 2,868, one 13,841, two 4,958, three 5,
  four 1,467. By container and version: CNA 3.1 14,859, CNA 4.0 8,967, CISA ADP 3.1
  2,657, CNA 3.0 1,682, CNA 2.0 1,465, another ADP 10. Every metric has a vector.
- **`exploit` tags:** 1,713 records carry one in the CNA references, 1,595 hits in ADP
  containers. Almost always one address.
- **`affected` (CNA):** 58,694 products, 2.54 a record, median 1, largest 496. 7,237
  records name more than one, 1,096 more than ten. With `versions` 51,428, with
  `defaultStatus` 38,318, `packageName` 15,702, `collectionURL` 15,601, `cpes` 15,067,
  `platforms` 13,878, `repo` 11,119, `packageURL` 4,809.
- **CPE:** 2,900 records carry `cpes` (12.5%). 13,602 strings are in the 2.2 URI form
  (`cpe:/a:...`), 6,164 in the 2.3 form. `vuln_names.CPE` (`tools/vuln_names.py:25`)
  matches the 2.3 form only.
- **Package names:** 3,813 records (16.5%). `packageURL` on 4,809 products.
- **`versions[]`:** 109,876 entries, 1.87 a product, largest 326. 7,266 products have
  none. `versionType`: semver 32,855, custom 27,781, none 21,441, git 17,605, rpm
  5,488, original_commit_for_fix 3,163, maven 845, python 154. Status: affected
  81,894, unaffected 27,956, unknown 26.

## 3. When a row is rewritten

A row is created at the first read that names the flaw. After that `build` makes it
again at every read in which its record changed or a mark names it, from the record,
the marks and the old line. The file is rewritten when the new row differs from the
old in any key but `seen` and `mod` (`vw.same`, `vuln_rows.py:128-131`, used in
`to_write`, `vuln_stream.py:211`). "A file is written only when a fact of a row
changes" (ADR 0074).

What rewrites an existing row today:

- A record update that changes a key: product names, title, a new or changed score,
  SSVC (`auto`, `impact`, `cisa` in `exploited.by` or in `poc`), an `exploit` tag, the
  advisory address, rejection (`gone`).
- A KEV listing (`kev` joins `exploited.by`, `since` may move) and its removal
  (`without_kev`, `vuln_stream.py:497-500`, applied at `:366`).
- A mark of EUVD, Microsoft or GitHub: `exploited`, a score where the record has
  none, `no_action`, `src`.
- The stream itself: `rule` and `rule_at` when a row first meets a rule, `same_as` on
  a GHSA row (`vuln_stream.py:213`).
- A change of `config/well-known-products.yaml`: `known` and the picked product are
  computed again at the next rebuild of the row (`vuln_rows.py:106-108`).
- `vuln.py titles` (`tools/vuln.py:1203-1236`) and a merge of two branches
  (`merge_cve_rows`, `merge_state.py:1186-1191`).

Git shows it: the seed `34380693a` wrote 23,256 lines in 79 files. `be58bb107`
(titles) rewrote 6,528 lines in 61 files. `124faf07e` (a watch) added 212 lines and
removed 6. `eaaf4cb20` (a fire) added 63 and removed 38. The reads in
`state/cve_stream.json` count the same: read 218 records and wrote 212 rows, read 40
and wrote 63.

### The cleanest cut for "only from now on"

A constant first day beside `FIRST_DAY` in `tools/vuln_rows.py`, and one gate in
`build`:

```
new_facts = (old.get("seen") or today) >= FACTS_DAY
```

- `seen` is the day of the first read. `build` keeps it (`vuln_rows.py:116`) and the
  merge takes the earlier of two (`seen` is in `ROW_JOINED`, `merge_state.py:1117`,
  and `join_row` joins it with `min`, `:1156-1157`). So the gate gives the same answer at every
  later rebuild and on both sides of a merge.
- A row created before the day never gets a new key. When it changes for its own
  reasons it is rewritten exactly as today, with today's keys. `vw.same` then
  compares old keys with old keys, so the change itself causes no rewrite.
- A row created on or after the day carries the new facts from its first line.
- Set the day to the day after the change lands on `main`. A fire that started on the
  old code and merges later can still write a row with a later `seen` and without the
  facts. It gets them at its next rebuild. So the published first day says "rows
  first read from this day on may carry the facts", and each row must show by itself
  whether it does (section 14).

One more case: `rows_of` builds a comparison row without `old` (`vuln_stream.py:201`)
for a flaw from before `FIRST_DAY` that is not on file. Both sides of that comparison
would carry the new facts, so a change of only a version list would then write a row
under `older/`, where today it writes none. This raises the number of `older/` rows.
It is not measured here, because `replay` drops the facts (`_slim`).

### `rows_since`

There is one, on the site only: `site/cve_stream.py:453`,

```
"rows_since": min((p["day"] for p in listed if p["kind"] == "day"), default=None),
```

It is the day of the oldest day part that the build lists, and the build lists
`KEEP_DAYS = 90` days (`site/cve_stream.py:50`, `first = back_to(today, KEEP_DAYS)` in
`build_rows`). Today it is `2026-11-27`. From 2027-02-25 on it moves forward one day
a day. It is published in `data/vulns/index.json`, described in `ROWS_COMMENT`
(`site/cve_stream.py:475`), promised in `site/data_keys.json:74`, printed on the page
(`site/cve_stream.py:904`) and tested in `site/test_cve_pages.py:404`. The state has
no such key: `vuln.py check` prints "The rows: 23543 rows in 80 files, from
2026-11-27 on" from the name of the oldest day file (`stream_remarks`,
`tools/vuln.py:1290-1302`).

`seen` is not published (`_KEPT`, `site/cve_stream.py:363`), so a consumer of the
site cannot apply the gate itself.

## 4. The preferred score

`vuln_engine.score` (`tools/vuln_engine.py:675-686`): the first of `vendor`, `cna`,
`cisa`, `euvd` that gives a score, and of several by the same hand the newest version
in `CVSS_ORDER = ("4.0", "3.1", "3.0", "2.0")` (`:665`). Never the highest. For a row
`vendor` never occurs. `vuln_rows._scores` (`vuln_rows.py:59-71`) collects the
candidates: every metric of the record, a score of a mark unless the record has one
of its author (`:64`), and the old row's score when the record was not read now or
when it was EUVD's (`:65-66`). It returns `[number, version, by]` and `way`, the three
letters of the same score's vector (`vuln_feeds.way`, `vuln_feeds.py:166-172`). A
metric of another ADP container (`by: "other"`) never counts. ADR 0072 records the
rule as Q8.

Where the rules read them (`tools/vuln_rules.py`, `WORDS` from line 67):

- `cvss` reads `(row.get("score") or [None])[0]` (`:68`).
- `network`, `no-privileges`, `no-user` read the letters of `row["way"]` through
  `_way(0..2)` (`:50-52`, `:75-77`).
- `kev` reads `"kev" in exploited.by` (`:73`), `exploited` reads `exploited(row)`
  (`:45-47`), `poc` reads `row["poc"]` (`:74`), `automatable` and `total` read `auto`
  and `impact` (`:78-79`), `epss` reads the value of the read, not the row (`:69`).

`score` is also read by `record_of` (`vuln_stream.py:159-161`), by the history
(`vuln_history.facts`, `tools/vuln_history.py:113-119`) and by the site (`_whole`,
`site/cve_stream.py:278-285`, and `_KEPT`). All of them take the three values by
position. So `score` and `way` have to stay as they are, as Part 1 says.

## 5. Range reading

What `tools/vuln_engine.py` has:

- `SCHEMES` (`:81`): `dotted, panos, netscaler, vsphere, esx, milestone, plus, list,
  words, rpm`. These are rules of the naming table, one per edition (24 editions).
  They are not the `versionType` of a record.
- `parse(scheme, text)` (`:179-209`): a version as a tuple that can be compared, or
  `None`. Needs one of those schemes.
- `_OPEN = {"", "*", "0", "0.0", "0.0.0", "unspecified", "n/a"}` (`:92`): what counts
  as "from the start" in a `version` field.
- `class _Range` (`:249-269`): `lo, hi, closed, status, changes, lo_text, hi_text` and
  `.fix`.
- `_by_version(row, ours, rule)` (`:272-387`): the answer for one `affected` row, an
  installed version and a rule. The reading of `versions[]` into ranges stands inline
  in it (`:292-324`) together with the doubts: `single-versions` (`:305`),
  `version-form` and `hotfix-build` (`:311`, `:316`), `scheme-changed` (`:318`),
  `range-broken` (`:320`), `bound-short` (`:322`). Their words are in `REASONS`
  (`:33-80`).
- `second_reader` (`:639-642`) calls `vuln_readback.contradiction`
  (`tools/vuln_readback.py`, 91 lines), which shares no code with the engine and
  answers one question: does the record contradict "this version is fixed".
- Fixtures: `tools/fixtures/vuln/records.jsonl` holds 85 **trimmed** records (317
  products, 664 version entries), `cases.json` holds 48 cases, 94 vendor cases and 20
  version cases, `stream.json` holds raw records. No fixture carries `cpes`,
  `collectionURL`, `cpeApplicability`, or the KEV fields `dueDate` and
  `knownRansomwareCampaignUse`.

What Part 1 can reuse as it stands: `_OPEN`, and `parse` for the few products that
have a rule. Nothing else. There is no function that takes one `versions[]` entry and
returns `introduced`, `fixed` or `last_affected` without an installed version and a
rule, and `_by_version` cannot be called for that.

What is missing for a plain conversion, and what the records need (109,876 entries):

| What the entry says | Entries | Plain reading |
|---|---|---|
| `affected`, `version` and `lessThan` | 41,562 (8,969 start at `0`) | `introduced`, `fixed` |
| `affected`, `version` and `lessThanOrEqual` | 3,255 (2,956 start at `0`) | `introduced`, `last_affected` |
| `affected`, one exact version | 20,784 | a single version, no range |
| `affected`, end is `*` | 2,310 | `introduced`, no end stated |
| `affected`, with `changes[]` | 1,994 | a fix inside the range: not a plain range |
| `affected`, a range written in words in `version` ("before 1.2", "<= 3") | 1,591 | not readable without guessing |
| `affected`, empty, `0` or `n/a` as the only value | 467 | nothing stated |
| `unaffected`, with a bound | 25,117 | says what is fixed, not what is affected |
| `unaffected`, one version | 2,839 | the same |

A product's ranges say everything only when no other statement changes them. Counted
strictly (every affected entry a range with both ends stated, no `changes[]`, no
words, `defaultStatus` not `affected` and not `unknown`): 31,413 of 58,694 products
(53.5%) and all products of 12,540 of 23,139 records (54.2%). When exact single
versions count as clear too: 34,718 products (59.2%), 15,277 records (66.0%). The
first reason a product fails the strict count: `defaultStatus` is `affected` 8,438, no
`versions[]` 7,266, `defaultStatus` is `unknown` 4,270, single versions only or mixed
3,305, `changes[]` 1,871, a version in words or empty 1,698, no affected entry 333,
no end 94, status `unknown` 6.

18,183 records (78.6%) have at least one range with a stated end. 14,790 (63.9%) state
at least one fixed version (the `lessThan` of an affected range, or a change to
`unaffected`).

The scheme of a plain range can only be the record's own `versionType`, as written
(21,441 entries have none). No order can be checked without a scheme of the table, so
`range-broken` cannot be detected for most products, and a plain conversion compares
nothing.

## 6. Names

`python3 tools/vuln.py name "<text>"` prints `vuln_names.say`
(`tools/vuln_names.py:176-189`) of `Names.resolve` (`:103-132`). Real output:

```
Fortinet FortiOS
  product  product:fortinet-fortios (Fortinet FortiOS)
  edition  fortinet-fortios (the `product` key of the profile)
  cpe      cpe:2.3:o:fortinet:fortios
  vendor   vendor:fortinet (Fortinet), CPE vendor fortinet

Tektronix Series DPO
  product  no id: neither the registry nor the naming table knows it
  vendor   no id
```

`resolve` returns `{product_id, edition, vendor_id, candidates}`. For free text a
result is unique when exactly one registry id fits. More than one gives
`candidates` and no `product_id` (`:121-122`).

For the two strings of a record there is a stricter path, and it is the one a row
needs:

- `Names.vendor_id(name)` (`:57-58`): the key of the vendor whose name or alias
  equals the string after `vendor_words` (case, punctuation and legal forms ignored),
  else `None`.
- `Names.product_id(vendor, product)` (`:84-101`): the registry id of the edition
  whose `cve` line names exactly these two strings, else the registry record found
  under "vendor product" in any known spelling of the vendor, else the product name
  alone when its registry key starts with the vendor. One id or `None`. It never
  returns a candidate list and never makes a key (`_known`, `:77-82`, "Never an
  invented key").
- `Names.standard(vendor, product)` (`:134-142`): `vendor_cpe`, `cpe`, `purl` from
  the naming table. These are the table's names, not the record's. `docs/
  vulnerability-layer.md:345` says they are never used to match.

`lead_of` (`vuln_stream.py:530-535`) already puts `vendor_id`, `product_id` and
`standard` on a lead. No row carries an id today.

How a row gets ids without inventing one: call `vendor_id` and `product_id` with the
record's own two strings, per product, and write a key only when the answer is not
`None`. What the implementer must know:

- `build` receives `known: vk.Known`, whose `names` is
  `vn.Names({}, vendors(), {})` (`tools/vuln_known.py:155`): vendors only, no table,
  no registry. It finds a `vendor_id` and never a `product_id`. The full object comes
  from `vuln.load_names` (`tools/vuln.py:107-109`) and is already an argument of
  `vuln_stream.read` (`vuln_stream.py:228`), `watch` and `stream`. It has to be passed
  on to `rows_of` and `build`.
- Coverage, measured: 10,387 of 58,694 products of records get a `product_id` (17.7%)
  and 43,053 a `vendor_id` (73.4%). Of the rows' own vendor and product: 2,610 of
  23,543 a `product_id`, 10,252 a `vendor_id`. The table has 99 vendors, 24 editions
  and the registry 1,120 products.
- An id is the answer of the day the row was built. A product that enters the
  registry later reaches the row only at its next rebuild. A registry key that is
  tombstoned later stays on the row, so a consumer resolves ids through
  `merged_into`.

## 7. History and a weaker status

`state/cve_history.jsonl`: one line per CVE, `{"id", "events": [...]}`, events oldest
first, 349 lines today (447 `dropped`, 12 `lead`). A real line:

```
{"id":"CVE-2026-138599","events":[{"at":"2026-12-28T03:56Z","run":"2026-12-28T0355Z-intel","what":"lead","why":"critical","note":"","facts":{"score":9.8,"by":"cna","cisa":null,"auto":null,"impact":null,"kev":null,"scored":true},"name":"Pexip Infinity","rule":"severe-over-the-network-without-a-login"}]}
```

Five kinds of event: `lead`, `dropped`, `returned`, `admitted`, `exploited`
(`tools/vuln_history.py:1-21`). The key of an event is `run` and `what`. `facts` is
what the record said then (`facts()`, `:113-119`). `settle` (`:355`) writes the events
of a fire from its stream file, and the watch writes leads. An event is never edited.
The file holds only CVEs that a rule raised or a fire dropped (ADR 0050).

The vocabulary is closed in three places:

- `vuln_history.ORDER` (`:39`). `load` raises `Damaged` on any other `what` (`:70`).
- `merge_state.HISTORY_ORDER` (`merge_state.py:1071`). `merge_cve_history` raises
  `MergeError` on any other `what` (`:1094`).
- `site/cve_history.py`: `WHAT_WORDS` (`:49-50`) and `_ORDER` (`:61`).

**A status that becomes weaker is not recorded today.** Three silent paths:

1. **A KEV listing is removed.** When the catalogue was read whole, `read` picks every
   row whose line contains `"kev"` and that the catalogue does not list
   (`vuln_stream.py:364`) and strips `kev` from `exploited.by` (`without_kev`,
   `:497-500`, applied at `:366`). The row is rewritten. No event. Only an entry that
   tags the CVE gets a line for the fire (`withdrawn`, `:950-958`).
2. **CISA's SSVC no longer says `active`.** `_exploited` keeps an earlier `cisa` only
   when the record was not read now (`vuln_rows.py:85`). A record read now that no
   longer says so drops it. No event.
3. **A public exploit is no longer named.** `poc` comes from the record alone when it
   was read (`vuln_rows.py:111`), so a removed tag or a changed SSVC value removes the
   word. No event.

Never withdrawn by code: `euvd` and `msrc` in `exploited.by`. Their marks arrive only
when the source reports a change, and `_exploited` keeps what they said once
(`vuln_rows.py:85`). No read ever says "no longer".

One related path does leave a trace: a due finding whose record changed so that no
`entry` rule holds ends with `rule-no-longer-met` (ADR 0072). That is about the rule,
not about the status.

A new event kind therefore touches the three lists above, and one more thing: a CVE
that no rule ever raised has no line in the history. An event for it makes a line
with no deciding event, and `site/cve_history.py` derives a state from the events
(`DECIDES`, `vuln_history.py:38`), so that case needs a look and a test.

## 8. EPSS

- Read whole at every read: `vs.read_epss` (`vuln_sources.py:463-473`) from
  `EPSS_URL = "https://epss.empiricalsecurity.com/epss_scores-current.csv.gz"` (`:35`).
  It returns the date of the scores and `{CVE id: probability}`.
- Used in the read only: `Judge` gets it (`vuln_stream.py:294`) for a rule that asks
  `epss` (`vuln_rules.py:69`), and leads and due findings carry the value
  (`vw.facts`, `vuln_rows.py:204-206`, `flaw_of`, `vuln_stream.py:522-527`). No
  shipped rule asks for it. The estate keeps the values of its own CVEs in
  `.cache/vuln/epss.json`, outside git (`tools/vuln.py:459`, `:827-829`).
- Why it is not in the row: "EPSS is not in the row, because it changes for every CVE
  every day. It stands on leads and due findings, and a rule that asks for `epss`
  gets the value of the read." (`docs/pipeline.md:1200`). `epss` is still a word of
  `src` (`vuln_rows.py:41`), set on no row today.
- The public file a consumer joins by CVE id is the one above. Its first line carries
  `score_date`. The contract page should name the file and the terms of its
  publisher.
- **A cheap way that avoids daily rewrites: none found.** A value on the row rewrites
  23,543 lines in 80 files every day. A value frozen at the first read is stale the
  next day and reads like a fact. One file with all values would hold a line for every
  scored CVE, replaced daily, in git. The only stable variant is the one that exists: the
  value of the read on a lead or due finding, in the work folder of the fire.

## 9. State files

### How `state/cves/` is merged

By row id, then by key. Not by line. `CVE_ROWS_RE` (`tools/merge_state.py:102`)
matches `state/cves/<YYYY>/<YYYY-MM-DD>.jsonl` and `state/cves/older/<YYYY-MM>.jsonl`,
and `merge_path` sends such a file to `merge_cve_rows` (`:1218-1219`). That takes the
union of the ids. A row on both sides goes through `join_row` (`:1129-1166`):

- Keys not in `ROW_JOINED` are merged as units. `ROW_UNITS` (`:1116`) names two:
  `(vendor, product, more, known)` and `(score, way)`. Every other key is a unit of
  its own, **an unknown key too** (`:1134-1135`). The unit of the side with the later
  `mod` wins as a whole. On the same day the side that moved against the base wins.
- `src`, `poc`, `ghsa` are unions in a fixed order (`:1149-1150`).
- `exploited` is the union of both dicts, `by` joined, `since` the earlier
  (`:1151-1155`). A sub key somebody adds survives.
- `seen`, `gone`, `same_as` take the earlier value (`:1156-1157`). `no_action`,
  `rule` and `rule_at` have their own rules.

The workflow runs it: `.github/workflows/auto-merge-claude.yml:205`
(`python3 tools/merge_state.py resolve`).

### What a new key in the row needs

- A place in `ROW_KEYS` (`merge_state.py:1113-1114`). Without it the merge still
  works and the key is written after the known ones, but `vuln_rows.check` reports
  "has unknown keys" (`tools/vuln_rows.py:334-335`) and `vuln.py check` then exits 1.
  Appending at the end keeps the bytes of every existing row.
- A decision about its unit. Facts that come from one record together (every score,
  the products, the status of what is missing) should be one unit in `ROW_UNITS`, or
  a merge can pair one side's products with the other side's status.
- **KEV details need a line in `join_row`.** As a plain unit they would follow the
  later `mod`. When that side has no listing yet, the details are dropped while
  `exploited.by` keeps `kev` from the union. The read would not repair it, because it
  rebuilds only rows whose line and the catalogue disagree about a listing
  (`vuln_stream.py:364`).
- A shape check where the row is read: `_rows` (`merge_state.py:1176-1179`), `_read`
  (`vuln_rows.py:267`) and the site's `_whole` (`site/cve_stream.py:278-285`) check the
  types of known keys only.
- The site's `_KEPT` (`site/cve_stream.py:363`), `ROWS_COMMENT` (`:469-481`), and
  `site/data_keys.json:74` when `index.json` gains a key.
- `config/fork-manifest.yaml`: nothing. `state/` is one line, class `instance`
  (`:104-105`).
- Staging: nothing. `tools/publish_run.py:79-84` stages `state/cves` as a folder, and
  the watch stages what `vuln.py watch --paths` prints (`tools/vuln.py:1305-1310`,
  `.github/workflows/cve-watch.yml:57`).

### What a new file beside the rows would need

- A path that `vuln_rows.files` does not take for rows: not `state/cves/*/*.jsonl`
  (`vuln_rows.py:240-242`).
- A pattern and a merger in `tools/merge_state.py` (a second regex beside
  `CVE_ROWS_RE`, a branch in `mergeable` and `merge_path`, `:1211-1225`), and a line in
  `CLAUDE.md` § Branching, which lists the shared state files by name.
- A path in `FIXED_PATHS` (`tools/publish_run.py:79-84`) and in `watch --paths`
  (`tools/vuln.py:1309`), unless it lies below `state/cves` or `state/vuln`.
- Its own reader, writer, check and size limit, and a second loader in
  `site/cve_stream.py`.
- `config/fork-manifest.yaml`: nothing while it lies below `state/`. A new top-level
  path needs a line, and `tools/test_fork_sync.py` fails without it.

### What `check` and `readback` verify about rows

- `python3 tools/vuln.py check` calls `stream_problems` (`tools/vuln.py:1269-1287`),
  which calls `vuln_rows.check` (`vuln_rows.py:328-343`): a line that cannot be read, an
  unknown key, a row in the wrong file, a row in two files, a file out of order. It
  also loads the history and the stream state. It does not check the type or the
  vocabulary of a value. Today it prints "The naming table is valid: 24 products."
  and "The rows: 23543 rows in 80 files, from 2026-11-27 on" (`stream_remarks`,
  `:1290-1302`, the day is the name of the oldest day file). It ran in 0.4 seconds.
- `python3 tools/vuln.py readback` verifies nothing about rows. It tries versions
  around every fix of the estate's stored facts and asks the second reader
  (`tools/vuln.py:997-1020`). With no product configured it does not run at all
  (`:1463-1467`).

## 10. Coverage, in words a consumer can rely on

- **Sources, six:** the CVE list (CVE Record Format 5, a git clone), CISA KEV, EPSS,
  ENISA EUVD, Microsoft's update guide, GitHub advisories (ADR 0073,
  `docs/vulnerability-layer.md`). EPSS gives no row and no fact of a row.
- **Since which day:** "Rows start with the CVEs published on 2026-11-27, so an older
  one without a row has not changed since. That is no all-clear."
  (`docs/vulnerability-layer.md:97`). An older CVE has a row only when its record
  changed or a source named it after the seed of 2026-12-27.
- **How many today:** 23,543 rows. 21,415 published from 2026-11-27 on, 669 a day
  over 32 days. 2,128 older ones. 81 are advisories without a CVE id.
- **Not complete, and said so:** "A CVE without a row is not judged safe"
  (`docs/vulnerability-layer.md:5`). "The marks are not complete. 'No source says
  exploited' does not mean that nobody exploits it." (`:95`). The rows are "unreviewed
  and marked so" (`CLAUDE.md`).
- **What the stream misses** (`docs/vulnerability-layer.md:184-190`): a flaw that no
  public record or advisory names yet, a flaw that meets no rule (it has a row and
  raises nothing), a flaw whose record carries a wrong or late score, and what a
  source did not deliver.
- **Timing limits:** a score of EUVD is read for the last 36 hours at most
  (`EUVD_SCORES`, `tools/vuln_feeds.py:51`). EUVD's exploited flag is read a week back
  (`:50`). After a pause of more than 14 days the CVE list is read 14 days back, and
  `seed --resume` adds the rows between (`docs/vulnerability-layer.md:194`).
- **Holes:** a hole is a sentence about something a read could not see. `read`
  collects them in `out["holes"]` (`tools/vuln_stream.py:245`): a source that could not
  be read (`:258`), a span in which the CVE list was not read (`:354`), rows on file
  that could not be read (`:365`), changed records that could not be read (`:398`,
  `:400`). They go to `state/cve_stream.json` (`holes`), to the stream file of the fire
  and to `data/vulns/index.json` (`site/cve_stream.py:457-459`), where the page shows
  them under "What this page cannot show" (`:912-913`). One hole is always there:
  "This stream cannot see a flaw whose record or advisory is not public yet"
  (`NO_CVE`, `vuln_stream.py:64`). Today it is the only one. `index.json` also carries
  `status`, `last_read`, `unread_sources` and per source `read_at`, `ok`, `missed`.
  At the last read GitHub was not read (`ok: false`, read at 02:10Z), which a cloud
  run reports without a hole (`docs/vulnerability-layer.md:194`).
- **What the site keeps:** the rows of 90 days by day of publication, plus every row a
  rule or a fire decided about (`decided.json`, `on-file.json`), plus changed older
  ones (`older.json`). `state/cves/` keeps every row.

For the new facts a consumer needs three more sentences, none of which stands
anywhere yet: from which day a row may carry them, that a product id is there for
about one product in six, and that about half of the products have ranges that say
everything (section 5).

## 11. Tests

| File | Covers | Tests | Time here |
|---|---|---|---|
| `tools/test_vuln_rows.py` | the row builder, the files, `check`, the merge of rows, the stream from record to entry | 63 | 33.0 s |
| `tools/test_vuln.py` | `trim`, the engine, names, the estate, the sources | 129 | 38.6 s |
| `tools/test_vuln_feeds.py` | the marks of EUVD, Microsoft and GitHub | 33 | 0.7 s |
| `tools/test_vuln_known.py` | the product groups and the rules | 32 | 6.8 s |

Run each as `python3 tools/test_<name>.py`. Each has its own `main()` that runs every
`test_*` function. All four passed at HEAD. None uses the network
(`tools/test_vuln_rows.py:2-3` says so, and they passed in a sandbox without it).
They write to temporary folders only. `git status` was unchanged after them. The gate
runs every `tools/test_*.py` side by side with a bound of 240 seconds a suite
(`tools/check_run.py:5426-5427`, `check_tool_tests`).

Tests of the row builder that a change must keep or extend:

- `test_a_row_has_the_columns_of_the_contract` (`tools/test_vuln_rows.py:74-83`)
  asserts the exact dict of a row and `list(r) == [k for k in ms.ROW_KEYS if k in r]`.
  It breaks on any new key of a new row and is the place to pin the new shape.
- `test_the_score_of_a_row_says_whose_it_is_and_the_way_belongs_to_it` (`:86-97`).
- `test_what_a_source_said_earlier_stays_and_only_the_record_corrects_itself`
  (`:111-119`): the carry-over from the old row.
- `test_the_file_follows_from_the_day_and_equal_rows_write_no_byte` (`:222`),
  `test_the_check_names_every_kind_of_fault` (`:250`),
  `test_a_new_title_and_new_facts_of_one_row_meet_in_a_merge` (`:712`).
- The helper `rec()` (`:55-57`) builds trimmed records, and `raw_record`
  (`tools/test_vuln.py:527-531`) builds raw ones for `trim`.
- On the site: `site/test_cve_pages.py` (`:404` tests `rows_since`).

Fixtures a change needs and that do not exist: a raw record with `cpes`,
`packageName`, `collectionURL`, several metrics in CNA and ADP containers and an
`exploit` tag, a KEV listing with `dueDate` and `knownRansomwareCampaignUse`, and
`versions[]` cases for the plain conversion. The 85 records of
`tools/fixtures/vuln/records.jsonl` are trimmed already, so they cannot test anything
`trim` drops today.

## 12. What the task context gets wrong against HEAD

1. "keeps one row per CVE" and "Every CVE is already a row". A row exists for a CVE
   published from 2026-11-27 on, and for an older one only when it changed after the
   seed. 81 rows are advisories without a CVE.
2. "about 700 new rows a day": 669 over the 32 days on file. "about 340 bytes a row":
   345. "8 MB": 8.1 MB. All close enough.
3. "No existing row under `state/cves/` is rewritten." As a fact about the repo this
   is wrong: fires and the watch rewrite existing rows every day (section 3). It can
   only mean: not rewritten because of this task.
4. "Reuse its reading of ranges. Do not write a second parser." The reading is not a
   function that can be called without an installed version and a rule of the naming
   table (section 5). Reuse is limited to `_OPEN` and `parse`. A plain conversion of
   one `versions[]` entry is new code, however small.
5. `rows_since` reads like the fixed first day of the rows. It is derived from the
   parts the site lists and moves with the 90 days (section 3).
6. "The rows are published": a whitelist of fifteen keys is. `way`, `auto`, `impact`,
   `seen` and `mod` are not (`site/cve_stream.py:363`). Part 6 says the new fields
   "appear in the existing parts of `data/vulns/`". They appear only when `_KEPT`
   names them. A row that a rule or a fire decided about stands in `decided.json` and
   in its day part, so its new fields are published twice.
7. "It holds no vector, no second score, no CPE and no version range": true. Missing
   beside it: the row holds one product of the record and a count of the others
   (`more`), not the products.
8. The comment at `tools/vuln_rows.py:38` ("The largest day has 958 KB") is stale:
   1,095 KB. Not in the task context, but the plan leans on that limit.

## 13. Size, measured

Method: the raw records of 23,139 of the rows on file, from the local cache of the
CVE list. For each, the new facts were serialized the way a row is (compact JSON): a
list of score objects, and a list of product objects with CPE, package, ranges and
fixed versions. Sketch code, not the implementation, so the numbers are within some
ten percent.

| Variant | Added per row (mean) | Rows cut | Largest day file (2026-12-08, 1.10 MB today) | `state/cves/` per year at 669 rows a day |
|---|---|---|---|---|
| Today | 0 | | 1.10 MB | 84 MB |
| Every score with vector only | +182 B | 0 | about 1.6 MB | 129 MB |
| All facts, no cap | +838 B | 0 | 4.58 MB | 289 MB |
| Products of a row at most 8,000 bytes | +774 B | 115 (0.5%) | 4.38 MB | 273 MB |
| Products of a row at most 4,000 bytes | +743 B | 245 (1.1%) | 4.31 MB | 266 MB |
| Products of a row at most 2,000 bytes | +687 B | 1,263 (5.5%) | 3.85 MB | 252 MB |
| Products of a row at most 1,000 bytes | +514 B | 4,019 (17.4%) | 3.02 MB | 210 MB |
| At most 20 products and 20 ranges | +754 B | 351 (1.5%) | 4.31 MB | 268 MB |
| At most 8 products and 8 ranges | +673 B | 1,799 (7.8%) | 3.50 MB | 249 MB |
| No commit ranges, no collection address, no separate list of fixed versions | +635 B | 0 | 4.16 MB | 239 MB |

Per row without a cap: median +501 B, 95th percentile +2,297 B, largest +127,505 B.

Where the bytes go (19.4 MB over the 23,139 records): ranges 5.82 MB (2.12 MB of it
ranges of commits), scores 4.21 MB, product names 2.11 MB, fixed versions 1.50 MB,
vendor names 1.18 MB, collection addresses 1.04 MB, CPE 0.97 MB, `defaultStatus`
0.84 MB, package names 0.56 MB, package URLs 0.19 MB.

Compressed the way git stores an object (zlib): 47 bytes a row today, 57 with every
score, 111 with scores and products under the 4,000 byte cap. So new rows cost about
27 MB a year in git instead of 11.5 MB, before the rewrites of files, which git
stores as whole new objects until it packs them.

What follows:

- **The limit of 4 MiB a file falls on the next large release day in every variant
  that keeps the products**, unless the cap is so hard that one row in six is cut.
  A file over the limit is not a warning. `write` reads the file first with
  `whole=True` and raises `Damaged`, so that fire or watch writes no row at all
  (`vuln_rows.py:250-255`, `:307`), and `load` drops every row of the file from the
  read (`:256-257`). The second Tuesday of January is 2027-01-12.
- **Where the facts stand does not change the bytes.** A file beside the rows would
  hold the same 3.5 MB for that day. Only what is kept decides the size.
- ADR 0074 reopens at 200 MB for `state/cves/`. With all facts that is reached about
  eight months after the change, with scores alone after about eighteen.
- On the site the day parts split themselves at `PART_MAX` (`_parts`,
  `site/cve_stream.py:484-514`). 90 days of day parts grow by about 45 MB with the
  4,000 byte cap. `data/vulns/` is 8.4 MB today for 32 days.

## 14. The smallest design I would choose

**In the row.** One reader, writer, merger, check and site loader exist for rows. A
file beside them needs a second one of each (section 9) and saves no byte.

### Keys, appended to `ROW_KEYS` in this order

| Key | Value | From |
|---|---|---|
| `cvss` | every score a source gives, in the order of the record, then of the marks. Each `{"score", "version", "severity", "vector", "by", "at"}`. `severity` only as the source writes it. `by` as today: `cna`, `cisa`, `other`, `euvd`. `at` is the day the container of the record was last updated, absent on a mark | `trim` (`vuln_sources.py:282-297`), marks (`vuln_feeds.py:175-185`) |
| `kev` | `{"added", "due", "ransomware"}` as the catalogue states them, `ransomware` in small letters | `read_kev_rows` (`vuln_sources.py:453`), `kev_mark` (`vuln_stream.py:153`) |
| `links` | the address behind a claim, by the word of the claim: `{"kev": [...], "ref": [...], "euvd": [...]}`. `kev` is the reference of the record's KEV metric. `ref` are the references tagged `exploit`, three at most. Microsoft's is `ref` of the row already | `trim` (`:290-291`, `_poc` `:270-274`), `_euvd_marks` |
| `affected` | the products of the record in its order, each `{"vendor", "product", "vendor_id", "product_id", "cpe": [...], "package", "purl", "collection", "default", "ranges": [...], "versions": [...], "fixed_versions": [...], "ranges_complete"}` | `trim` (`:299-300`), `Names` |
| `cut` | how many products the cap left out. Absent when none | the cap |
| `unstated` | what no source that was read states: `cvss`, `affected` | `build` |

Inside a product:

- Every value is the record's own string. `cpe` holds the strings of `cpes` as
  written, in either form. `package` is `packageName`, `purl` is `packageURL`,
  `collection` is `collectionURL`, `default` is `defaultStatus`. None is ever built.
- `ranges`: one `{"scheme", "introduced", "fixed"}` or `{"scheme", "introduced",
  "last_affected"}` for each affected entry with `lessThan` or `lessThanOrEqual`.
  `scheme` is the record's `versionType` as written, absent when it gives none.
  `introduced` is `"0"` when the record's start is one of `vuln_engine._OPEN`. An end
  of `*` gives `introduced` alone.
- `versions`: the exact single versions the record calls affected.
- `fixed_versions`: every `lessThan` of an affected range and every `changes[]` entry
  that turns to `unaffected`.
- `ranges_complete` is false when the product has no `versions[]`, when
  `defaultStatus` is `affected`, when an entry has `changes[]`, a status `unknown`, or
  a version that is words or empty, and on every product of a row with `cut`. This
  follows the strict count of section 5, except that an explicit `defaultStatus`
  `unknown` counts like a missing one, which the record format reads the same way.
  The coordinator should confirm that one point.
- `vendor_id` and `product_id` only when `Names.vendor_id` and `Names.product_id`
  return one.
- The conversion is one small function beside `_Range` in `tools/vuln_engine.py`, so
  that the reading of `versions[]` stays in one file. It compares nothing.

The cap: the products of one row take at most 4,000 bytes. 1.1% of rows are cut.

`unstated` is the explicit status. It is needed because a key without a value is
dropped (`vuln_rows.py:125`), so "no score" would look like an old row. A row of the
new kind always has `cvss` or names it in `unstated`. That is also how a consumer
tells a new row from an old one, since `seen` is not published.

### The status vocabulary for exploitation

The sources make four statements and no more:

| Statement | Who makes it | In the row |
|---|---|---|
| exploited | `kev` (the catalogue, with a day), `cisa` (SSVC `active`, with a day), `euvd` (`exploitedSince`), `msrc` (the flag, without a day) | `exploited.by`, `exploited.since`: as today |
| a public exploit is known | `cisa` (SSVC `poc`), `cna` (the author's text), `ref` (a reference tagged `exploit`) | `poc`: as today |
| assessed, no exploitation known | CISA's SSVC `none`, with its day. Microsoft's flag `No` | no key of its own. It can be read from the row: `auto` or `impact` is there and `cisa` stands in neither list |
| nothing stated | everybody else | none of the above |

So no new status word is needed. `kev` and `links` add the details and the addresses
to the first two. I would not add a key for the third: it is dated, it ages, and only
one source gives it for most flaws. The contract page can say how to read it.

**A weaker status becomes an event.** One new kind in the history, `weaker`, with the
reason in `why`: `kev-removed`, `cisa-not-active`, `no-public-exploit`. These are the
three changes the code can see (section 7). `euvd` and `msrc` never weaken, because no
read says so. The event is written where rows are written (`vuln_stream.py:1106`,
`:1236`), from the old line and the new row, with `facts` as every event has them.
The word `withdrawn` is taken: it ends a due finding (ADR 0072).

### The cut for "from now on"

`FACTS_DAY` in `tools/vuln_rows.py`, the day after the change lands. `build` adds the
new keys only when `(old.get("seen") or today) >= FACTS_DAY`. `data/vulns/index.json`
gets `facts_since` with that constant, next to `rows_since`
(`site/cve_stream.py:453`). An older row never gains a key and is otherwise rewritten
as today.

### One thing the design cannot avoid

`FILE_MAX` rises, for example to 16 MiB (`tools/vuln_rows.py:38`), and a decision
record amends ADR 0074 with the new sizes and new reopen numbers.

## 15. The files it touches

- `tools/vuln_sources.py`: `trim` returns the new facts under new keys beside `cvss`
  and `affected`, which keep their shape. `read_kev_rows` keeps two more fields.
- `tools/vuln_feeds.py`: a mark keeps the vector of its score, and EUVD's id.
- `tools/vuln_engine.py`: the small conversion of one `versions[]` entry.
- `tools/vuln_rows.py`: `FACTS_DAY`, `FILE_MAX`, `build` (the gate, the carry-over
  from the old row when the record was not read, the cap, `unstated`), and a `names`
  argument.
- `tools/vuln_stream.py`: `kev_mark`, the `names` argument at the calls of `build`
  (`:176`, `:181`, `:201`, `:408`, `:1436-1437`), `without_kev` (drop `kev` and
  `links.kev` too), the pick at `:364` (see the risks), the `weaker` events at `:1106`
  and `:1236`.
- `tools/vuln_history.py`: `ORDER` (`:39`), the header, the event.
- `tools/merge_state.py`: `ROW_KEYS`, `ROW_UNITS`, `join_row` for `kev` and `links`,
  `HISTORY_ORDER` (`:1071`).
- `site/cve_stream.py`: `_KEPT` (`:363`), `_whole` (`:278`), `ROWS_COMMENT` (`:469`),
  `facts_since` (`:453`), the sentence on the page (`:904`). `site/cve_history.py`:
  `WHAT_WORDS` (`:49`), `_ORDER` (`:61`). `site/data_keys.json:74`.
- Tests and fixtures: `tools/test_vuln_rows.py`, `tools/test_vuln.py`,
  `tools/test_vuln_feeds.py`, `site/test_cve_pages.py`, new raw records and a KEV
  listing under `tools/fixtures/vuln/`.
- Docs: `docs/pipeline.md` § Vulnerability rows, `docs/vulnerability-layer.md`, one
  decision record that amends 0074.

Not touched: `config/fork-manifest.yaml`, `tools/publish_run.py`, the workflows,
`tools/vuln_rules.py`, `vuln_engine.score`, `config/vulnerability-rules.yaml`, the
estate (`RULES` in `tools/vuln.py:77` stays, because `rec["affected"]` and
`rec["cvss"]` keep their shape).

## 16. Risks

1. **Size.** About 3.2 times the bytes per new row, 266 MB a year in `state/cves/`.
   If the budget of the plan does not hold that, the choice is what to keep, not
   where: scores, KEV details and links alone cost 129 MB a year and leave the
   products out. Leaving out ranges of commits saves about a tenth.
2. **The 4 MiB limit** stops every write on a large release day if `FILE_MAX` is not
   raised in the same change. The first such day is 2027-01-12.
3. **More rewrites.** A row is rewritten when any key differs. A record that only
   reorders or extends its version list rewrites the row, where today it does not.
   The same makes more rows under `older/` (section 3). Neither is measured. Git
   stores each rewritten day file as a new object.
4. **The merge.** `kev` and `links` need their own line in `join_row`, or a merge can
   keep `kev` in `exploited.by` and lose the details. The facts of one record should
   be one unit.
5. **KEV details that change later.** CISA changes `knownRansomwareCampaignUse`
   without a new listing (`tools/kev_window_diff.py:302` says so). The read rebuilds
   a row only when its line and the catalogue disagree about the listing itself
   (`vuln_stream.py:364`). The pick has to take the listed rows on file as well (79
   today), or the details go stale.
6. **Old code beside new rows.** A fire that started before the change and merges
   after it keeps the new keys of other rows (unknown keys merge as units) and writes
   its own new rows without them. `vuln.py check` of old code reports the new keys as
   unknown. A new `what` in the history stops old code (`Damaged`,
   `vuln_history.py:70`) and an old merger (`MergeError`, `merge_state.py:1094`). So
   the code lands first, and the first `weaker` event may be written only after the
   open branches of fires are merged. Check which copy of `tools/merge_state.py` the
   workflow runs.
7. **A history line without a decision.** A `weaker` event for a CVE that no rule
   raised makes a history line with no deciding event. `site/cve_history.py` and
   `vw.status` need a test for it.
8. **Text from outside.** CPE strings, package names, versions and addresses come
   from records anybody can write. `trim` checks a vector by pattern (`:295`) and an
   address by pattern (`:302`), and `build` runs `vs.safe` over the row (`:125`). Each
   new string needs a length and a pattern, and the site masks what it publishes
   (`build_rows`, the `mask` pass).
9. **CPE in two forms.** 69% of the CPE strings in records are in the 2.2 URI form.
   Kept as written, a consumer has to read both. Converted, the repo would build a
   name, which Part 1 forbids.
10. **Ids age.** An id is the answer of the day the row was built (section 6).
11. **A row that only marks made** (an advisory without a CVE, a KEV listing while the
    CVE list was unread) has no record. It gets `cvss` from its mark and nothing
    else, and `unstated` must not claim that a record said nothing. `src` without
    `cve` tells a consumer that no record was read.
12. **The first day.** Rows first read between the landing and `FACTS_DAY` carry no
    facts, by design. A late merge of an old fire can add a few after it. `unstated`
    or `cvss` on the row is what a consumer relies on, not the day alone.

## 17. Left out of the design, on purpose

- A key for "assessed, no exploitation known". Readable from the row already.
- `cpeApplicability` (7,894 records). It restates products and ranges in another
  form, and it would add a second reading of the same statement.
- `affected` of ADP containers (30 records).
- The `unaffected` entries (27,956). Where they are the only statement,
  `ranges_complete` is false and the record stays the source.
- `platforms`, `repo`, `modules`, `programFiles`.
- KEV's `requiredAction` and `notes`: free text.
- Ranges and patched versions of GitHub advisories without a CVE. They are in memory
  (`tools/fetch_source.py:3654-3659`) and would be a small addition later.
- EPSS, in any form (section 8).
- A converted CPE 2.3 name, a constructed package URL, an id for a name that
  `Names` does not know.

