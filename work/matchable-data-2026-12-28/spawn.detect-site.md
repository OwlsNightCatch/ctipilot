# Brief: stream `detect-site`, Detection items and code on the site (Part 5, site side)

You implement one stream of a larger change in the repo at
`/Users/galdor/Local/ctipilot`, on the branch that is checked out. A coordinator
integrates and commits. You do not commit, push, stash, reset or switch branches.
Scratch goes into one folder from `mktemp -d "$TMPDIR/ctipilot-XXXXXX"`, and you
delete nothing outside it.

## Read first

1. `work/matchable-data-2026-12-28/task.context.md` (goal, operator decisions,
   repo rules) and `task.parts.md` § Part 5.
2. `work/matchable-data-2026-12-28/decisions.md`, D13 to D18.
3. `work/matchable-data-2026-12-28/done.detect.md`: the stream before you built
   the form, the parser and the gate. Read the parser's signature and example
   (`detection_items` in `tools/word_budget.py`), the fence line, the formats and
   what the gate already refuses.
4. `work/matchable-data-2026-12-28/report.gap-site.md`: § 5 (every place the
   Detection line is parsed and exported today, with what a fence does in each),
   § 8 (determinism), § 9, and the design section "Export side of Part 5" with
   its tests and risks.
5. `prompts/entry-template.md` (the worked example of an item with code),
   `.claude/memory/design-system.md`, `.claude/memory/ui-writing-style.md`,
   `docs/adr/0079-...md`, `docs/adr/0062-...md`, `docs/adr/0083-...md`.

`site/build.py` has about 12,700 lines: read it by search and by section, never
whole.

## Goal

From prompt version 4.171 a new entry writes its Detection part as a list of
`- <Class>: <sign>` items, and an item may carry code in a fenced block that hangs
on it. The gate and the ledger know this. The site does not yet: its functions
split, cut, re-list and export the Detection text and do not know a fence. You
make the site render and export the new form, and leave every old entry's output
byte for byte as it is.

## What to build

1. **One reading.** The site uses the same parser as the gate
   (`tools/word_budget.py`), or `site/reader_view.py` learns exactly the same
   fence rule, with one test that feeds both the same texts and compares. Do not
   write a second, different reading. If the site cannot import from `tools/`
   today, find how other site modules share code with tools and follow that.
2. **Pages.** In the Detect part of a finding page and on `/hunt/`: each item with
   its class, and a code block as `<pre><code>` under its item. Next to every
   block one short line from a component: the format, the origin (written from
   the cited source, or taken from it with its license), and the test status. The
   words are fixed (D16): "structure checked, not tested on live data" for
   `sigma`, "not checked, not tested" for every other format. The cut that
   shortens a long Detection text moves whole items and never counts or splits
   code. Use the components and tokens that exist. A new component needs its test
   in `site/test_components.py` and its line in `.claude/memory/design-system.md`.
   The page policy of record 0079 holds: no inline script, no inline style.
3. **`data/hunts.json` (D18).** `detection` stays the Markdown string it is. A
   record whose Detection part has the list form gets `detection_items[]` beside
   it: `{telemetry, text, code: {format, origin, license, text}}`, `code` only
   where the item has a block, `license` only on a block taken from a source.
   `telemetry` is the slug of the taxonomy. A record of an older entry does not
   change by one byte.
4. **Every other export keeps the text as it is, with its code:** `alerts.json`,
   `briefbook.json`, the feeds, STIX, MISP, the CSV. No new key there, no new STIX
   extension key, and `TEXT_FORMAT_AT` does not move. Fix the feed label for a
   Detection text that starts as a list (`report.gap-site.md` § 5).
5. **The build's own stops.** A secret-shaped or placeholder-shaped string stops
   the build with exit 4 today. Check that the gate's scan (`detection-code` in
   `tools/check_run.py`) refuses first everything the build would stop on, with
   the same patterns. If it does not, do not change the gate (another stream owns
   it): write the gap into your report.
6. **Documentation of the data:** the `hunts.json` section of `docs/pipeline.md`
   (search for it) and `site/README.md`, a few sentences each. `site/data_keys.json`
   only if the key test allows an optional key (it checks that every record has
   every promised key, so an optional key probably does not belong there: say
   what you did).

## Out of scope

- `tools/check_run.py`, `tools/word_budget.py` beyond an import, `tools/claim_ledger.py`,
  `prompts/`, `.claude/agents/`, `CLAUDE.md`: another stream edits them now.
- `site/cve_stream.py`, `site/assets/js/vulns.js`, `data/vulns/`, a new data file,
  `schema` keys, JSON Schemas, product summaries, structured ranges: later streams.
- A Sigma file per item, a `pattern` on a STIX indicator, a download button.
- Any change under `entries/`, `runs/`, `retros/`, `state/`.

## Tests

Tests first, in the files that exist:

- `site/test_build.py`: the parser cases (a fence with an empty line, a fence
  between two items, a fence under the last item), the hunt records (items, a
  block, the cut that keeps a block whole), the feed label for a list, and one
  **store test**: for every entry on file, the Detection text, the hunt record and
  the exported guidance are the same as before your change. Compare against
  copies of the old modules from `git show HEAD:<file>` in your scratch folder.
- `site/test_exports_guidance.py`: a Detection text with code in the STIX
  description and the MISP attribute, unchanged ids for old entries.
- `site/test_components.py`: the code label, if it is a component.
- A fixture entry with the new form: build it in the small test repo the tests
  already use, never under `entries/`.

## Commands that must pass

```
python3 site/test_build.py
python3 site/test_components.py
python3 site/test_exports_guidance.py
python3 site/test_cve_pages.py
python3 site/build.py            # twice: say what the second run writes, and that it prints no warning
python3 tools/check_run.py --all # one warning about the duration of the audit run 2026-12-27T1406Z is main's own
```

`site/test_build.py` drives a real browser where one is installed and
`node site/browser_check.js` cannot run in this sandbox. Say in your report what
the operator has to run by hand for the pages you changed.

## What you report

Write `work/matchable-data-2026-12-28/done.detect-site.md`: the files you changed,
how the site and the gate share one reading, the `hunts.json` record of your
fixture entry, the proof that old output is unchanged (what you compared, how
many entries), the last lines of each command, the size of the built site before
and after, anything you could not do or prove, and open questions. Return at most
300 words with the same points.
