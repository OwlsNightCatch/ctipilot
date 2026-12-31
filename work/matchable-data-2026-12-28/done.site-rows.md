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
