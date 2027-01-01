# Review: stream `detect-site` (Detection items and code on the site), and gate and build in step

Reviewer: independent, 2026-12-31. Read: `5485d2112` (site, docs, design
memory), the move of patterns in `9ee68005e`, `_build_stops` and its tests in
`4a334f443`, the briefs, `task.context.md`, `task.parts.md` Part 5, D13 to D18,
D31 to D33, record 0083, `prompts/entry-template.md`. Not read:
`done.detect-site.md`, `done.detect.md`. Nothing in the repo was changed but
this file. Everything ran in copies under one scratch folder
(`$TMPDIR/ctipilot-G8eTAR`): `tree` (`git archive 4a334f443`), `old` (the same
store with `site/` of `5485d2112^`), `mid` (with `site/` of `5485d2112`), `g`
(`tree` with a `git init`, for the two commands that need a repository), `mut`
(for mutations of the parity test) and small scratch repos under `fx/` with
fixture entries (never under `entries/` of the repo).

## Verdict

**Does not land as it is: two must-fix findings.** The core is sound. Old
output is unchanged byte for byte, the pages escape everything, the cut keeps
blocks whole, `hunts.json` is as D18 says, a second build writes nothing, and
all suites pass. What is missing: the entry card (the whole Daily feed, half of
every item of the item feeds, `html` of `briefbook.json`) shows a block without
its line (D33, D16), and a block can pass the gate and stop the build (D32).
Both fixes are small. Seven should-fix items, one of which is a real second
reading of one text by site and gate.

## Must fix before this lands

**M1. The entry card shows a code block without the line that says what it is
(D33, D16).** `site/build.py:3526` (`render_entry_card`) renders the whole main
analysis with the generic Markdown renderer (`:3541` to `:3548`). It knows a
fence under a list item and writes `<pre><code>`, and nothing else: no format,
no origin, no license, no test status. The fence line (`sigma source
license=…`) is dropped without a trace, so code taken from a source stands
there without its license. The card is:

- the whole body of the Daily feed `feed.xml` (`:3835`). Seen in
  `fx/hostile`: 19 `<pre>` in the item, 0 times "not tested".
- the first half of every item of `feed-items.xml`, `feed-signal.xml` and
  `feed-public-sector.xml` (`:8764`). `_feed_guidance_html` follows it. Seen:
  an entry with 14 blocks gives 28 `<pre>` in its item, 14 with the line and 14
  without. Every block stands twice.
- `html` of each entry in `data/briefbook.json` (`:5171`, `:5255`). Seen: 14
  `<pre>`, 0 lines.

D33 says the feed says the same about a block as the page, and Part 5 says the
site says next to the code that nobody ran it. For `feed.xml` that is not built
at all. The existing test only reads `_feed_guidance_html`. Fix: in
`render_entry_card`, when `reader_view.detection_items(entry)` is not empty,
render the Detection run through the list renderer of the feed
(`_feed_detect_html`, `:8826`) and the rest of the main analysis as before, or
leave the Detection run out of the card where the guidance follows it (item
feeds) and add it once with its lines where it does not (Daily feed,
briefbook). Only entries in the list form may change: for an entry on file the
card must stay byte identical (it did in my comparison, see below). Add a test
that counts `<pre>` and status lines per feed file in the small repository.
Same place, smaller: with the label alone on its line, as the template writes
it, the card holds an empty box
(`<aside class="callout callout--detection">…<div class="callout__body"></div></aside>`)
and the list below it (`_CALLOUT_LABEL_RE`, `:1567`). Seen in `fx/hostile`,
entry `long-c`.

**M2. A block passes `detection-code` and stops the build when a character
that the build removes stands inside a stop pattern (D32).** The build strips
C0 control characters and direction overrides from every text of an entry at
load (`site/build.py:676` `_strip_controls`, called at `:910`;
`site/content_model.py:52` `UNSEEN_RE`: U+0001 to U+0008, U+000B, U+000C,
U+000E to U+001F, U+007F, U+202A to U+202E, U+2066 to U+2069, tag characters).
`_build_stops` (`tools/check_run.py:2330`) scans the text as it stands, escaped
and as a JSON string, but not as the build loads it. Seen in real builds of a
scratch repo (`h/t_stops.py`), gate = `check_detection_code` on the entry as
the gate's loader reads it:

| Block line | Gate | Build |
|---|---|---|
| `grep -c ghp_<U+202E>Z9…(36) config` | 0 FAIL | exit 4, "secret-shaped token" in the pages and the feeds |
| the same with U+0001, with U+007F | 0 FAIL | exit 4 |
| `grep -c http-equiv=<U+202E>refresh index.html` | 0 FAIL | exit 4, "sends the reader on by itself" on 3 pages |
| `grep -c '?utm<U+202E>_source=' access.log` | 0 FAIL | exit 0, warning "UTM parameter" in 5 pages |
| an inline span `` `ghp_<U+202E>Z9…` `` in the story | 0 FAIL | exit 4 (feeds, `briefbook.json`) |
| an inline span `` `CODE<U+202E>1` `` in the story | 0 FAIL | exit 4, "markdown placeholder leak" |

A page a fire copies code from can carry such a character on purpose, and one
entry then stops every later publish until somebody corrects it. Fix, three
lines: `_build_stops` also scans `build._strip_controls(text)` (the build is
imported there already for the key scan; the call returns the key hit, I tried
it). Better: `detection-code` FAILs a block that `_strip_controls` changes,
because the page then no longer shows the code as written, and the verifier's
claim is hashed over another text than the reader sees. Add both rows to
`test_the_gate_refuses_in_code_what_the_site_build_stops_on`.

## Should fix

**S1. Site and gate read one text in two ways when a block holds text in the
shape of a label.** `site/reader_view.py:403` looks for labels with `LABEL_RE`
(`:373`, loose, any case, anywhere) in the whole paragraph, the lines of a
fence included. The gate's `labelled` (`tools/word_budget.py:165`) takes a
label only at the start of a paragraph. Where the list stands directly under
the label without an empty line (the gate accepts that), a block line with
`**Triage:**`, `**exposure-reports/**` (a glob) or `**Detection**` (a Sigma
`description`) cuts the Detection text inside the fence. Seen in a real build
(`h/t_more.py`, gate 0 FAIL, build exit 0):

- `hunts.json`: `detection` ends with "```commands derived\n  grep -rc", while
  `detection_items[0].code.text` is the whole block (the body read by the gate's
  parser).
- `alerts.json`, the feed, the ticket: `triage` is
  "/srv/wiki/pages\n  grep -c x y\n  ```\n- File system: …".
- The finding page: the block is `grep -rc` under "not checked, not tested",
  and a Triage part with the rest of the code and the next item inside a
  `<pre>`. In the Sigma case the page shows a changed rule ("description: see",
  empty line, "Notes of the vendor").

With the empty line of the template between label and list the list paragraph
is taken whole and nothing happens, so this is rare. Fix: in `labelled_runs`
search labels in the block with the lines of its fences blanked (`wb.fences`
gives them), or drop a hit inside a fence. Add the case to `_D_CASES` in
`site/test_build.py`, which compares both readings today on six texts that all
have the empty line.

**S2. An em dash in an inline code span stops the build where only the site
sees a labelled line.** The gate's span check
(`tools/check_run.py:2409`) reads `wb.labelled` of the main analysis. The site
lifts more into the ticket text: a label variant (`**Triage note:**`,
`**Defender note:**`), a label in the middle of a paragraph, and the takeaway
of an update section when the main analysis has none
(`site/build.py:9894`, the normal case for an entry with `actions[]`). Seen in
real builds: each of the four with `` `setup <U+2014> done` `` gives gate 0 FAIL and
build exit 4 ("em dash in 1 rendered file"). The control (the same span under
`**Triage:**`) is refused. Fix: refuse an em dash in every inline code span of
the body, or take the lines from `reader_view.labelled_runs` and the sections.
Same root as S1: two readers of labels.

**S3. A Detection part below `## Depth` loses its place and its line.**
`site/reader_view.py:435` cuts at `## Depth` for every entry, the gate's
`split_depth` (`tools/word_budget.py:276`) only for a deep dive. Seen
(`h/one2.py`): `detection-code` passes, the finding page has no Detect part,
and the block stands in "Technical depth" as a plain `<pre>` without its line.
`hunts.json` and the feed have it. For a deep dive the gate only warns
(`label-after-depth`), for another entry with such a heading it says nothing.
Fix: `detection-code` FAILs a block below `## Depth`.

**S4. Two `**Detection:**` paragraphs give a record that contradicts itself.**
`entry_insights` takes the first run (`site/build.py:9885`), `split_analysis`
joins all (`site/reader_view.py:440`), and `detection_items(e)` reads the body
(`site/build.py:5457`). Seen: `detection` is the first paragraph without code,
`detection_items[]` holds all items with the code. The gate only warns on a
repeated label. Fix: build `detection_items` from the text the record exports
(`reader_view.detection_items(e, ins["detection"])`), or FAIL a repeated
Detection label on an entry with code.

**S5. The parity test sees two of four ways to drift.** Mutations in `mut`,
`tools/test_check_run.py:3219`: a new name in `site/build_stops.py` fails the
test, a new `re.compile` inside `self_check` fails it (`:3260`). A new stop
with a plain test (`if "x" in text`) passes, and so does a new stop whose
pattern is compiled at module level of `site/build.py`. A new key pattern
reaches the gate by itself (shared function). The two feed warnings of
`self_check` (`**` left in a feed, an unrendered link) are of the unseen kind
today: an orphan `**` in a Detection sign gives gate 0 FAIL and three build
warnings (seen). Fix: say in `build_stops.py` and at the head of `self_check`
that every check of entry text lives in the shared module, and let the test
compare the list of `errors.append` and `warnings.append` sites of
`self_check` against a list it holds.

**S6. Characters nobody sees reach the page inside code.** U+200B (zero width
space), U+200F (right-to-left mark) and U+2028 pass the gate and stand in the
`<pre>` of the page and in `hunts.json` (seen in `fx/hostile`). U+202E and
U+0007 are removed. A reader copies the block. Fix together with M2: the gate
refuses every character of class Cf or Cc but tab in a block.

**S7. `telemetry` can be `null`, and the data says it cannot.** An older entry
that gained code has items without a class (`"telemetry": null`, seen).
`HUNTS_COMMENT` (`site/build.py:5407`) and `docs/pipeline.md:1872` say it is a
value of the taxonomy. One half sentence each.

## Notes

- The gate is stricter than the build in one row: `test $EXIT_CODE1 -eq 0` is
  refused, and the build does not stop on it (`\bCODE\d+\b` does not open
  behind `_`; seen, exit 0). `$CODE1` stops both. The test's row
  (`tools/test_check_run.py:3236`) checks the strict pattern only, not the
  build's whole condition.
- Words that follow a block inside its item join the sign and stand before the
  code on the page (`tools/word_budget.py:239`). A nested list becomes flat
  items. Site and gate agree on both, and the gate passes both.
- A label in the middle of a paragraph without code: the page shows the list
  form, `hunts.json` has no `detection_items`. With code the gate refuses.
- The caption of a page gets `<wbr>` behind a `/` of a license
  (`components.keep_whole`). The feed has the plain text. No tag enters a
  `<pre>`.
- The fixture of `site/test_build.py` names a logging tool as platform anchor
  ("Sysmon EID 1"). It is copied from `prompts/entry-template.md`, where it
  stood before this change.
- The browser checks of `site/test_build.py` were skipped here ("no browser
  starts here"). The operator runs `node site/browser_check.js` for a finding
  page with code, `/hunt/` and the page of a name.

## Every point of the brief and the decisions

| Point | State |
|---|---|
| One reading (brief 1) | Built: `reader_view.detection_items` calls `wb.detection_items`, `labelled_runs` uses `wb.paragraphs` and the hanging fence rule, one test compares. Not whole: S1, S3, S4 |
| Pages (brief 2): finding page, `/hunt/`, component, test, design line, no inline style | Built as decided. `components.code_block` and `code_line`, tested in `site/test_components.py`, CSS with tokens only |
| `hunts.json` (brief 3, D18) | Built as decided. S7 for `null` |
| Other exports keep the text, no new key, `TEXT_FORMAT_AT` stays, feed label (brief 4) | Built. `site/stix_model.py` is untouched |
| The build's own stops (brief 5, D32) | Built in `site/build_stops.py` and `_build_stops`. Not whole: M2, S2, S5 |
| Documentation (brief 6) | Built: `docs/pipeline.md`, `site/README.md`, `docs/architecture.md` |
| D13, D14, D15, D17 | The gate's side, other stream. The site reads what the gate accepts |
| D16 fixed words | Built on pages and in `_feed_guidance_html`. Missing in the card: M1 |
| D31 optional key | Built as decided: `detection_items?`, `code?`, `license?`, and an unnamed key fails on a type that names an optional one |
| D33 feed line, page of a name | Page of a name built. Feed line built for the guidance part only: M1 |

## The break attempts

One reading (`h/onereading.py`, 44 texts through `wb.detection_items`,
`check_detection_code`, `split_analysis`, `entry_insights`, the finding page and
the feed):

| Text | Gate | Site against gate |
|---|---|---|
| Fence with an empty line | FAIL | same items, block whole |
| Four backticks | FAIL (fence line) | same |
| Tildes | FAIL | same, no block on either side |
| Fence after a continuation line of the item | passes | same, see notes |
| Fence never closed | FAIL | same |
| An item after a fence | passes | same |
| Nested list | passes | same, flat |
| Fence under the label line (indented, column 0, behind an empty line) | FAIL | n/a |
| Tab-indented fence, also with space-indented code | passes | same |
| Windows line ends (text, and a CRLF file in a real build) | passes | same, no `\r` on the page or in `hunts.json` |
| Fence at column 0, fence behind an empty line, second block, empty line of spaces | FAIL | same |
| List marks or a heading as code lines, `## Update - …` in code | passes | same |
| `*` and `1.` items, indented items, class in bold, closing fence with words | passes | same |
| Label variants with code (`**Detection.**`, `**Detection**:`, `**Hunting:**`, with more words), label in mid paragraph with code | FAIL | n/a |
| Label text inside a block, list directly under the label | passes | **differs: S1** |
| Two Detection labels | passes (WARN elsewhere) | **differs: S4** |
| Detection below `## Depth` | passes | **differs: S3** |

Text from outside (`h/t_hostile.py`, `h/a_hostile.py`, scratch repo
`fx/hostile`, five entries, build exit 0, second build `writes=0`): blocks and
signs with a script tag, an attribute break, `</code></pre>`, `</textarea>`,
`]]>`, `<![CDATA[`, comment marks, entities, a line of 12,000 characters,
U+0007, U+200F, U+202E, U+200B, U+2028, `<style>`, `<iframe>`, `<base>`,
`javascript:`, and a fence line with markup as format and as license.

| Where | Result |
|---|---|
| Finding page, `/hunt/`, page of a name | No tag from the text, no `on…`, `style`, `srcdoc` attribute, no inline script or style. The `<pre>` text equals the code (controls removed). 19 blocks, 19 captions on each of the three. Format and license with markup are escaped in the caption |
| Ticket text | One `<textarea>`, the code escaped inside it |
| `feed.xml`, `feed-items.xml`, `feed-signal.xml` | Parse as XML. Inside the content no tag from the text, blocks whole. Lines: M1 |
| `hunts.json`, `alerts.json`, `briefbook.json`, STIX, MISP | Parse. Code text round trips. `detection_items` stands in `hunts.json` only. `license` only on the block taken from a source |
| Long line | `pre { overflow-x: auto }` holds it |

The words on a block: the captions of the pages and the lines of the feed are
the same 19 strings (from `components.code_line`), only "structure checked, not
tested on live data" and "not checked, not tested". No page says tested.

The cut (`fx/hostile`, 14 items of 14 words with a block each): finding page 7
open and 7 folded, `/hunt/` 3 open and 11 folded, every `<pre>` and `<figure>`
closed on its side, every block once and in order, the fold named "More:
Process creation: sign 7 of a long list…". Code is not counted: a block has 16
words, and with them 3 items would stay open on the finding page, not 7.

Gate and build in step (`h/t_stops.py`, `h/t_more.py`, 24 scratch builds):
controls refused by the gate and stopped by the build: a key as it stands, an
em dash in a block, `$CODE1`, an em dash span under `**Triage:**` and in a
Detection item. Gaps: M2 (six rows), S2 (four rows), the orphan `**` (S5).

## What the two builds differ in

`old` (site of `5485d2112^`) against `tree` (site of `4a334f443`), the whole
store, 1,358 entries, 15,733 files each, compared byte for byte:

- 6,760 files differ only in the version token of the stylesheet
  (`4b8b02d206` against `ca5ac407fe`): every HTML page and `data/site.json`.
  With the token made equal they are identical.
- Six files differ otherwise. From this stream (`old` against `mid`):
  `assets/css/site.css` (two rules for `.code`), `data/hunts.json` (only
  `_comment`; all 175 `items` are equal, none has `detection_items`),
  `llms.txt` (the line about `hunts.json`). From the stream of the facts
  (`mid` against `tree`): `assets/js/vulns.js`, `data/vulns/index.json`,
  `vulnerabilities/index.html`, `llms.txt`.
- Not one byte moved in a feed, a STIX or MISP file, a CSV, `alerts.json` or
  `briefbook.json`. No id moved. `TEXT_FORMAT_AT` is `2026-12-26T16:30:00Z`.

## Commands, last lines

In `tree` (no `.git`):

```
python3 site/build.py        built … entries=1358 days=230 … writes=15733 skips=0 / site size: 294.6 MiB in 15733 files (no warning, 75 s)
python3 site/build.py        built … writes=0 skips=15733 / site size: 294.6 MiB in 15733 files
python3 site/test_build.py   All tests passed.            (two browser checks skipped: no browser starts here)
python3 site/test_components.py        All component tests passed.
python3 site/test_exports_guidance.py  53/53 passed
python3 site/test_cve_pages.py         255 of 255 checks passed
python3 tools/test_check_run.py        133/133 passed
python3 tools/test_filled_profile.py   ForkError: git ls-files failed: not a git repository   (needs a repository)
python3 tools/check_run.py --all       summary: 39 pass · 1 warn · 2 fail · 16 acknowledged   (both fails: the same git call, 27/29 of the fork tests)
```

In `g` (the same files with `git init` and one commit):

```
python3 tools/test_filled_profile.py   54/54 passed in 42 s
python3 tools/check_run.py --all       summary: 40 pass · 1 warn · 0 fail · 16 acknowledged
                                       the one warning: run-record 2026-12-27T1406Z-audit, duration
```

In the working tree: `git status --short -- state entries runs retros` prints
nothing, and none of the three commits touches a file under those folders.
