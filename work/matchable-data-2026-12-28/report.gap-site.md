# Report: gap analysis of the site and its data files (step 1b)

Read only. Checked against commit `1d1d9d0` (branch `claude/steady-heron-r7m2`).
Nothing in the repo was changed except this file. `python3 site/build.py` was not
run. Sizes come from the built copy in `site/_site/` that the size subagent wrote
on 2026-12-28 20:23 (15,149 files, 284.1 MiB of bytes).

Baseline of the tests, run on this tree: `python3 site/test_build.py` passes
(1,702 checks, 16 s, exit 0). It runs `site/test_cve_pages.py` (193 checks),
`site/test_components.py` and `site/test_exports_guidance.py` (46 checks) as
subprocesses (`site/test_build.py:4550-4554`).

Line numbers without a file name are in `site/build.py`.

## 1. The data files

| File | Written by | Top keys | `schema` | Bytes | Matcher reads it |
|---|---|---|---|---|---|
| `data/vulns/index.json` | `cve_stream.build_rows` l.451-465, `cve_stream.files` l.525, written at 12289 | `_comment schema built today days rows_since status last_read unread_sources sources holes rules families vendor_run totals counts parts words` | yes, 1 | 31,484 | yes, first |
| `data/vulns/decided.json`, `on-file.json`, `older.json`, `day/<date>.json` | `cve_stream._parts` l.484, `part_text` l.521 | `schema part rows` | yes, 1 | 523,670 / 430,707 / 742,461 / 32 day files, largest 1,030,381. All parts: 8,709,096 bytes, 25,763 row copies | yes |
| `data/cves.json` | `build_cves_payload` l.5673, extended in `main` l.12017-12020 | `_comment generated_at cves kev_catalogue mentions` | no | 1,344,137 | yes (what the entries say per CVE) |
| `data/cves.csv` | `cves_csv` l.5744-5786 | 16 columns | cannot | 751,005 | optional, same facts flat |
| `data/cve-history.json` | `cve_history` payload, written at 12282 | `_comment cves status` | no | 1,850,602 | optional (what was decided) |
| `data/hunts.json` | `build_hunts` l.5370-5439 | `_comment generated_at window_days items` | no | 306,006 | yes, for detection (30 days only) |
| `data/alerts.json` | `build_alerts` l.5284 | `_comment alerts generated_at window_days` | no | 202,044 | no (a feed of high and critical) |
| `data/actions.json` | `build_actions` l.5483 | `_comment generated_at items window_days` | no | 385,893 | no |
| `data/changes.json` | `build_changes` l.4939 | `_comment generated_at items window_days` | no | 472,778 | no (a trigger: what changed) |
| `data/briefbook.json` | `build_briefbook` l.5089 | `entries generated_at runs window_days` | no | 5,102,737 | maybe (35 days of entries, with `product_keys`) |
| `data/timeline.json` | `briefbook_timeline` l.5075 | same, shorter records | no | 1,751,574 | maybe (35 days) |
| `data/threat-model.json` | `build_threat_model` l.6495 | `_comment schema …` | yes (`tl.SCHEMA`, 1) | 113,471 | no |
| `data/attack.json` | attack payload | `attack_version entities generated_at tactics techniques` | no | 918,248 | no |
| `data/graph.json` | graph payload | `edges generated_at nodes relation_types` | no | 6,811,973 | no |
| `data/graph-names.json` | graph names | `generated_at nodes` | no | 471,610 | no |
| `data/search.json` | `build_search_index` l.10716 | **a bare list** (6,834 rows) | no | 2,961,034 | no |
| `data/site.json` | `main` | `cachebust counts github latest_entry site_url` | no | 542 | no |
| `stix/bundle.json`, `recent.json`, `entities.json`, `sector-<slug>.json`, per entry `stix.json` | `write_stix_outputs` l.8942-9064 | a STIX 2.1 bundle | own standard | 11,193,759 / 3,638,675 / 1,304,105 / 6,961,590 | no (no product object, see 6) |
| `stix/extension-schema.json` | `stix_model.extension_schema` l.793-831 | a JSON Schema, draft-07 | is one | 2,018 | no |
| `misp/` (manifest, hashes, one event per entry) | `write_misp_feed` l.9067-9124 | MISP feed | own standard | 1,328 files, 15.4 MB | no |
| `feed.xml`, `feed-items.xml`, `feed-signal.xml`, `feed-<sector>.xml` | l.12524-12533 | RSS | no | 1,669,749 / 317,964 / 350,761 / 367,611 | no |
| per entry `index.md`, `attack-layer.json` | l.12153-12172 | the entry file as it is; a Navigator layer | no | one per entry | yes for a follow up (the whole entry, all time) |
| `attack/layer-*.json` | l.12456-12458 | Navigator layers | no | 3 files | no |

All writes of the `data/*.json` files stand together at l.12554-12627.

**Where `schema` would break something.**

- `data/search.json` is a bare list. `assets/js/app.js:358-359` and `search.js`
  read it as a list, `site/test_build.py:4785` iterates it, and
  `site/data_keys.json` names its path `search:[]`. A `schema` key needs a wrapper
  object, which renames the shape. Decision 6 (additive) forbids that. Leave it
  out. No matcher reads it.
- Every other JSON file is an object at the top. A new top key `schema` breaks no
  script: `attack.js:54` reads `data.entities`, `graph.js` reads named keys,
  `brief.js:393-396` reads `generated_at`, `window_days`, `entries`,
  `tools/run_record.py:1383` only looks for the run id in `briefbook.json`.
- No test pins the exact top keys of a data file. The key test
  (`site/test_build.py:4692-4711`, shapes at 1702-1721) is a subset check: no key
  of `data_keys.json` may be lost. A new key passes.
- `data/cves.csv` cannot carry it. Its columns are append only
  (`CVES_CSV_COLUMNS`, comment at l.5744-5750).
- STIX and MISP files follow their own standards. They take no `schema` key.
- `data/site.json` and the Navigator layers are not for a matcher. I would leave
  them alone, to keep the change small.
- Cost: each file that gains the key is written once more on the first build
  after the change. `briefbook.json` is what `publish_run.py live` polls. It
  reads the run id only, so nothing moves there.

## 2. `data/vulns/`

**Constants** (`site/cve_stream.py:49-58`): `PAGE_DAYS = 7`, `KEEP_DAYS = 90`,
`ROWS_SHOWN = 100`, `PORTION = 50`, `PART_MAX = 4 * 1024 * 1024`.

**Loading.** `load_rows` (l.288-300) calls `vuln_rows.load(root, since)`
(`tools/vuln_rows.py:284`) for 90 days, plus the older rows of CVEs on file.
`_whole(r)` (l.278-285) checks the types of the keys it knows (`score` of length
3, `exploited.by/since`, `poc`, `src`, the string keys). An unknown key passes
this check.

**Rows do not pass through. They are copied key by key.**
`site/cve_stream.py:363`:

```
_KEPT = ("id", "pub", "vendor", "product", "more", "title", "score", "exploited",
         "poc", "no_action", "src", "known", "rule", "ref", "gone")
```

and l.396: `row = {k: src[k] for k in _KEPT if src.get(k) not in (None, "", [])}`.
So a new key in `state/cves/` does not appear in `data/vulns/` until it is named
in `_KEPT`. The state keys `way`, `auto`, `impact`, `seen`, `mod`, `rule_at` and
`same_as` are not published today for the same reason. `build_rows` then adds
`status`, `rule`, `exploited {by, since}`, `day`, `what`, `page`, `also`,
`entry [id, headline]`, `fix [state, version]`, `named_in`, `why`, `back`,
`listed` (l.397-449).

Two more gates stand before the site: `tools/merge_state.py:1113` `ROW_KEYS` and
`tools/vuln_rows.py:328-335` `check`, which reports "has unknown keys" for a key
that is not in `ROW_KEYS`. A new row key must be added there first (that is the
vuln subagent's ground, I only name it).

**The cut** (`_parts`, l.484-514). Groups: `decided` (status is not `tracked`,
and the day is inside the window or the CVE is exploited), `on-file`, `older`
(published before the first day with a file), and one group per day of
publication. A CVE can stand in two parts (a decided row is also in its day
file). Each group is sorted by `order`. A group is cut when
`size + n > PART_MAX - 512`, and the next piece gets the suffix `-2`, `-3`
(`older-2.json`, tested at `site/test_cve_pages.py:390-393` with 9,000 long
rows). Each piece is listed at l.513:

```
listed.append({"file": name, "kind": kind, "day": day, "rows": len(some),
               "bytes": len(part_text(name, some).encode()), "damaged": ...})
```

**Shapes.**

- A part (`part_text`, l.521-522): `{"schema":1,"part":"<name>","rows":[ … ]}`
  with one compact line per row and a closing newline. `decided.json`,
  `on-file.json`, `older.json` and `day/<date>.json` have the same shape. Only
  the selection differs.
- A row in a part today, at most: `id pub vendor product more title score
  exploited poc no_action src known rule ref gone status day what page also
  entry fix named_in why back listed`. Empty values are left out. A row is 330
  bytes on average in a day file and 457 in `decided.json`.
- `index.json` (l.451-465, written by `files()` l.525-527 with `sort_keys=True`,
  compact): `_comment`, `schema: 1`, `built` (the reference time, not the
  clock), `today`, `days`, `rows_since`, `status`, `last_read`,
  `unread_sources`, `sources[] {key, name, gives, read_at, ok, missed}`,
  `holes[]`, `rules {lead, entry, list}`, `families`, `vendor_run`, `totals`,
  `counts[]`, `parts[] {file, kind, day, rows, bytes, damaged}`, `words`.

**`rows_since`** stands at `site/cve_stream.py:453`: the smallest `day` of the
parts of kind `day`, or null without one. Today `2026-11-27`. The page says it
at l.904 ("Rows start with the CVEs published on …", inside the closed block
"What this page cannot show"), and the test reads it at
`site/test_cve_pages.py:404-405`.

**Where the new things go.**

- sha256 per part: in the same dict at l.513, from the text that is written:
  `hashlib.sha256(part_text(name, some).encode()).hexdigest()`. `part_text` is
  called twice per part today (once for `bytes`, once in `files()`). Compute the
  text once and keep both numbers from it. The test at
  `site/test_cve_pages.py:389` ("the files say what the index says") is the
  place to compare the hash with the bytes of the file.
- The coverage statement: new keys in the index dict at l.451-465, beside
  `rows_since`. For example `facts_since` (the first day whose rows carry the
  new fields, a constant like `FIRST_DAY` in `tools/vuln_rows.py:37`, never the
  clock) and one sentence in `_comment` (`ROWS_COMMENT`, l.469-481). The words a
  reader sees go into the block "What this page cannot show" at l.904.
- `site/data_keys.json`: `vulns/index:` gains the new key, `vulns/index:parts[]`
  gains `sha256`.
- `write_llms_txt` l.11382 and the feeds page row at l.7002-7004 name the keys
  of the rows and of `parts[]`. Both need the new names.

**Size.** The parts hold 25,763 row copies in 8.7 MB today, and the day files
grow to 90 days (about 63,000 rows at 700 a day). Every byte a new row carries
is paid once in the day file and once more in `decided.json` for a decided CVE.
The largest day file is 1,030,381 bytes for 2,774 rows, so a row may grow to
about four times its size before a day is cut in two. The cut itself is safe
and tested.

## 3. `/vulnerabilities/`

**Loading** (`site/assets/js/vulns.js`, 387 lines). The script reads
`index.json`, then only the parts the filters need (`needed(w)`, l.91-99):
`decided.json` unless the status is `tracked`, `on-file.json` for a wide search
or all days, `older.json` and the day files of the window only for the status
`tracked` or `all`. Six files at a time, `credentials: 'omit'` (l.100-113). The
filters `status`, `exploited`, `score`, `days`, `family` and `q` live in the
address. The text filter reads `id, vendor, product, listed, title, entry[1],
also`.

**One row today.** Five cells, built twice: `cve_stream.row_cells` (l.765-804)
on the server for the first 100 rows, and `rowNode` (`vulns.js:205-232`) in the
browser. The comment says "Change both", and `site/browser_check.js` compares
them. The cells: CVE and product, Exploitation, Fix, CVSS, Decision. Every
sentence the script shows comes from `index.words` (`SENTENCES`), so the script
holds no copy of the wording.

**The label.** `site/cve_stream.py:868`, first line of `render_body`: "The rows
come from public records and are not reviewed. A CVE without a row here is not
judged safe." Tested at `site/test_cve_pages.py:406`. Also l.677 ("Computed
from public records, not reviewed.") on a computed advisory, `ROWS_COMMENT`
l.470 ("NOT REVIEWED"), the feeds page l.7003 ("Nobody reviewed the rows") and
`llms.txt` l.11382.

**An entered CVE id today.** `vulns.js:283`: when `q` is a CVE or GHSA id and
nothing matches, the page says "<id> has no row in what was searched. That is
not an all-clear." and links the public record. A match shows the normal
five-cell row. There is no detail view of one row.

**What showing the new facts would touch.**

- `site/cve_stream.py`: `_KEPT` (l.363), a new function beside `record_line`
  (l.747-762) that renders the facts of one row, the words in `SENTENCES`.
- `site/assets/js/vulns.js`: the same view in the browser, shown when `q` is an
  id and exactly one row matches. Built with DOM nodes and `textContent` only.
- `site/browser_check.js`: the comparison of server and browser rows, and the
  width check at 320 px (a vector string and a CPE name are long and must wrap
  or scroll).
- `site/assets/css/site.css` only if an existing component does not fit. The
  design rules ask for `pairs` or `closed_block` first.
- ADR 0079: components only, no inline style or script, CSP `default-src
  'none'`. A detail block made of `pairs` inside the row is inside the policy.
- ADR 0081: the page only reads, and stores nothing in the browser
  (`browser_check.js:660` tests that). Showing more of a row stores nothing, so
  it is inside the policy.
- ADR 0080 (no redirects) is not touched. "No page per CVE" holds: a lead or a
  dropped CVE already has its small page from `cve_history.render_page_body`
  (`site/cve_history.py:491-521`), and no new page is needed.
- The label stays where it is, above every row. The detail view needs no second
  label, but its origin words ("the CVE record says", "CISA KEV says") follow
  `record_line`.

## 4. The finding page

**Order of the page** (`render_entry_page`, l.4807-4910): crumbs, head, Do now,
**Facts** (l.4858), the change, What happened, **Affected** (l.4862), the CVE
table, Detect, Triage, Decide (l.4864), Hand over, Sources, the closed record.

**Facts** is `components.section("Facts", facts + _kev_note(entry))` at l.4858.
`entry_facts` (l.4334-4405) gives the rows to `components.facts_block`
(`site/components.py:286`), which shows at most `MAX_ENTRY_FACTS = 6`
(`components.py:27`). The rows: Product(s), Exploited (with ", CISA KEV"), Fix,
Attacker needs, CVE (the id and the score in words, through
`_cvss_words(score, version)`). Without a CVE: Exploited, Fix, "CVE: No id on
file", Sector, Region, Event. Then Rating.

`_kev_note` (l.4408-4415) is the precedent for a fact that the entry's sources
do not state: one line below the block, "listed in the CISA KEV catalogue, read
… The sources of this finding do not say so."

**Affected** is `_line_section(entry, parts, "exposure", more=_one_cve_facts(entry))`
at l.4862. It shows the Exposure line as a list (`_LINE_LABELS` l.4481), cut at
its word bound, and for an entry with exactly one CVE the pairs of
`_one_cve_facts` (l.4577-4593): Versions (`affected`), Fixed in (`fixed`), Flaw
(`type`), Severity, Exploit code, EPSS. An entry with two or more CVEs gets the
section "CVEs" (`render_cve_table` l.4545, id `cves`) with one row per CVE from
`_cve_row` (l.4530).

**`cves[]` keys the page reads:** `id, cvss, cvss_version, status, affected,
fixed, type, vector, auth, epss`. Nothing else. `content_model.validate_entry`
(`site/content_model.py:1413`) checks named keys only, so new keys
(`affected_ranges`, `fixed_versions`, `ranges_complete`) do not fail the site's
validation. I tested the frontmatter parser in memory
(`content_model.parse_yaml_subset`, l.642) with a list of maps that holds a
nested list of maps, an inline list and a boolean. It parsed all three right.
No parser change is needed.

**What "each CVSS score with version and source, exploitation with dated links,
KEV, ranges, fixed versions" meets.**

- The Facts block is full at six rows. The design rule is: "Nothing a responder
  needs is removed. It moves one level down" (`.claude/memory/design-system.md`).
  So the new facts go into the Affected part (pairs per CVE) and into a
  `closed_block` under Facts, not into more rows.
- The entry has one `cvss` and no vector string of its own. The second score,
  its source, the KEV dates and the row's ranges live in the row. The build has
  the whole raw row at hand: `main` fills `_ROWS` at l.11994-12046, and the CVE
  page reads `_ROWS.get(cid)` (l.9964-9999). So the finding page can show row
  facts without `_KEPT`. They must be worded as `_kev_note` is: from the public
  record, not from the sources of this finding.
- The design rules forbid a code of the data on a page (`patch-available`,
  `rce`), two dates in one row and a class for one place. A range must be said
  in words ("from 7.2.0 up to, not including, 7.2.6") or stand in `pairs`.

**How a product resolves.** `content_model.product_alias_index` (l.1147) builds
the alias map of the registry. `content_model.product_key(string, index)`
(l.1163) gives the key. `entry_product_links(entry)` (l.5466-5480) returns
`[(string, key or "")]` and is the one function every file uses.
`_ENTRY_PRODUCT_KEYS` is filled once in `main` (l.11974-11980). Of 1,840
`affected_products` strings in the store, 3 resolve to no registry record.

**Where products stand on the finding page today.** Only in the Facts row
"Product(s)" and in the closed record at the end (`render_record`, l.4745-4785,
`<span id="products">` with `_product_link`). **The Affected part has no list of
products today.** Part 3 asks for "one line per product" there, so that is a new
list in `_line_section(..., "exposure")` or beside `_one_cve_facts`, not an
extension of one.

**Where the entity page shows `summary`.** `render_entity_page` l.10346-10353:
the text `about`, cut at `ENTITY_INTRO_CHARS` with a fold "Full description",
inside `components.section("Facts", …)` at l.10383. `_about_entity` (l.10286)
uses it for the meta description. The CPE and Package URL pairs come from
`config/product-names.yaml` at l.10373. The registry has 1,105 live product
records (1,120 with tombstones), and 6 have a summary.

`docs/pipeline.md:900` says: "A product record carries no `summary` unless an
operator writes one: it is a derived index node, not an analytical claim". Part
3 reverses that sentence. It must change in the docs phase.

## 5. Detection

**One parser, one reader.** `reader_view.labelled_runs` (`site/reader_view.py`
l.372-420) splits the main analysis on blank lines and takes each labelled run.
`build.entry_insights` (l.9793-9819) takes the first run of each kind. ADR 0040
rejected a second parser for the labelled lines. Everything below reads
`entry_insights` or `reader_view.split_analysis`.

| Place | Where | Form today |
|---|---|---|
| `data/hunts.json` | `build_hunts` l.5370-5439 | `detection`: Markdown string |
| `/hunt/` | `_hunt_text` l.6187-6282, `components.hunt_item` (`components.py:753`) | `as_bullets`, `_hunt_points`, cut at `HUNT_LINE_WORDS` = 45, then `render_markdown` |
| finding page, Detect | `_line_section` l.4481-4492 | `as_bullets`, cut at `wb.LABELS["Detection"]` = 110 words |
| entity page, Guidance | `render_entity_guidance` l.10121-10141 | `as_bullets`, then `_entry_prose` |
| `data/alerts.json`, `data/briefbook.json` | `_alert_guidance` l.5284-5367 | `guidance.detection`: Markdown string |
| RSS `content:encoded` | `_feed_guidance_html` l.8759-8768 | `render_markdown("**Detection:** " + text)` |
| STIX | `stix_model.entry_report` l.289-386 | a line "Detection: …" in the report description, and `detection` in the extension |
| MISP | `site/misp_model.py:169-172` | a `text` attribute with the comment "Detection" |
| ticket text | `entry_ticket_md` l.9831-9918 | the Markdown line |
| `tools/lookup.py` | the site's functions (ADR 0040) | the same text |
| `data/cves.csv` | none | carries no Detection |

**The record in `hunts.json` today** (one of `items[]`): `id, permalink,
markdown_url, layer_url, priority, kind, headline, last_changed_at, exploited,
kev, techniques[], affected_products[], product_keys[], detection, triage`.
`detection` is a Markdown string and `triage` a Markdown string or null. Top
keys: `_comment, generated_at, window_days (30), items`. Outages and incidents
without techniques are left out. In today's file 163 items, 6 detection texts
hold a list, 2 start as a list, none holds a fence. No entry file in the store
holds a fenced block at all.

**What I tested** (in memory, with invented text, nothing written):

1. A Detection list whose item is followed by a blank line and then an indented
   fence, or a fence with a blank line inside: the parser loses it. The code
   and every later item fall into the narrative ("What happened"), and the
   Detection run ends after the first item. `tools/word_budget.labelled`
   (`tools/word_budget.py:96-109`), which the gate uses, cuts at the same place.
   Cause: a following block joins the run only when it starts as a list item
   (`_LIST_RE`).
2. The compact form works today without a code change: the fence directly
   below its item, indented by two spaces, no blank line before it and none
   inside it. The run then holds the whole list. The finding page and the hunt
   page render `<li>… <pre><code>…</code></pre></li>`, and the ticket text keeps
   the fence.
3. The word count takes code as prose. `word_budget.plain_prose` l.56-62 removes
   the backticks and counts the rest. A short Sigma rule of 17 lines added
   about 50 words to the count of its Detection line. Part 5 wants code outside
   the word bound.
4. The cut can land inside a fence. With a longer block, `reader_view.cut`
   ended the open part after the opening fence for every bound I tried from 10
   to 120 words. The page then shows a broken block and folds the rest.
5. The RSS form breaks on any list. `**Detection:** - Web server logs …` makes
   the first item a paragraph that starts with a hyphen, and the code a block of
   its own outside the list. This already happens today for the 2 texts that
   start as a list.
6. The renderer drops the info string of a fence (l.1350-1358, list items at
   l.1644-1702). `sigma` after the backticks reaches no page and no file. The
   format of a piece has to come from the parser, not from the HTML.

**What each place needs for a list of items with optional code.**

- `reader_view.labelled_runs` and `word_budget.labelled`: know a fence. A fence
  that follows a list item of an open run belongs to the run, with or without
  blank lines. One shared helper, or the first calls the second, so that the two
  cannot drift (the reason ADR 0040 gives).
- One new function in `reader_view`, for example `detection_items(md)`, returns
  `[{telemetry, text, code: {format, origin, text} or none}]`. It is the only
  place that reads the fixed form. Every export calls it.
- `word_budget.reader_words` or its callers: leave fenced text out of the count.
- `reader_view.as_bullets`, `_hunt_points`, `reader_view.cut`: never split or
  cut inside a fence. The simplest rule: the cut counts prose only and moves
  whole items.
- `hunts.json`: a new key beside `detection`, which stays a string (see the
  design).
- The pages: the label "not tested against live data" next to a code block is a
  new sentence in `components`, with the format and the origin as a small line.
  `pre` already scrolls (`site.css:174-176`, `.doc pre` l.427), and
  `page_audit.js:25` exempts `pre` from the wide page check. ADR 0079 allows
  it: `<pre><code>` is plain markup, no script and no style.
- RSS: render the label as its own line when the text starts as a list.
- STIX: the description is text, so the code can stand there as it is. A new
  extension key for the items must be added to `extension_schema`
  (`additionalProperties: False`, `stix_model.py:793-831`), and three tests
  check that every extension key is in the schema (`site/test_build.py:3116`,
  `5165`, `site/test_exports_guidance.py:93`). I would not add the key (see the
  design).
- MISP: the text attribute takes the whole text. Its uuid is seeded by
  `type|comment|value`, so it changes only when the text changes.
- **Old entries must give byte for byte the same text as today.** If the new
  parser changes the text of one old entry, every export of it changes, MISP
  attribute uuids move, and `TEXT_FORMAT_AT` (`stix_model.py:249`, ADR 0062)
  would have to be raised, which re-dates the report of every entry (1,326 today) for every consumer.
  A test must prove it over the store: the old function and the new one agree
  on every entry that holds no fence. That is all of them today.

**The build's own checks meet code.** `self_check` (l.11508-11733) stops the
build with exit 4 on a secret-shaped token in any html, xml, md, json or txt
output (`_SECRET_PATTERNS` l.268), and on a Markdown placeholder leak, the
pattern `(?<![A-Za-z])CODE\d+(?![A-Za-z])` in HTML. Query text can hit both: a
long base64-like literal, or a field named like `CODE1`. The em dash check and
the RSS `**` check already skip `<pre>` and `<code>`. The gate should refuse
such a piece before it is published, because the build would stop the whole
site.

## 6. Does every entry already have a matchable record?

**No file lists every entry with its id and its `product:` keys.**

| File | Entries | Product keys |
|---|---|---|
| `data/timeline.json`, `data/briefbook.json` | 35 days (220 of 1,326) | `entities[]` holds the `product:` keys the entry names, and `product_keys` holds only the resolved keys that are **not** in `entities[]` (l.5171). A reader must join both. |
| `data/hunts.json` | 30 days, and not outages or incidents without techniques | `product_keys` = all resolved keys, in order |
| `data/actions.json` | 14 days, entries with tasks | `product_keys` = sorted set |
| `data/cves.json` | all time | `products[]` and `entry_ids[]` per CVE. An entry without a CVE is not in it. |
| `data/search.json` | all time, 1,319 entry rows | no product keys |
| `stix/bundle.json` | all time, 1,326 reports with `entry_id` | none: the export has no object for a product (`stix_model.py:75-89`, `docs/pipeline.md` § Products) |
| `data/graph.json` | all time | edges, not a list of entries with their products |
| per entry `index.md` | all time | the strings of `affected_products[]`, unresolved |

So `product_keys` means three different things in three files. That is worth
one sentence in the contract.

**The numbers.** 1,326 entries. 761 have no `cves[]`. 263 of those name a
product, and all 263 resolve to a `product:` key. These 263 are the findings
that only an all time list would make matchable. The stable id exists: the
entry id (`<date>/<slug>`) never changes (entry lifecycle).

**What is missing:** one all time list with, per entry, the id, the permalink,
and all resolved `product:` keys. I measured such a list in memory (id, kind,
priority, `discovered_at`, CVE ids, product keys, product strings, compact):
406 KB for all 1,326 entries. It is derived at build time from existing data,
so it is no backfill and changes no entry.

## 7. `cves.json` and `cves.csv`

**`cves.json`** (`build_cves_payload` l.5673-5741, `CVES_COMMENT` l.5661):
`{_comment, generated_at, cves {<id>: record}, mentions {}, kev_catalogue
{read_at, listed}}`. A record: `cvss, cvss_note, cvss_version, status_union,
exploited, kev, kev_since, affected, fixed, by_entry, products, max_priority,
entry_ids, last_changed_at, triage {state, since, came_back}`. 1,646 CVEs,
1.34 MB. Only CVEs that an entry analyses in `cves[]` are in `cves`. A CVE that
is only named stands in `mentions`.

- **CVSS:** one number, from the newest entry record that states one (l.5636-5644),
  with its version and a note (`cve_facts` l.5622-5658, `content_model.cvss_score/note/version`
  l.110-140). No vector string, no source of the score.
- **Exploitation:** `exploited` (true when an entry's status says so), `kev`
  (an entry tagged it), `kev_since`, and the catalogue list at the top
  (`kev_catalogue.listed`, 384 ids, with `read_at`). No dated link per claim.
- **`affected` and `fixed`:** the entry's free text, as it is. When the entries
  of one CVE differ, `by_entry[]` holds `{entry_id, title, priority, products,
  affected, fixed}` per entry (`cve_statements` l.5585-5620). 23 CVEs have one
  today. The same text goes to `cves.csv` (columns `affected`, `fixed`), to
  `cves[]` of `actions.json` and `alerts.json` through `_cve_min_record`
  (l.2765-2775), to the description of the STIX vulnerability
  (`stix_model.vulnerability_sdo` l.486-577) and, in words, to the Fix cell of a
  row in `data/vulns/` (`fix [state, version]`).

**`cves.csv`** (`cves_csv` l.5744-5786): 16 columns, one line per CVE, the same
facts flat. The columns only grow at the end, "so no column of an existing
lookup moved".

**Where both ranges can stand side by side with their origin.** Two places
exist, one per origin, and the CVE id joins them:

- The entry's ranges belong in `cves.json`, because that file is "what the
  entries say". Per CVE a list in the form of `by_entry[]`: one record per
  entry with `entry_id` and that entry's `affected_ranges`, `fixed_versions`,
  `ranges_complete`. The origin is the `entry_id`. It is always a list, never
  merged across entries, which is the rule Part 2 states.
- The row's ranges belong in the row in `data/vulns/`, because that file is
  "what the public records say, not reviewed". The origin is `src`.
- To show them truly side by side, `cves.json` can carry the row's facts under
  one key that names the origin (for example `record`), filled from `_ROWS`. I
  would not do that: it doubles the bytes, and it puts unreviewed data into the
  file of the reviewed entries. A pointer is enough: the contract says "join
  `data/vulns/` by CVE id".
- The finding page is where a reader sees both: the entry's pairs in Affected,
  and below them one closed block "The public record says", from `_ROWS`.
- `cves.csv` stays as it is. A range does not fit a cell.

## 8. Determinism

- **No rewrite of an unchanged file.** `atomic_write_text` and
  `atomic_write_bytes` (l.1753-1807) compare the new bytes with the file and
  skip when they are equal. They count in `_WRITE_COUNTER`. `prune_orphans`
  (l.1810) removes what the build no longer writes. The last line of the build
  prints `writes=N skips=M` (l.12658) and the site size (l.12660).
- **"Now" is the content.** `reference_ts` (l.2854) is the newest activity of
  an entry or run, never the clock. `main` takes it at l.11914 and derives
  `today` at l.11929. `generated_at` of every data file and `built` of
  `vulns/index.json` come from it.
- **The clock is still read in four places:** l.2052 (the year in the footer),
  l.5921, l.9224 and l.10276 (a day or a week). A build on another day or in
  another week can therefore write pages though no content changed. That exists
  today and is no part of this task, but "a second build writes nothing" holds
  only for the same day.
- **Order.** `vulns/index.json` is dumped with `sort_keys=True`. The rows of a
  part are sorted by `order`, the parts by kind and day. `cves.json` sorts its
  ids, `status_union` is sorted, `product_keys` in `actions.json` is a sorted
  set. `hunts.json`, `alerts.json`, `actions.json` and `changes.json` are
  dumped with `indent=2` in the order the code inserts the keys. A new key
  therefore needs a fixed place in the dict, and a list built from a set must
  be sorted.
- **The STIX and MISP ids** are uuid5 values (tests at `site/test_build.py:3219`
  and `5234`, `site/test_exports_guidance.py:220`).
- **The test that proves a second build writes nothing: there is none.**
  `site/README.md:470-478` describes the property and the `writes=0` line.
  `tools/test_publish_run.py:314` only uses the line as a fixture. The small
  build of `site/test_build.py:4692` runs once. The definition of done asks for
  "twice with no write on the second run", so this test is to add: run the
  small build a second time in the same temp repo and assert `writes=0`. It
  costs one more subprocess build of the small repo.

## 9. `site/data_keys.json` and schemas

- **What it promises.** 85 lines, one line per record path, the minimum keys
  of that record as words. For example `"hunts:items[]"`, `"cves:cves{}"`,
  `"vulns/index:"` (with `schema` and `rows_since`), `"vulns/index:parts[]":
  "bytes damaged day file kind rows"`, `"vulns/decided:rows[]": "day id status
  what"`, `"search:[]"`, `"threat-model:"`.
- **How the tests use it.** `data_shapes` (`site/test_build.py:1702-1721`)
  walks a file and collects the keys per path. Maps keyed by an id (`cves`,
  `techniques`, `relation_types`, `mentions`, `by`, `listed`) count as one
  record type. The test at l.4692-4711 builds a small repo and asserts that no
  record lost a key of the file, and that the small repo has a record of every
  type. It is a subset check. It reads the files that match
  `data/(vulns/)?[\w-]+\.json`, so the `day/` parts are not checked by it.
- **A consequence for this task.** A key that only new records carry cannot be
  promised there, because the check wants the key on every record. Either the
  build writes the key on every record with an explicit empty value, or the key
  stays out of `data_keys.json` and the JSON Schema names it as optional. For
  rows the task wants old rows unchanged ("an older row without them says
  nothing"), so the row keys are optional by decision. The schema is then the
  place that names them.
- **JSON Schema in the repo:** one, `stix_model.extension_schema`
  (`site/stix_model.py:793-831`, draft-07), written to
  `stix/extension-schema.json`. A grep for `jsonschema`, `$schema` and
  `json-schema.org` finds nothing else.
- **A validator without a new dependency: none.** `tools/requirements.txt` is
  the only requirements file. It pins 14 packages (ADR 0039), and `jsonschema`
  is not among them. The package happens to be installed on this machine
  (4.26.0). `deploy-site.yml` runs `python3 site/build.py` on a fresh runner
  with no `pip install`, and no workflow runs `site/test_build.py`. ADR 0039
  raises pins only at a platform review. So the check has to be stdlib: a small
  function in the test file that knows `type`, `required`, `properties`,
  `items`, `enum` and `additionalProperties` for the handful of schemas. About
  30 lines. The schemas stay plain JSON Schema, so any consumer can use a full
  validator on them.

## 10. The size check and the other warnings

- `SITE_SIZE_WARN_MIB = 700` (l.11405-11422, `site_size`, `size_warnings`).
  It is a warning, not an error. The comment above it still says 382 MiB on
  2026-12-26 and a growth of 41 to 56 MiB a month. The built copy has 284.1
  MiB (ADR 0079 gives 283.6 after the redesign). The comment is stale.
- Input limits (l.239-242): 4 MB per entry, run or docs file, 16 MB per state
  file, 256 MB for `entries/` plus `runs/`. `tools/vuln_rows.py:38` has its own
  limit of 4 MiB per file of `state/cves/` (the largest day has 958 KB). Larger
  rows move a busy day toward that limit, and `_read` then refuses the whole
  file. That is the vuln subagent's ground, but the site loses those rows too.
- **`self_check` errors, exit 4** (l.11508-11733): a missing page, an inline
  script, active markup, a Markdown placeholder leak, a feed that is no XML, an
  em dash in a rendered file (outside `pre` and `code`), a vendored file whose
  hash moved, a secret-shaped token in any output.
- **`self_check` warnings:** the analytics tag count (l.11615-11623), raw `**`
  or a raw link in RSS `content:encoded` (l.11658-11661), a UTM parameter
  (l.11681), dead links inside the site (l.12637), the size (l.12639).
- **Warnings on stderr during the build:** a state file that cannot be read
  (`cve_stream.load`, `load_rows`, `known_products`), `product-names.yaml` not
  loaded (l.5806), a threat model record (l.6341), scope exclusions (l.6422),
  `threat_model.json` (l.6923), two state files of `/ops/` (l.11748, 11789), a
  raw entry file not published (l.12164), unsafe tag, region, sector, entity
  key, source id or run id (l.12197-12431).
- Zero-warning discipline (CLAUDE.md) counts all of them. The dead link check
  matters here: a link from a finding page to a row or to the contract page
  must point at something the build writes.

## 11. Commercial names

**Consumer tools named as examples for a data file. These are the two the task
means, and they should be replaced:**

| File | Line | Phrase |
|---|---|---|
| `site/build.py` | 5752-5754 (docstring of `cves_csv`) | "for a SIEM lookup table (a Splunk lookup, an Elastic enrich index loaded by file upload)" |
| `site/README.md` | 296 | "for a SIEM lookup table (Splunk lookup, Elastic enrich upload)" |

**Platforms named as readers of an export.** Open source projects, each with a
company behind it. They stood before this change. Whether decision 5 covers
them is the coordinator's call. I would leave the code comments and the
accepted record, and make the two reader-visible sentences neutral only if the
operator wants it:

| File | Line | Phrase |
|---|---|---|
| `site/build.py` | 6961, 6967 (feeds page, reader-visible) | "OpenCTI needs a small import connector …", "For OpenCTI and other platforms that read STIX." |
| `site/build.py` | 8938 | comment on the STIX export |
| `site/stix_model.py` | 16, 33, 45, 100 | comments that name OpenCTI |
| `site/README.md` | 355, 397 | OpenCTI, PyMISP |
| `site/misp_model.py` | 34 | PyMISP |
| `docs/pipeline.md` | 1732 | "TIP platforms such as OpenCTI" |
| `prompts/architecture-challenge.md` | 130, 133, 160 | OpenCTI |
| `docs/adr/0062-…` | body | OpenCTI and the MISP converter (accepted, never rewritten) |
| `.claude/memory/stix-export-layer.md` | 1 hit | OpenCTI |
| `docs/vulnerability-layer.md` | 71, 518-536 | OpenCVE (a source option) |
| `config/org-profile.yaml` | 274, 283 | OpenCVE |
| `docs/private-deployment.md` | 252 | OpenCVE |
| `tools/vuln.py` | 82, 973, 1063-1064 | OpenCVE |
| `tools/compose_prompts.py` | 579, 1984, 2015-2016 | OpenCVE |
| `config/product-names.yaml` | 15 | "OpenCVE's knowledge base may suggest a name" |

MISP is a format and a project name at once (the feeds page l.7029-7038,
`llms.txt`). It is the name of the export, not an example.

**The generic word "SIEM"** is no product: l.57, 6988, 7006, 7040, 11384. It
can stay.

**Not examples of a tool.** Other hits for vendor names in `tools/`, the tests,
`config/product-names.yaml`, `sources/` and `prompts/CHANGELOG.md` (47 hits
there) name products as subject matter of findings or as publishers of
sources. They are data, not a recommendation of a tool.

## 12. The feeds page and `llms.txt`

- **The feeds page:** `render_feeds_page` l.6972-7048. The list of data files
  is `data_rows` at l.6990-7016: actions, alerts, changes, hunts, threat-model,
  `vulns/index.json` (l.7002-7004: "New and changed CVEs from six public
  sources with status, score, exploitation and the rule that chose them. Nobody
  reviewed the rows. …"), `cves.csv` ("for a lookup in a SIEM"), cve-history,
  the ATT&CK layers, graph, briefbook. The section opens with "Files for
  scripts, a SIEM or a ticket system." (l.7040). The STIX section is
  `stix_section` l.6933-6969, the MISP section l.7029-7038.
- **No row of their own there today:** `data/cves.json` (it is a link at the
  end of the `cves.csv` row, l.7005-7007), `attack.json` (a link in the graph
  row), `timeline.json`, `search.json`, `site.json` (not named). A matcher's
  first file after the rows is `cves.json`. One sentence in its row and a link
  to the contract page are enough. No new row is needed.
- **`llms.txt`:** `write_llms_txt` l.11334-11401. It names every data file with
  its fields: l.11382 the row keys of `data/vulns/` and
  `parts[] {file, kind, day, rows, bytes}`, l.11384 `cves.csv` "for a SIEM
  lookup table", l.11385 hunts with "detection and triage as Markdown". New
  keys (`sha256`, the first day key, the row keys, the hunt items) go there.
- A test reads both: `site/test_build.py:4757` ("llms.txt and the feeds page
  name the new files").
- `site/README.md` § What the build produces (l.205-344), § Size (l.458-462) and
  § Determinism (l.470-478), and `docs/pipeline.md` § Vulnerability rows
  (l.1176-1216, the table of row keys) and § Rendering (l.1700-1770) describe
  the same files and need the same words.

## 13. What the task context says that is not right at HEAD

1. **"The other files under `data/` carry no `schema`."** `data/threat-model.json`
   carries `schema: 1` (l.6495). And `data/search.json` cannot take one (a bare
   list).
2. **"The new row fields appear in the existing parts of `data/vulns/`"** reads
   as if they pass through. They do not: `_KEPT` is a whitelist, and
   `vuln_rows.check` reports unknown keys. Three lists must agree: `ROW_KEYS`,
   `_KEPT`, and the mirror in `vulns.js` when the page shows the key.
3. **"The page `/vulnerabilities/` loads them and filters by text."** True, and
   also by status, days, exploitation, score and family. It never loads all
   parts unless asked (`needed`), which matters for where heavy keys go.
4. **"`day/<date>.json` for 90 days."** The window is 90 days, but rows start
   on 2026-11-27, so there are 32 day files today and the count grows until
   late February 2027. The size projection must use 90, not 32.
5. **"The entity page shows it today. Add one line per product to the Affected
   part of the finding page."** The Affected part shows no product today.
   Products stand in the Facts row and in the closed record at the end.
6. **Decision 1, "No TLP".** The STIX export marks every object TLP:WHITE
   (`site/stix_model.py:61-72`), the feeds page says "Marking. Everything is
   TLP:WHITE." (l.6951), and the MISP events go out with distribution "all
   communities" (`site/misp_model.py`, comment at l.61). The task adds no TLP,
   so nothing is to do. But an access restricted instance still exports
   TLP:WHITE. That is a fact for the operator, outside this change.
7. **"Six of 1,120 products have a summary."** Right as a count of all product
   records. 1,105 are live, 15 are tombstones.
8. **"The site is 284.1 MiB in 15,149 files."** Right. The comment at l.11406
   that says 382 MiB is the stale one.
9. **`decisions.md`** is named in `task.parts.md` as the file that wins. It is
   not in the work folder yet.
10. **Definition of done, "`python3 site/build.py` twice with no write on the
    second run".** No test covers it (see 8), and it holds only on the same
    calendar day.
11. **`docs/pipeline.md:900`** forbids a product summary that no operator wrote.
    Part 3 must change that sentence, and "Products are absent from the STIX
    export" stays true, so a summary reaches no STIX file.

## The smallest design I would choose

One rule runs through it: **a new key is written only where a source gave a
value, and every record from before stays byte for byte as it is.** That keeps
decision 4 (only from now on), keeps the first build after the change small,
and keeps `TEXT_FORMAT_AT` and the MISP uuids where they are.

### Part 6, data

1. **Rows.** Name the new row keys in `_KEPT` (`site/cve_stream.py:363`), in the
   order of `ROW_KEYS`. No new part, no new file. If the vuln design nests the
   facts under one or two keys, `_KEPT` grows by one or two words and `_whole`
   gets one type check per key.
2. **`index.json`.** `sha256` in each `parts[]` record (l.513). One new key
   beside `rows_since` for the first day of the new fields, from a constant
   next to `FIRST_DAY`, and one sentence in `ROWS_COMMENT` that says: rows
   before that day carry none of them, and that says nothing about the CVE.
   Whether the coverage statement also counts rows with facts is cheap: the
   loop at l.366-449 already sees every row.
3. **`schema: 1`** as a top key on `cves.json`, `cve-history.json`,
   `hunts.json`, `alerts.json`, `actions.json`, `changes.json`,
   `briefbook.json`, `timeline.json`, `attack.json`, `graph.json`,
   `graph-names.json`. Not on `search.json` (a bare list), `site.json`, the
   layers, STIX, MISP or the CSV. Add `schema` to the top paths in
   `site/data_keys.json`.
4. **One new file, and only this one: `data/entries.json`.** Every entry of the
   store, all time: `id`, `permalink`, `markdown_url`, `kind`, `priority`,
   `discovered_at`, `last_changed_at`, `cve_ids[]`, `product_keys[]` (all
   resolved keys, sorted, the meaning `hunts.json` uses), `affected_products[]`.
   About 0.4 MB. It is the answer to question 6: 263 findings without a CVE
   name a product and are in no all time file. Written beside the others at
   l.12554-12627 from `entries` and `entry_product_links`. If the coordinator
   wants no new file at all, the fallback is to say in the contract that a
   finding without a CVE is matchable for 35 days only (`timeline.json`), which
   I think is too weak for the goal.
5. **Schemas.** Plain JSON Schema files in `site/schemas/` for the files a
   matcher reads: `vulns/index.json`, a part of `data/vulns/`, `cves.json`,
   `entries.json`, `hunts.json`. Copied to the site by the build, so that the
   contract page can link them. Checked in `site/test_build.py` against the
   small build by a stdlib function of about 30 lines. No new dependency.
   `site/` is an existing top level path, so `config/fork-manifest.yaml` needs
   no new line.
6. **The contract test** stands in the same file: one invented inventory row
   (a product key and a version), one fixture row and one fixture entry record,
   matched in a few lines. It uses `tools/vuln_engine.py` for the comparison of
   versions only if that import is cheap. A second parser is not written.
7. **The second build test** (see 8): the small repo is built twice, the second
   run must print `writes=0`.

### Part 6, site

1. **Finding page.** Facts keeps its six rows. Per CVE, the Affected part shows
   the entry's ranges and fixed versions in words through `_one_cve_facts` and
   `_cve_row`, only when the entry has them. Below them one `closed_block` "The
   public record says", built from `_ROWS[cid]`: every score with version and
   source, exploitation with its dated links, the KEV dates, the record's
   ranges. One line marks it as computed and not reviewed, in the manner of
   `_kev_note`. Where the entry and the record differ, both stand, each under
   its origin. Nothing is merged.
2. **`/vulnerabilities/`.** When `q` is one id and one row matches, the row
   opens a block of `pairs` with the new facts. Server side in
   `cve_stream.py` beside `record_line`, mirrored in `vulns.js`, words in
   `index.words`. No storage, no new page.

### Export side of Part 2 (structured ranges of an entry)

- `cves.json`: a new key per CVE, for example `ranges`, a list of
  `{entry_id, affected_ranges, fixed_versions, ranges_complete}`, one record
  per entry that states them. Written only when at least one entry has them.
  `_cve_min_record` gets the same three keys for `actions.json` and
  `alerts.json`, again only when present.
- The row's ranges stay in `data/vulns/`. The contract says: the entry's
  statement is in `cves.json` with its `entry_id`, the record's statement is in
  the row with its `src`, join by CVE id, never merge, and
  `ranges_complete: false` or a missing key is "cannot tell", never "not
  affected".
- STIX, MISP and the CSV stay as they are. The free text `affected` and `fixed`
  already reaches them.

### Export side of Part 3 (what a product is)

- Finding page: in the Affected part, one line per product of
  `entry_product_links(entry)` whose record has a `summary`: the linked name,
  then the summary. A product without one gets no line.
- Data: `entries.json` and `hunts.json` name products by key. One map
  `products {key: {name, summary}}` at the top of `entries.json` carries each
  summary once, instead of a copy in every record of every file. `graph.json`
  could carry it on its nodes too, but nobody matches on that file.
- No STIX change (there is no product object).

### Export side of Part 5 (Detection items and code)

- One parser: `reader_view.labelled_runs` learns the fence, and
  `tools/word_budget.labelled` uses the same rule. One function
  `reader_view.detection_items(md)` returns the items.
- `hunts.json`: `detection` stays the Markdown string it is. A new key
  `detection_items[]` stands beside it, only on a record whose Detection line
  has the fixed form: `{telemetry, text, code: {format, origin, text}}`, `code`
  only where the item has a block. Old records do not change.
- `alerts.json` and `briefbook.json` keep `guidance.detection` as a string.
  The contract names `hunts.json` as the one file with the items. That is less
  than "wherever the Detection line is exported", and I would say so to the
  operator: the text with its code is exported everywhere, the structure in one
  file.
- Pages: `<pre><code>` in the Detect part and on `/hunt/`, with one small line
  from a component: format, origin, "not tested against live data". The cut
  moves whole items and never counts or splits code.
- RSS: fix the label for a text that starts as a list. STIX and MISP: the text
  as it is, no new extension key, `TEXT_FORMAT_AT` does not move.
- Left out on purpose: a Sigma file per item, a `pattern` on a STIX indicator,
  a download button. Nobody asked for them.

### Files it touches

`site/cve_stream.py`, `site/assets/js/vulns.js`, `site/browser_check.js`,
`site/build.py` (the data writers, `_cve_min_record`, `cve_facts`,
`build_hunts`, the Affected part, `_feed_guidance_html`, `_hunt_text`, the
feeds page, `write_llms_txt`, the `cves_csv` docstring, the stale size
comment), `site/reader_view.py`, `tools/word_budget.py`, `site/components.py`
and `site/assets/css/site.css` (only if the code label needs a class),
`site/data_keys.json`, new `site/schemas/*.json`, `site/README.md`,
`docs/pipeline.md`, `docs/vulnerability-layer.md`, the new contract page under
`docs/`, `.claude/memory/design-system.md` when a component is added.

### Tests to extend

- `site/test_cve_pages.py`: l.389 (hash and bytes of every part), l.404 (the
  first day key and its sentence), a row with the new keys in a part and in the
  detail view, an old row unchanged.
- `site/test_build.py`: the key test at l.4692-4711 (new paths `entries:` and
  `schema` on the top paths), the schema check, the contract match, the second
  build with `writes=0`, the hunt tests at l.3854-3906 (items, a code block, a
  cut that keeps the block whole), the parser tests at l.978-985 (a fence with
  a blank line, a fence between two items), the feed test for a list.
- A store test: for every entry on file the Detection text of the new parser
  equals the old one.
- `site/test_exports_guidance.py`: a Detection text with code in the STIX
  description and the MISP attribute.
- `site/test_components.py`: the code label, if it becomes a component.
- `site/browser_check.js`: the detail view at 320 px, a finding page with a
  code block.

### Risks

1. **Size and page weight.** Day files reach 90 days in late February 2027.
   Every byte of a new row key is carried there and again in `decided.json`,
   and the page loads `decided.json` on every visit. If the facts of a row are
   large (vectors, CPE lists, ranges), ask the size subagent for the number
   before the keys go into the parts. The other design would be facts in parts
   of their own, loaded only for one id. That costs a second set of files and a
   join, so take it only if the numbers force it.
2. **Three lists for one row key** (`ROW_KEYS`, `_KEPT`, `vulns.js`). A key
   that is in the state and not in `_KEPT` is silently not published. One test
   should say which state keys are held back on purpose.
3. **Old text must not move.** A parser change that alters one old Detection
   text changes MISP uuids and forces `TEXT_FORMAT_AT` up for the whole store.
   The store test above is the guard.
4. **Code meets the build's own checks.** A secret-shaped string or a
   placeholder-shaped word in a code block stops the build with exit 4 and the
   site with it. The gate must refuse such a piece first, with the same
   patterns.
5. **Optional keys and `data_keys.json`.** The key test wants a promised key on
   every record. The new keys are optional by decision, so the schemas carry
   them and the test for them needs a fixture that has them.
6. **The fence loses its language in the renderer.** Format and origin must be
   read by the parser and shown by a component, or they reach no reader.
7. **Row facts on a finding page** put unreviewed data next to verified claims.
   The wording and the closed block must keep the two apart, as `_kev_note`
   does today.
8. **`product_keys` has three meanings.** `entries.json` should use the full
   sorted set and the contract should name the other two.
9. **The clock.** "A second build writes nothing" holds on the same day only.
   The new test must build twice in one run.
