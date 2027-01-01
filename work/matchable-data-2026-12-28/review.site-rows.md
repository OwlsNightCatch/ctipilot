# Review: stream `site-rows` (the facts of a CVE on the site)

Reviewer: independent, 2026-12-31. Read: commit `9ee68005e` (site files), the
paragraph "On the site" of `docs/pipeline.md` that landed with `4a334f443`, the
briefs, D1 to D9, D22, D26 to D30, record 0084. Not read: `done.site-rows.md`.
Nothing in the repo was changed. All builds ran in copies under one scratch
folder (`$TMPDIR/ctipilot-CvXQ3V`): A (site of `9ee68005e^`), B (site of HEAD),
C (B plus a facts store), D (C with one changed line), E (C with hostile lines).
The content of A to E is `git archive HEAD` without `work/`.

## Verdict

**Lands. No must-fix finding.** Everything the brief and D22 ask for is built
and holds on a real store of 3,532 lines. Seven should-fix items, none of which
blocks the push. Two of them belong to the next stream (`site-data`).

## Must fix before this lands

None.

## Should fix

**S1. The site holds the facts of about 90 days, and says so only in words.**
`site/cve_stream.py:496` publishes a line only when its row stands in a row
part. Seen in C: 16 of 3,532 store lines did not reach the site, all of them
rows of `older/2026-09.jsonl` whose `mod` is before the 90 days (for example
CVE-2026-100570). After 90 days a tracked CVE leaves the site with its line,
and only the repo's `state/cve_facts/` keeps it. `coverage.text[2]` and `[4]`
say that in two sentences, and `docs/pipeline.md:1375` says it. Missing: the
same as data, and where the rest is. A matcher that starts later than 90 days
after a CVE was published cannot get its facts from the site at all. Fix: add
to `coverage` (line 525) the keys a program can read, for example
`facts_from` (the value of `facts_since`), `listed_days: 90` and
`full_store: "state/cve_facts/ in the repository"`, one sentence in `text[]`
("A line leaves this site with its row. The repository keeps every line."), and
the same on the contract page. Also say that a line which is gone from a part
was not taken back.

**S2. A day that is cut in two is loaded whole for one CVE.**
`site/assets/js/vulns.js:352` takes every part of the day and `:357` loads them
all. Seen in C: the patch day 2026-12-08 gives `facts/day/2026-12-08.json`
(4,193,746 bytes) and `-2.json`, and one CVE id fetched both. The brief says
only the one part. The lines stand in the order of the ids, so the fix is two
keys per entry of `facts_parts` (first and last id) and one comparison in the
script. Without it the page works and loads 4.2 MB for one CVE of a patch day.

**S3. A damaged facts line reads as "No facts on file".**
`site/cve_stream.py:106` and `vulns.js:345`. Seen in E: the row whose line I
removed and the row behind the broken line both show "No facts on file for
this CVE". There is a line on file, it could not be read. The index says so in
`holes[]` and the page in its closed block, but not next to the CVE. A row part
has `damaged` and the script warns there. Fix: `damaged: true` on the facts
part of a file with a problem, and one sentence in the block ("A file of this
day is damaged, so a line may be missing"). Related: when the unreadable file
holds the earliest lines, `facts_since` moves or turns to null and
`coverage.text` then says "No row has facts yet" (seen with one file above
16 MiB in a small store).

**S4. A number that is no JSON number makes a whole part unreadable.**
`site/cve_stream.py:635` writes a line with `json.dumps` as the store does.
Seen in E: a score `NaN` and `Infinity` in `older/2018-11.jsonl` went out as
`NaN` and `Infinity`, the sha256 in the index is right, and the script shows
"The facts of this CVE could not be loaded" for every CVE of that month. A
strict parser of a matcher fails on the file. The store's writer cannot write
such a number today (a score is bounded 0 to 10), so this needs a hand edit, a
bad merge or the text `1e400`. Fix: in `_fact_text` leave out a line that
`json.dumps(..., allow_nan=False)` refuses, and name it in `holes[]`.

**S5. `site/data_keys.json` does not promise the new keys (stream `site-data`).**
Lines 76 and 80 list `vulns/index:` and `vulns/index:parts[]` without
`coverage`, `facts_parts`, `facts_since` and `sha256`, and no line covers a
facts part. The shape test of `site/test_build.py` matches
`data/(vulns/)?[\w-]+\.json`, which no file under `facts/` fits. The brief of
this stream left that to the last stream. It must not be forgotten there.

**S6. The script test cannot reach a day outside the last 7 days.**
`site/test_vulns.js:69` writes only `q` into the address. So no test runs the
script on a split day or on a row older than a week (I ran both with a copy of
the runner that takes `days`). Fix: one optional `days` in the runner and one
case. Also: `node site/test_vulns.js` without arguments ends with a stack
(`:100`, `JSON.parse(undefined)`). One usage line would do.

**S7. Marks of direction and width that `without_unseen` keeps reach the JSON
and the DOM.** `site/content_model.py:52` removes the overrides and isolates,
the tag characters and lone surrogates. It keeps U+200F (right-to-left mark),
U+200E, U+061C, U+200B, U+2028, U+2029 and the C1 controls, and `clean` in
`vulns.js:154` removes C0 controls and the em dash only. Seen in E in every
field. They are text and run nothing. The store's own `plain` may remove them
before a line is written, so this is a second line of defence that is thinner
than the brief asks ("a right-to-left mark"). It is the site's rule for every
text, not this stream's alone: decide once, in `UNSEEN_RE`.

## Notes

- **A row that is owed a line** (first seen on or after `facts_since`, no line)
  gets the same words as a row from before: "No facts on file for this CVE.
  Facts are on file for rows first written on or after 27 Dec 2026." The page
  cannot tell the two apart, because `seen` is not published. The closing
  sentence ("says nothing") keeps it true.
- **Addresses tagged as an exploit are links.** `vulns.js:319` makes each
  address of `links.ref` a link that opens outside (seen on real lines: a write
  up on a code host). D7 keeps the addresses, and the brief asks for the links
  behind a claim, so this is as decided. It is a new kind of link on the site.
- **`coverage` holds no day of the facts as data.** The day stands in
  `facts_since` beside it. S1 covers it.
- **`index.json` grows with every day that keeps a decided row.** A facts part
  costs about 170 bytes in the index. The index went from 31,935 to 39,082
  bytes by the words, the comment and the coverage, and to 40,632 with nine
  parts. See the numbers below.
- **One line above 4 MiB gives a part above 4 MiB** (`_fact_parts` with a
  vector of 5 MiB: a part of 5,243,023 bytes). The store bounds a string at 400
  characters and record 0084 counts 1.5 MB for the largest possible line, so no
  real line does this. No check of the build would notice.
- **A long id typed digit by digit** can load the facts part of another CVE on
  the way (each prefix of five or more digits is an id). At most a few files.
- **The facts block is not announced** to a screen reader (no `role="status"`,
  the note under it has one). A whole block in a live region would be loud, so
  this may be right as it is. For the operator's check in a browser.
- **The block prints words of the record** ("unaffected", "CRITICAL", "custom",
  `vendor:microsoft`). The design system forbids codes of the data on a page.
  Each one is marked as the record's or the catalogue's word, which I read as
  inside the rule.
- **`docs/vulnerability-layer.md`** names the store and not that the site
  publishes it. Part 6 gives that file to the last stream.
- **`site/README.md:318` and `site/build.py:5799`** still name two commercial
  log platforms. Part 6 gives the replacement to the last stream. This stream
  edited the README and left the line.
- **The build asks `api.github.com`** (refused in the sandbox, the build goes
  on). Not this stream's.
- **Memory of the build:** every line of the listed rows is parsed, copied by
  `without_unseen` and written again. `load_facts` took 0.10 s for 3,532 lines.
  At 90 days (about 63,000 lines, 64 MiB) that is a few seconds and a few
  hundred MB. Fine today.

## 1. Every point of the brief and of D22

| Point | State |
|---|---|
| Parts of their own under `data/vulns/facts/`, by the days of the rows, never in a row part | built. `facts/day/<day>.json`, `facts/older/<month>.json`, lines in the order of the ids |
| Each part, rows and facts, with sha256 and bytes | built. 38 row parts and 9 facts parts checked against the files |
| First day read from the store, no constant | built (`facts_since`). Checked on five small stores, also when the earliest line belongs to a row the site does not list, and with a line without a row |
| Coverage statement as data and in words | built. Says what `plan.md` § Coverage says: six sources, EPSS read and not stored, rows from 2026-11-27, an older CVE only when its record changes, a missing row is no all-clear, facts only for rows first written on or after the day, a row without a line says nothing, computed and not reviewed |
| Existing keys stay | yes. No key of `index.json` gone, three added, `sha256` added to each part, `words.facts` added, `_comment` longer and starting with the old text |
| A second build writes nothing, test | built and tested in `site/test_build.py`. On the real store: `writes=0` |
| The page: row as today, facts under it, part loaded only then, plain words without a line, label | built. See 5 |
| Text from outside as text, links only http or https | holds. See 6 |
| No inline script, no inline style | holds. The built page has no `style` attribute, no `on…` attribute, two JSON-LD blocks as before, and its policy allows scripts of the site only |
| `weaker` has words | yes. See 8 |
| Docs | `site/README.md`, `docs/pipeline.md:1375`, `llms.txt`, the head of `site/build.py` |
| Empty store | no `facts/` folder, `facts_since: null`, `facts_parts: []`, the page says "No row has facts on file yet" |

## 2. Row parts keep their bytes

A and B over the real store (empty facts store): 15,733 files each, none only
on one side. 6,764 files differ, and 6,760 of them only by the version token of
the assets (`e592f4f0d8` to `ca5ac407fe`), because `vulns.js` changed. Four
differ beyond that:

- `assets/js/vulns.js`: the change (19,933 to 28,388 bytes).
- `data/vulns/index.json`: the three new keys, `sha256` on each part,
  `words.facts`, the longer `_comment`. No other value moved.
- `vulnerabilities/index.html`: the empty place `<div class="more-text"
  data-vn-facts hidden></div>` and one list item about the search.
- `llms.txt`: two lines (the index and the history).

Every file under `data/vulns/` but the index is byte identical in A and B, and
again in B and C (with 3,516 published lines).

## 3. A real facts store

Made with the store's own code in copy C: `vuln_sources.trim` on the record
from the local copy of the CVE list (`GIT_NO_LAZY_FETCH=1`, no network: the
copy holds 32,965 of 454,440 records), `vuln_facts.build`, `vuln_facts.write`.
Rows: all 2,754 CVE rows of 2026-12-08, 120 each of four days, three older
months (2018-11, 2024-11, 2026-09). 3,532 lines in 8 files, 3,314 from a record
and 218 from the row's score alone. `vuln_facts.check` and `readback` clean.

- **Every line in exactly one part, unchanged:** 3,516 lines published, none
  twice, each equal to its store line and each found byte for byte in its part.
  The 16 others are S1.
- **sha256 and bytes:** right for all 47 parts. No file on disk unlisted, none
  listed and missing.
- **`facts_since`:** 2026-12-27, equal to my own minimum of `seen` over the
  rows with a line.
- **The large day:** the store file of 2026-12-08 has 4,239,423 bytes. It went
  out as 4,193,746 bytes (2,664 lines) and 48,537 bytes (90 lines). The bound
  is 4,194,304.
- **Coverage:** as the plan says, with the day 2026-12-27.
- First build on C: `writes=11` (nine parts, the index, the page).

## 4. Determinism

- Second build of C: `writes=0 skips=15742`. Second build of E (hostile and
  damaged store): `writes=0`.
- D, one line changed with `vuln_facts.write`: `writes=2`. The tree differs
  from C in `facts/day/2026-12-24.json` and `index.json` only, and in the index
  only that part's `bytes` and `sha256`.
- The sha256 follows from the bytes of a part, so it moves exactly when `bytes`
  or the content moved before. The index is not in git (`site/_site/` is
  ignored). No churn.

## 5. The page

Run with `site/test_vulns.js` on C, and with a copy of the runner that also
sets `days` for the large day.

| Case | What the reader gets | Facts files fetched |
|---|---|---|
| A CVE with a line | row, heading, "Computed from public records, not reviewed.", scores, products | the part of its day |
| The same id in small letters | the same | the same |
| A CVE without a line | "No facts on file for this CVE. Facts are on file for rows first written on or after 27 Dec 2026. A row without them says nothing about scores, products or versions." | the part of its day |
| An older CVE (2018-11) | its facts | `facts/older/2018-11.json` |
| A row from before the first day | the same words as without a line (the page cannot know `seen`) | the part of its day, if one exists |
| The part fails to load | "The facts of this CVE could not be loaded." and a button "Try again", never "no facts" | one attempt |
| The part holds no line of this id (line removed, another id's line added) | "No facts on file for this CVE…" (S3) | the part |
| An id without a row | "… has no row in what was searched. That is not an all-clear.", no facts block | none |
| A CVE of the cut day | its facts | both parts (S2) |
| Empty store (B) | "No facts on file for this CVE. No row has facts on file yet. …" | none |
| The new script on an index from before (A) | the row, no facts block, no error | none |

36 real lines chosen by what they hold (cut products, cut versions, nothing
stated, collection, package, CPE, default affected, open and closed ranges,
exploit links, KEV, three and four scores, 50 products, ids of the site): no
"undefined", "NaN", "[object", empty `code` or unfilled `{}` in any of them.

## 6. Text from outside: the break attempts

Lines written by hand into `2026/2026-12-30.jsonl` of E, each payload in every
field: version, severity, vector and `by` of a score, the score itself, the
three KEV values, both link lists, vendor, product, both ids, CPE, package,
purl, collection, default, scheme and every bound of a range, versions, fixed
versions, `unstated`. The build ended with exit 0 each time.

| Attempt | In the JSON | In the DOM |
|---|---|---|
| `<script>`, `<img onerror>`, `<b>` | as written (data) | text. No element beyond `a b button code dd details div dl dt h3 p summary time`, attributes only `class datetime href rel target type` |
| Attribute break (`" onmouseover="…`, `'><svg onload=…>`) | as written | text. `datetime` is set with `setAttribute` |
| `javascript:` in links and in `collection` | as written | text, no link |
| `data:text/html;base64,…` | as written | text, no link |
| ` https://…` with a space in front, `//host`, `https:host`, `ftp://` | as written | text, no link |
| `https://…`, `HTTPS://…`, `http://…`, one with a user part and a quote | as written | links with `target="_blank" rel="noopener noreferrer"`, the text is the address |
| 100,000 characters in each field (one line of 2.8 MB) | one part of 2,831,688 bytes | 2.6 MB of text in the block, no error |
| NUL, BEL, BS, ESC, DEL, U+0085, U+2028, U+2029, CR LF, TAB | escaped by JSON, no raw control byte in the file | C0 and DEL become a space. U+0085, U+2028, U+2029 stay (S7) |
| U+202E, U+2066, U+2069, a tag character | removed by the build | gone |
| U+200F, U+061C, U+200B | kept (S7) | kept (S7) |
| A lone surrogate (`\ud800` in the store file) | removed by the build | gone |
| Em dash, `CODE1`, `LINK2`, a refresh attribute, a `utm_` parameter | as written, the build does not stop and does not warn | the em dash becomes "-" |
| A string in the shape of a key | "[removed]", the other lines of the part unchanged | "[removed]" |
| `by`: `constructor`, `__proto__` | as written | "by constructor", "by __proto__" |
| Wrong types in every key, an unknown key, a `__proto__` key in a product | as written | nothing of its own, no error. A number where a word belongs is shown as the number |
| `NaN`, `Infinity` as a score | written as `NaN`, `Infinity` (S4) | the whole part cannot be loaded (S4) |
| A broken line, a line of an id without a row, an id twice in a file | not published. The broken line is in `holes[]` and on the page. Of two lines the last one counts | the row of the broken line reads "No facts on file" (S3) |
| 300,000 sha256 values through `mask_secrets` | none masked: no anchor of a key pattern can be made of hex digits | |

`vulns.js` has no `innerHTML`, `outerHTML`, `insertAdjacentHTML`,
`document.write`, `eval` and sets no style. The stand-in page of the runner
throws on `innerHTML`.

## 7. What a matcher can and cannot get

- **On the site:** the line of every row that stands in a row part. That is the
  rows published in the last 90 days, every decided row of any age, and the
  rows of CVEs from before 2026-11-27 whose record changed in the last 90 days.
- **Only in the repo's store:** every other line. In practice a tracked CVE
  that is older than 90 days.
- **Said where:** `coverage.text[2]` and `[4]` in words,
  `docs/pipeline.md:1375`, `site/README.md`. Not as data, and no place names
  the repo's store as the complete one (S1).
- **Bytes, my count from record 0084** (700 new records a day of 846 bytes, 71
  older ones of 2,211 bytes, one more byte a line in a part): 90 days of new
  records are 50.9 MiB. Older records changed in 90 days are at most 13.5 MiB,
  and less each month, because only a CVE from before 2026-11-27 counts as
  older on the site. Together 64.4 MiB, which is the plan's "64 MiB, once". On
  top come the lines of decided rows older than 90 days, which stay for good:
  1,402 decided rows stand in the 90 days of today, so about 5,700 a year, 5 to
  8 MiB a year. About 70 MiB after 12 months against the budget of 100 MiB.
  All 12 months on the site would be 261 MiB, and the site does not carry that.
- **Measured:** 3,516 lines are 5,055,106 bytes in parts (1,438 bytes a line,
  heavier than the mean because a patch day is most of it). The site grew from
  308,937,495 to 313,994,301 bytes.
- **Files:** 90 files for the days of the window, about 3 second parts for
  patch days, one small file for each earlier day that keeps a decided row with
  a line (up to 275 after a year, 365 more each later year), and one for each
  month of older CVEs with a listed line (55 months have a row today). About
  430 to 470 files after 12 months, against 15,733 today and the problem at
  about 20,000. The index grows by about 170 bytes for each.

## 8. The state `weaker`

Has words in `site/cve_history.py` (`STATE_WORDS`, the event words, the reasons,
the comment of `data/cve-history.json`, the sentence of the small page),
`site/README.md` (module and data file), the head of `site/build.py`,
`llms.txt`, `docs/pipeline.md:1470` to `1482`. `site/data_keys.json` lists keys
and no states. No list of the states without it found.

## 9. The rules of the task

- Additive: yes. No key of `index.json` removed or renamed, no file of A
  missing in B.
- Tool neutral: nothing added names a product. The old line is in the notes.
- No em dash in the added words, and none on the built page.
- Design: the block uses `more-text`, `pairs`, `muted`, `warn`, `btns`, `btn`
  and `details`, all in the stylesheet before. No new rule, no new class. `h3`
  follows the `h2` of the list. `code` wraps anywhere. Widths and taps need a
  browser: `node site/browser_check.js` is the operator's.
- `git show 9ee68005e --stat`: only `site/` and `work/`. `git status --short --
  state entries runs retros` prints nothing.

## Commands, last lines

```
python3 site/test_cve_pages.py     255 of 255 checks passed                 exit 0
python3 site/test_components.py    All component tests passed.              exit 0
python3 site/test_build.py         All tests passed.                        exit 0
node site/test_vulns.js            SyntaxError: "undefined" is not valid JSON (it needs a folder
                                   and a list of searches, S6). node v26.8.1 is there, and
                                   test_cve_pages.py ran the script with it
git status --short -- state entries runs retros     (nothing)               exit 0
python3 site/build.py on C         writes=11, then writes=0 skips=15742
python3 site/build.py on D         writes=2
python3 site/build.py on E         writes=4, then writes=0. One warning, the damaged facts line
```

Not run: `node site/browser_check.js` (no browser in the sandbox) and
`python3 tools/check_run.py --all` (not in my brief, and its files are being
edited).
