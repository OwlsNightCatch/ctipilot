# Done: stream `site-rows`, the facts of a CVE on the site

Nothing is committed. The facts store is empty on this branch (`state/cve_facts/` does not exist), so every proof below comes from a fixture store, and the real build shows the empty case.

## Files changed

| File | What |
|---|---|
| `site/cve_stream.py` | `load_facts` (reads `state/cve_facts/` through `tools/vuln_facts.py`, the first day through `vuln_facts.Since`), `_fact_parts`, `_fact_text`, `_sized`, `coverage`, `FACT_WORDS`. `build_rows` takes `fact_lines`. `index.json` gains `facts_since`, `facts_parts[]`, `coverage`, `words.facts`, and `sha256` on every `parts[]` item. The page gets the place for the facts and one sentence under "What this page cannot show" |
| `site/assets/js/vulns.js` | `showFacts`: for a search that is one CVE id, the facts under the row |
| `site/build.py` | Three small edits: the call of `load_facts`, the argument `fact_lines=`, and the words of the module docstring and of `llms.txt` (parts with `sha256`, `facts_parts[]`, `facts_since`, `coverage`, the state `weaker`) |
| `site/test_cve_pages.py` | 52 new checks in three sections (203 before, 255 now) |
| `site/test_build.py` | Facts in the small repository, 7 new checks, the second build |
| `site/test_vulns.js` | New. Runs `vulns.js` without a browser on the files of a build and prints what a search shows |
| `site/README.md`, `docs/pipeline.md` § Facts of a CVE | The files, the keys, the state `weaker` |

Not touched: `site/data_keys.json` (see Open questions), `site/assets/css/site.css`, anything under `tools/`, `prompts/`, `state/`, `entries/`, `runs/`, `retros/`.

## What was built

- **Parts of their own (D22).** `data/vulns/facts/day/<YYYY-MM-DD>.json` for the CVEs published on a day, `data/vulns/facts/older/<YYYY-MM>.json` for a month of CVEs from before the first day of the rows. These are the files of the store, so the day of publication alone says where a line stands. A part is `{"schema":1,"part":"facts/day/<date>","lines":[…]}`, one store line per text line, in the order of the ids. A part above 4 MiB is cut like a row part (`-2`, `-3`). No row part changed a byte.
- **Only the facts of rows that stand in a row part are published.** A tracked older row that did not change in 90 days stands in no part, and its line stays in the store.
- **Empty store.** `facts_since: null`, `facts_parts: []`, and no `facts/` folder. I find that cleaner than an empty folder or an empty file: nothing claims to be a part, and the index says in `coverage.text` that no row has facts yet.
- **Item 5, the state `weaker`.** `site/cve_history.py` already has words for it and `docs/pipeline.md` names it. Missing and fixed: the docstring of `site/build.py`, the line of `llms.txt`, two places of `site/README.md`.

## The index of a fixture build (the new keys and `parts[]`)

```json
"rows_since": "2026-12-20",
"facts_since": "2026-12-18",
"parts": [
 {"bytes": 2171, "damaged": false, "day": null, "file": "decided.json", "kind": "decided", "rows": 8, "sha256": "4fa348caa920b849cd866ae2b4dfb8a7286f89c932f864073c5447d815c6e9cc"},
 {"bytes": 239, "damaged": false, "day": null, "file": "on-file.json", "kind": "on-file", "rows": 1, "sha256": "ea63d44f6641935ae2f124a990804e38335be295a8a34b6082192930a3e88671"},
 {"bytes": 257, "damaged": false, "day": null, "file": "older.json", "kind": "older", "rows": 1, "sha256": "beaee6cf79f51d040a573207b112f8c98988c02217a0defc38ef07004ccbdbc7"},
 {"bytes": 2242, "damaged": false, "day": "2026-12-20", "file": "day/2026-12-20.json", "kind": "day", "rows": 7, "sha256": "4597755dabae4a6458182e22d83b688164fd5f82dc493954d28f3240f1ca6ab2"}
],
"facts_parts": [
 {"bytes": 8239, "file": "facts/day/2026-12-20.json", "kind": "day", "lines": 4, "pub": "2026-12-20", "sha256": "5d58c882e0619879ed246b537e80f9b1c7775a26ba1501f4528b838b6ba1ccf7"},
 {"bytes": 151, "file": "facts/older/2026-08.json", "kind": "older", "lines": 1, "pub": "2026-08", "sha256": "e1a501ee9159250ecfc3739b7247a1b4a228f95393d39c17221063824f7d89bb"}
],
"coverage": {
 "computed": true, "reviewed": false,
 "sources": ["cve-list", "kev", "epss", "euvd", "msrc", "github"],
 "rows_from": "2026-11-27", "row_absent": "no statement", "facts_absent": "no statement",
 "text": [
  "Six public sources feed one row per CVE: the CVE list, CISA KEV, EPSS (read, not stored), ENISA's EUVD, Microsoft and GitHub.",
  "Rows start with the CVEs published on 2026-11-27. An older CVE gets a row only when its record changes after that day.",
  "This site lists the rows of 90 days, every decided row and the older rows that changed in that time. A missing row is no all-clear.",
  "The facts of a CVE (every score, the KEV listing, the products with their version ranges) exist only for rows first written on or after 2026-12-18. A row from before that day has no facts line and gets none.",
  "This site holds the facts of the rows it lists, in the files of facts_parts.",
  "A row without a facts line says nothing: not that it has no score, and not that it names no product.",
  "Rows and facts are computed from public records, without a model. Nobody reviewed them."
 ]
}
```

`facts_since` is the earliest `seen` of a row with a line, read from the two stores at build time. No constant.

## One facts part of it

`facts/older/2026-08.json`, whole:

```json
{"schema":1,"part":"facts/older/2026-08","lines":[{"id":"CVE-2099-30003","cvss":[{"score":6.1,"version":"3.1","by":"euvd"}],"unstated":["affected"]}]}
```

One line of `facts/day/2026-12-20.json`, as the store holds it:

```json
{"id":"CVE-2099-30001","cvss":[{"score":9.3,"version":"4.0","severity":"CRITICAL","vector":"CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:H/VI:H/VA:H/SC:N/SI:N/SA:N","by":"cna"},{"score":8.8,"version":"3.1","by":"cisa"},{"score":7.0,"version":"3.1","by":"other"}],"kev":{"added":"2026-12-22","due":"2027-01-12","ransomware":"Known"},"links":{"kev":["https://vendor.example/advisory/1"],"ref":["https://research.example/write-up","https://code.example/poc"]},"affected":[{"vendor":"Example","product":"Example Gateway","vendor_id":"vendor:example","product_id":"product:example-gateway","cpe":["cpe:2.3:a:example:gateway:*:*:*:*:*:*:*:*","cpe:2.3:o:example:gateway_os:*:*:*:*:*:*:*:*"],"package":"example-gateway","purl":"pkg:generic/example-gateway","collection":"https://packages.example/","default":"unaffected","ranges":[{"scheme":"semver","introduced":"9.0.0","fixed":"9.0.7"},{"introduced":"0","last_affected":"8.4.2"},{"scheme":"custom","introduced":"10.0"}],"versions":["7.1","7.2"],"fixed_versions":["9.0.7"],"ranges_complete":true}]}
```

## How the page loads and shows the facts

The search runs as before. When the search is one CVE id and a row with that id (or with it in `also`) is found, `showFacts` fills `<div class="more-text" data-vn-facts>` under the rows:

1. It takes the row's `pub`. Before `coverage.rows_from` the part is `older` with the month, else `day` with the day. It looks that up in `index.facts_parts`.
2. No part: it says "No facts on file for this CVE." with the first day of the store and "A row without them says nothing about scores, products or versions." No file is asked for.
3. A part: it loads that part (all pieces of a cut day) and no other, keeps it for the next search, and shows the line. On a failed load it says so and offers "Try again".

Shown, from the fixture (text of the page, tags left out):

```
What public records state about CVE-2099-30001
Computed from public records, not reviewed.
Score      9.3, CVSS 4.0, CRITICAL, by the record's author   CVSS:4.0/AV:N/AC:L/…
Score      8.8, CVSS 3.1, by CISA
Score      7.0, CVSS 3.1, by another party in the record
CISA KEV   Listed on 22 Dec 2026
Action due 12 Jan 2027
Ransomware use   Known, in the catalogue's word
Behind the listing     https://vendor.example/advisory/1
Tagged as an exploit   https://research.example/write-up  https://code.example/poc
Products, 1
Example Gateway
Affected   From 9.0.0 up to, not including, 9.0.7 (version scheme semver)
           From the first version up to and including 8.4.2
           From 10.0 with no end stated (version scheme custom)
Single versions  7.1, 7.2      Fixed in  9.0.7
Other versions   unaffected, in the record's word
Version data     Every statement of the record about affected versions is listed here.
Package, Package URL, Collection, CPE, Ids on this site
```

Cuts (`cut`, `cpe_cut`, `ranges_cut`, `versions_cut`), `unstated` and `ranges_complete: false` each have their own sentence. A list longer than 8 folds into a closed block.

Components: `dl.pairs`, `details`/`summary`, `code`, `.more-text`, `.muted`. No new class, no inline style or script. All wording stands in `FACT_WORDS` in Python and reaches the script through `index.words.facts`. Every value is set as text (`textContent`, `createTextNode`). A link is made only for an address that starts with `http://` or `https://`, with `rel="noopener noreferrer"`. The harness throws on any `innerHTML`, and the hostile fixture (markup, `javascript:` and `data:` addresses, a number where a list belongs, a broken count) yields no tag outside the allowed set and one link, the https one.

## Proof of determinism

- `site/test_build.py`: "a second build with no change writes no file, the index of the rows with its sha256 values included": the second build of the small repository prints `writes=0`, and no file differs.
- `site/test_cve_pages.py`: two builds of the fixture give equal bytes for every file, and a change of one line changes the bytes and sha256 of its part and of the index, and of no other part.
- The real build, second run: `writes=0 skips=15733`.

The sha256 follows from the bytes of the part alone. The index holds no clock of its own beyond `built`, which was there before.

## Size

| | Before | After |
|---|---|---|
| Site | 294.6 MiB in 15,732 files | 294.6 MiB in 15,733 files |
| `data/vulns/` | 9,584,086 bytes | 9,591,233 bytes |
| `data/vulns/index.json` | 34,483 | 39,082 bytes |

The one new file is the page of record 0085, from another stream. The 7 KB are the index: 38 sha256 values, `coverage`, `words.facts` (1.9 KB).

A year, by my count from `docs/measurements/2026-12-28-matchable-data-size.md` (771 rows a day, 922 bytes of facts a row): the 90-day window holds about 69,400 rows, so about 61 MiB of facts, and it stops growing once the window is full. The decided rows older than 90 days keep their line: about 23 a day, about 10 MiB more at 12 months. Together about 71 to 74 MiB, inside the 100 MiB of the budget. The index grows by about 160 bytes a listed facts part: about 100 day parts and up to about 300 months of older CVEs, so about 65 KB. This is an estimate. None of it is measured, because the store is empty.

## Last lines of each command

```
python3 site/test_cve_pages.py   -> 255 of 255 checks passed
python3 site/test_build.py       -> All tests passed.            (exit 0, 2 browser checks skipped: no browser starts here)
python3 site/test_components.py  -> All component tests passed.
python3 site/build.py            -> … writes=6764 skips=8969 / site size: 294.6 MiB in 15733 files
python3 site/build.py (second)   -> … writes=0 skips=15733   / site size: 294.6 MiB in 15733 files
python3 tools/check_run.py --all -> summary: 40 pass · 1 warn · 0 fail · 16 acknowledged
                                    (the warning: duration of the audit run 2026-12-27T1406Z)
```

The first build wrote 6,764 files because `vulns.js` changed and with it the cache-bust value in every page. No build printed a warning. No test failed in the files of the other implementer.

## Not done, not proven

- **`node site/browser_check.js` did not run** (no browser in the sandbox), and it has no case for the facts view. By hand, on a build with a real facts store: `/vulnerabilities/?q=<CVE with a line>` at 320, 390 and 1440 px in both themes. A long vector, CPE name and address must wrap and the page must not scroll sideways. The folds and "Try again" must be large enough to tap. The console must show no policy error. Then a CVE without a line, and a search with two results (no facts shown).
- **No real facts line was ever built.** Sizes, the cut of a large day and the build time are fixture results or estimates.
- **Build time.** `load_facts` reads every row file and every facts file once for the first day. I estimate 1 to 2 seconds at 12 months. Not measured.
- A facts line is checked by `vuln_facts` at the top level only. The page guards each value by type, but a schema for a line is the next stream's.

## Open questions

1. **`site/data_keys.json` is not extended.** The brief of `site-data` gives that file to the next stream. To add there: `coverage facts_parts facts_since` on `vulns/index:`, `sha256` on `vulns/index:parts[]`, and the new types `vulns/index:facts_parts[]` (`bytes file kind lines pub sha256`) and `vulns/index:coverage` (`computed facts_absent reviewed row_absent rows_from sources text`). The check passes today because a type without an optional key may gain one.
2. **`facts_parts[]` stands beside `parts[]`, not inside it.** A reader of `parts[]` that takes every item for rows keeps working. Say if one list is wanted.
3. **Facts of rows outside every row part are not on the site.** A matcher that wants every line needs the store, or the window must grow. This keeps the budget.
4. **`coverage.rows_from` beside `rows_since`.** `rows_since` is the first day this build lists, `rows_from` the first day of the row store. The names are close. I renamed nothing.
5. **Older months.** One facts part per month of publication can mean some hundred small files. One file per year would list fewer and load more for one CVE.

## Fix round

Nothing is committed. Where this section and the sections above differ, this section holds. D38 is built, and by my count it does not fit the budget it names: see "The size of a year" before it is committed.

### The final keys (for the schemas of `site-data`)

`data/vulns/index.json`, top level. New in this stream: `coverage`, `facts_parts`, `facts_since`, `facts_unread`.

```
_comment built counts coverage days facts_parts facts_since facts_unread families holes last_read
parts rows_since rules schema sources status today totals unread_sources vendor_run words
```

| Path | Keys | Notes |
|---|---|---|
| `parts[]` | `bytes damaged day file kind rows sha256` | `sha256` is new, lower-case hex of the file's bytes |
| `facts_since` | a day `YYYY-MM-DD`, or `null` | the earliest `seen` of a row with a line. `null` while no row has one |
| `facts_unread` | integer, 0 or more | lines and files of the store that this build left out |
| `facts_parts[]` | `bytes damaged file kind lines pub rows_listed sha256 unread` | all always present. `kind`: `day` or `older`. `pub`: `YYYY-MM-DD` for `day`, `YYYY-MM` for `older`. `lines`, `rows_listed`, `unread`: integers. `damaged`: boolean. `file`: `facts/day/<pub>.json`, `facts/older/<pub>.json`, with `-2`, `-3` before `.json` for a cut day |
| `coverage` | `computed facts_absent facts_complete_from reviewed row_absent rows_from sources text` | `computed` true, `reviewed` false, `sources[]` six keys, `rows_from` a day, `row_absent` and `facts_absent` the string `no statement`, `facts_complete_from` a day or `null` (the value of `facts_since`), `text[]` seven sentences |
| `words.facts` | `added again by collection complete cpe cut damaged due first fixed fixed_in fold from ids incomplete kev kev_link label last listed loading lost more more_products never no_products no_score none nothing open own_word package products purl ranges ransomware record_word ref rest scheme score since stated title unnamed unread versions who` | strings, `who` is a map of words |

A facts part, `data/vulns/facts/day/<date>.json` or `facts/older/<YYYY-MM>.json`:

| Key | Value |
|---|---|
| `schema` | `1` |
| `part` | the file name below `data/vulns/` without `.json` |
| `lines[]` | one object per CVE in the order of the ids, with the keys of a store line (record 0084): `id`, `cvss[]`, `kev`, `links`, `affected[]`, `cut`, `unstated[]`. A key without a value is left out |
| `unread[]` | ids of lines of this store file that were left out. Always present, empty in the normal case. For a cut day they stand in the first part |

What the three marks of a facts part mean:

- `rows_listed`: how many of its lines belong to a row that stands in a row part of `parts[]`. Equal to `lines`: every row is on the site. 0: none is.
- `unread`: how many lines were left out whose id could be read. The ids stand in `unread[]` of the part file.
- `damaged`: true when a line or the file was left out and no id could be read for it. Then any CVE of that day without a line may be the one.

### What changed, by the coordinator's points

1. **D38.** `load_facts` reads every file of `state/cve_facts/` and writes one part for each, whether a row of the line is listed or not. It handles one file at a time and takes no row of the page. Row parts are untouched: the test compares their bytes with a build without the store. `tools/` is untouched. The page behaves as before. `coverage.text[4]` now reads "This site holds every facts line of the pipeline's store, in the files of facts_parts, also for a row it lists no more. A line that could not be read is left out and counted in facts_unread."
2. **A cut day** still loads all its parts. `site/README.md` says so in one sentence.
3. **A damaged line or file.** It is left out, counted in `unread` or marked `damaged`, and counted in `facts_unread`. The page says "The facts of this CVE are on file, and they could not be read." when the id is named, and "A file of facts that may hold this CVE could not be read in full, so its facts may be missing here." when the part is `damaged`. It never says "No facts on file" for either. `facts_since` does not move: the ids of unreadable lines are read with a pattern and still count, also for a file above 16 MiB. **Which lines the store's check names:** `python3 tools/vuln.py check` names a line that cannot be parsed, a line of another shape, a file above the mark and a file with a wrong name. For these the build prints no warning. They stand in `holes[]` and on the page.
4. **A number that is no JSON number.** `NaN`, `Infinity` and `1e999` cost their line by rule 3, and every part is JSON for a strict reader (tested with a parser that refuses the constants). The store's check lets such a line pass, and so does `readback`. So here the build does print a warning. That is a gap in `tools/vuln_facts.py` (`_valid` or `_shape`), which is not mine to change.
5. **`site/data_keys.json`** is left to `site-data`. The keys are above.
6. **`node site/test_vulns.js`** without arguments, or with a list that is no JSON, prints one usage line and ends with code 2. A search takes `days`. New cases: a CVE published 16 days ago (not found with 7 days, found with `days: "all"`, facts from the part of its day), and a day in two parts (both loaded, a CVE of either shows its facts).
7. **Marks.** `content_model.without_unseen(value, marks=True)` removes U+061C, U+200B to U+200F, U+2028, U+2029 and U+FEFF beside what it removed before (which already held U+202A to U+202E and U+2066 to U+2069). The facts lines use it. I did not widen the rule for every text: an existing test keeps a joiner inside a sign and Hebrew letters in a finding ("other letters stay"), and a wider rule would change published pages. So the default is as it was, and a row keeps its bytes. `vulns.js` removes the same marks from every text and address it shows, as a second guard, tested on a part that still holds them. The README says that the site's copy of a text may differ from the store's by these characters.

### The size of a year, by my count

Record 0084 gives the line sizes: 700 new records a day of 846 bytes, 71 older ones of 2,211 bytes.

| | |
|---|---|
| One day of lines | 700 × 846 + 71 × 2,211 = 749,181 bytes. In a part one byte more a line: 749,952 bytes, 0.715 MiB |
| 90 days | 64.4 MiB |
| **12 months** | **273.7 MB, 261.0 MiB.** Record 0084 says the same of the store: "about 274 MB after 12 months" |
| **The 100 MiB mark** | **reached on day 140 of the store, about 4.6 months after its first day.** With a first day in early January 2027 that is the second half of May 2027. The store then holds about 105 MB |
| Files after 12 months | 365 days, about 12 second parts of patch days, and one file for each month of older CVEs with a line: 55 months have a row after one month, at most about 335 exist. So 530 to 710 files |
| `index.json` | 217 bytes for each facts part: 115 to 155 KB more, from 40 KB today |
| The site as a whole | the measurement expects 741 MiB after 12 months without the facts. With all of them about 1,000 MiB, so the 1 GB mark comes at about 12 months and not in mid 2028 |
| Build | measured on a synthetic store of 90 days (69,390 lines, 56.5 MiB): 3.2 seconds, 177 MiB at the peak. A year by that rate: about 15 seconds in every build, a fire's build included, and several hundred MiB of memory, because the build holds the text of every part until it is written. The memory of a year is an estimate, not measured |

**D38 rests on a number that belongs to the other design.** The review's "about 70 MiB and 430 to 470 files" is its count for the site as it was, with the facts of the listed rows only. For all 12 months the same review says 261 MiB (§ 7, "All 12 months on the site would be 261 MiB, and the site does not carry that"). So as built, D38 passes the operator's 100 MiB in month five and holds 2.6 times the budget after a year. I built what was decided, because it can be built without the row parts and without `tools/`, and it is one loop to bound. The decision is the operator's. The ways I see:

- Raise the budget to about 265 MiB at 12 months, and accept the 1 GB mark a year earlier.
- Keep the facts of a fixed number of days. 130 days are 93 MiB. The parts are files by day, so this is a bound in the loop of `load_facts`, and `coverage.facts_complete_from` then names the first day kept, which is why that key stands beside `facts_since`.
- Go back to the facts of the listed rows (about 70 MiB), with `rows_listed` gone.
- Write shorter keys in the store, which record 0084 counts at 13.2% less. That alone does not reach the budget.

### Commands, last lines

```
python3 site/test_cve_pages.py   -> 276 of 276 checks passed
python3 site/test_build.py       -> All tests passed.            (exit 0, the two browser checks skipped)
python3 site/test_components.py  -> All component tests passed.
python3 site/build.py            -> … writes=6766 skips=8968 / site size: 294.7 MiB in 15734 files
python3 site/build.py (second)   -> … writes=0 skips=15734   / site size: 294.7 MiB in 15734 files
python3 tools/check_run.py --all -> summary: 40 pass · 1 warn · 0 fail · 16 acknowledged
                                    (the warning: duration of the audit run 2026-12-27T1406Z)
node site/test_vulns.js          -> usage: node site/test_vulns.js <folder …> '<JSON list of {q, days, lose}>'   (exit 2)
```

The first build wrote 6,766 files because `vulns.js` changed and with it the version token of every page. No build printed a warning. The one file more than before is the page of record 0086, another stream's. `index.json` of the real build: `facts_since: null`, `facts_parts: []`, `facts_unread: 0`, `coverage.facts_complete_from: null`, 40,054 bytes, no `facts/` folder.

### Files changed in this round

`site/cve_stream.py`, `site/content_model.py` (the `marks` mode), `site/assets/js/vulns.js`, `site/test_vulns.js`, `site/build.py` (two exact edits: the third argument of `load_facts` is now `mask_secrets`, and the words of `llms.txt`), `site/test_cve_pages.py` (276 checks, 255 before), `site/test_build.py` (three more checks), `site/README.md`, `docs/pipeline.md` (my paragraph "On the site" only).

### Not done, not proven

- **No real facts store was built.** The reviewer's store of 3,532 lines was in a scratch copy I do not have. D38 is proven on fixtures: a line whose row no part lists is published, `rows_listed` counts it out, and the small repository of `site/test_build.py` builds twice with `writes=0`.
- **A file that cannot be opened at all** (not its size or its content) hides its ids. Its part is `damaged`, and the first day can then be later than the true one. A file from git can always be opened, so I left it at that.
- **A line that stands in another file than its row's** is published in the part of the file it stands in. The page looks in the part of the row's day and then says "No facts on file". The store's check names such a line ("lines without a row in").
- **A line without any row** is published like every line. The page never shows it.
- `load_facts` calls `vuln_facts._read`, a private name of `tools/`, to read one file at a time. `pick` would hold a year of parsed lines in memory at once. A public reader of one file in `tools/vuln_facts.py` would be cleaner.
- `node site/browser_check.js` still did not run. The hand checks of the first report hold, plus one: a CVE of a damaged part must show the warning line in the `warn` style at 320 px.

## Fix round 2

Nothing is committed. D39 replaces D38. Where this section and "Fix round" differ, this section holds. The key tables below are the final ones.

### The final keys (for the schemas of `site-data`)

`data/vulns/index.json`, top level. New in this stream: `coverage`, `facts_parts`, `facts_since`, `facts_unread`. The keys are the same with both values of the setting.

```
_comment built counts coverage days facts_parts facts_since facts_unread families holes last_read
parts rows_since rules schema sources status today totals unread_sources vendor_run words
```

| Path | Keys | Notes |
|---|---|---|
| `parts[]` | `bytes damaged day file kind rows sha256` | `sha256` is new, lower-case hex of the file's bytes |
| `facts_since` | a day `YYYY-MM-DD`, or `null` | the first day of the store: the earliest `seen` of a row with a line, whether the site lists that row or not. `null` while no row has a line |
| `facts_unread` | integer, 0 or more | lines and files that this build left out of the facts parts because they could not be read |
| `facts_parts[]` | `bytes damaged file kind lines pub rows_listed sha256 unread` | all always present. `kind`: `day` or `older`. `pub`: `YYYY-MM-DD` for `day`, `YYYY-MM` for `older`. `lines`, `rows_listed`, `unread`: integers. `damaged`: boolean. `file`: `facts/day/<pub>.json`, `facts/older/<pub>.json`, with `-2`, `-3` before `.json` for a cut day |
| `coverage` | `computed facts_absent facts_complete_from facts_on_site facts_store reviewed row_absent rows_from sources text` | see below |
| `words.facts` | as in "Fix round" | unchanged |

`coverage`:

| Key | Value |
|---|---|
| `computed`, `reviewed` | `true`, `false` |
| `sources[]` | six source keys |
| `rows_from` | a day: the first day of the row store |
| `row_absent`, `facts_absent` | the string `no statement` |
| `facts_on_site` | `listed` or `all`: which facts lines the site holds |
| `facts_complete_from` | a day or `null`. With `listed`: every CVE published on or after this day has its line here, if the store has one. It is the first day of the row window (today minus 89 days). An earlier CVE has its line here only while its row is listed. `null` with `all`, where no day bounds the facts, and while the store is empty |
| `facts_store` | the string `state/cve_facts/`: the folder of the repository that holds every line, in the same files by day. A path, no address |
| `text[]` | seven items of words |

A facts part, `data/vulns/facts/day/<date>.json` or `facts/older/<YYYY-MM>.json`: `schema` (1), `part` (the file name below `data/vulns/` without `.json`), `lines[]` (one object per CVE in the order of the ids, with the keys of a store line of record 0084: `id`, `cvss[]`, `kev`, `links`, `affected[]`, `cut`, `unstated[]`, a key without a value left out), `unread[]` (ids of lines left out, always present, in the first part of a cut day).

`rows_listed` equals `lines` with `listed`. With `all` it counts the lines whose row a row part holds.

### What D39 changed

1. **The default is the facts of the listed rows.** A line goes out when its row stands in a row part: every CVE published in the last 90 days, every decided row, the older rows that changed in that time. All of "Fix round" stays: unread and damaged lines, strict JSON, the marks, the harness.
2. **One setting: `FACTS_ON_SITE` in `site/cve_stream.py`,** the line after `KEEP_DAYS`. Values `"listed"` (shipped) and `"all"`. It is a constant there because that is where the site holds its other limits of this data: the row window `KEEP_DAYS` and the part size `PART_MAX` are constants of the same file, and no config file holds a limit of the site's rows. `config/branding.yaml` holds identity only, and `config/vulnerability-rules.yaml` holds what a CVE becomes, not what the site keeps. The operator changes one word. `build_rows` also takes the value as an argument, which the tests use.
3. **The index says what the site holds and where the rest stands:** `coverage.facts_on_site`, `coverage.facts_complete_from`, `coverage.facts_store`, and `facts_since` as before. `coverage.text[4]` with the default: "This site holds the facts line of every row it lists, in the files of facts_parts: of every CVE published on or after 2026-09-28, and of an earlier one while its row is listed. The repository keeps every line in state/cve_facts/, one file for each day of publication and one for each month of older CVEs. A consumer who needs a line that is not here reads it there. A line that could not be read is left out and counted in facts_unread." The comment of the index and `llms.txt` say the same.
4. **`site/build.py`** hands `build_rows` the two folders (`facts_at=`) and no longer reads the facts itself, because the listed rows are known only after the row parts are made. Two exact edits. `load_facts` parses only the files that hold a listed row. Every other file is asked for its ids alone, which the first day of the store needs.

With the default the output is that of the first build plus the fixes, with two differences I know of: a part has `unread[]`, and a line is taken from the store file it stands in, where the first build took it from wherever it stood and put it into the part of its row. They differ only for a line in the wrong file, which the store's check names.

### Size, for the operator

Line sizes from record 0084: 700 new records a day of 846 bytes, 71 older ones of 2,211 bytes.

| | `listed` (shipped) | `all` |
|---|---|---|
| What the site holds | the line of every listed row | every line of the store |
| After 90 days | 64.4 MiB | 64.4 MiB |
| After 12 months | about 70 MiB | 261 MiB |
| Growth after the window is full | 5 to 8 MiB a year, the decided rows that stay listed (the review's count of 1,402 decided rows in 90 days) | 0.715 MiB a day, 21.8 MiB a month, without an end |
| The 100 MiB mark | after about five years by that rate | day 140 of the store, about 4.6 months |
| Files after 12 months | 430 to 470 (the review's count) | 530 to 710 |
| Budget of 100 MiB at 12 months | holds | 2.6 times the budget |

The 64.4 MiB are 90 days of new records (50.9 MiB) and at most 13.5 MiB of older records that changed in 90 days. None of this is measured on a real store, which is empty today.

### Tests of both values

- `site/test_cve_pages.py` (288 checks): the default leaves out the line of a row that stands in no part, `"all"` publishes it with `rows_listed` 1 of 2. The two values differ in that one part and the index, and in no row part. Same keys in both. A second build gives the same bytes in both. `facts_since` is the same in both, also when the earliest row is not listed. With a list of rows, damage in a file without a listed row costs nothing and is not counted, and an unread line of a listed row is named.
- `site/test_build.py`: the small repository builds with the default (a line without a listed row stays in the store and is not on the site, second build `writes=0`), and a copy with the one line switched to `"all"` builds twice (`writes=0` the second time, the extra part is there, and the two sites differ in that part, the index and the page of the rows only).

### Commands, last lines

```
python3 site/test_cve_pages.py   -> 288 of 288 checks passed
python3 site/test_build.py       -> All tests passed.            (exit 0, the two browser checks skipped)
python3 site/test_components.py  -> All component tests passed.
python3 site/build.py            -> … writes=6 skips=15728   / site size: 294.7 MiB in 15734 files
python3 site/build.py (second)   -> … writes=0 skips=15734   / site size: 294.7 MiB in 15734 files
python3 tools/check_run.py --all -> summary: 40 pass · 1 warn · 0 fail · 16 acknowledged
                                    (the warning: duration of the audit run 2026-12-27T1406Z)
```

The gate failed once before that: `tool-tests: test_merge_state.py` 18 of 19, while my build and two test runs ran beside it. Alone the test passes 19 of 19, and the gate run after the build ended has 0 fail. I did not find which of its tests failed under load. It is not in my files.

The real build: `facts_since: null`, `facts_parts: []`, `facts_unread: 0`, `coverage.facts_on_site: "listed"`, `coverage.facts_complete_from: null`, `coverage.facts_store: "state/cve_facts/"`, `index.json` 40,708 bytes, no `facts/` folder.

### Files changed in this round

`site/cve_stream.py`, `site/build.py` (two exact edits), `site/test_cve_pages.py`, `site/test_build.py`, `site/README.md`, `docs/pipeline.md` (my paragraph only). `site/assets/js/vulns.js`, `site/test_vulns.js` and `site/content_model.py` are as after "Fix round".

### Not done, not proven

- No real facts store was built, with either value.
- `facts_complete_from` is a day of publication, and `facts_since` is a day of first writing. They are two axes, which the comment of the index says. A schema should not compare them.
- The open points of "Fix round" stand: a file that cannot be opened hides its ids, a line in the wrong file is not found by the page, `load_facts` uses the private `vuln_facts._read`, the store's check lets a non-finite number pass, and `node site/browser_check.js` did not run.
