# Brief: stream `site-rows`, the facts of a CVE on the site (Part 6, rows)

You implement one stream of a larger change in the repo at
`/Users/galdor/Local/ctipilot`, on the branch that is checked out. A coordinator
integrates and commits. You do not commit, push, stash, reset or switch branches.
Scratch goes into one folder from `mktemp -d "$TMPDIR/ctipilot-XXXXXX"`, and you
delete nothing outside it. You run no command that writes pipeline state
(`vuln.py stream`, `watch`, `update`).

## Read first

1. `work/matchable-data-2026-12-28/task.context.md` (goal, operator decisions,
   repo rules) and `task.parts.md` § Part 6, the points "Data" and "Site".
2. `work/matchable-data-2026-12-28/decisions.md`: D1 to D9, D22, D26 to D30.
3. `docs/adr/0084-the-facts-of-a-cve-stand-in-a-store-beside-the-rows.md` and the
   section on vulnerability rows of `docs/pipeline.md`: the keys of a facts line
   are normative there. `work/matchable-data-2026-12-28/done.facts.md`, section
   "Fix round", has the final key list and a real example line.
4. `work/matchable-data-2026-12-28/report.gap-site.md`: § 1 to § 4 (how
   `data/vulns/` is built, cut into parts and loaded, and what its tests pin),
   § 8 (determinism), and the design section on the rows with its tests and risks.
5. `docs/measurements/2026-12-28-matchable-data-size.md` and the size budget in
   `plan.md`: the facts on the site may cost 100 MiB at 12 months.
6. `.claude/memory/design-system.md`, `.claude/memory/ui-writing-style.md`,
   `docs/adr/0079-...md`, `docs/adr/0074-...md`.

## Goal

`state/cve_facts/` holds, for each CVE row created from now on, every score, the
KEV listing, the links behind a claim and the products with their ranges. A later
project reads them from the site to match an inventory. You publish them, and the
page `/vulnerabilities/` shows them when a reader enters a CVE id. The store is
empty today and stays so until the first read on the new code: build and test
with fixtures.

## What to build

1. **Parts of their own (D22).** The facts are published under
   `data/vulns/facts/`, cut by the same days as the row parts, never inside a row
   part: the row parts keep their bytes and their size. One facts part holds the
   lines of its days as they stand in the store, stably ordered.
2. **`data/vulns/index.json`.** Each part, row part and facts part, is listed with
   its sha256 and its byte size. The index names the first day of the facts (the
   earliest `seen` of a row that has a line, read from the store, no constant) and
   carries the coverage statement as data: which sources are read, since which
   day facts exist, that a row before that day has no line, that a row without a
   line says nothing, and that the rows and facts are computed and not reviewed.
   Take the wording of the coverage statement from `plan.md` § Coverage. Existing
   keys of the index stay, and nothing is renamed.
3. **Determinism.** A second build with no change writes nothing. A sha256 in the
   index must not make the index change when no part changed. Test it.
4. **The page.** On `/vulnerabilities/`, a reader who enters a CVE id sees the row
   as today and, where a line exists, its facts: each score with version, vector
   and who gave it, the KEV listing with its dates, the links behind a claim, the
   products with ranges, fixed versions and what was cut or is not stated. The
   facts part is loaded only then. A row without a line says so in plain words
   ("no facts on file for this CVE", with the first day of the store). The label
   "computed, not reviewed" stands as today. No page per CVE. Use the components
   and tokens that exist, no inline script and no inline style (record 0079).
   Every string from the store is text from outside: it reaches the page as text,
   never as markup, and a link only with an http or https address.
5. **The state `weaker` in `data/cve-history.json`:** the facts stream added a
   fifth state to `site/cve_history.py`. Check that the page that shows the
   history has words for it and that `site/data_keys.json` or the docs that list
   the states name it. Fix what is missing on the site side.
6. **Docs of the data:** `site/README.md` and the section of `docs/pipeline.md`
   that describes `data/vulns/` (small exact edits: other streams edit other
   sections), and the one line of `llms.txt` if it names these files.

## Out of scope

- `tools/` (the store's code is reviewed and committed), `prompts/`,
  `.claude/agents/`, `state/`, `entries/`, `runs/`, `retros/`.
- `data/entries.json`, `schema` keys on other files, JSON Schemas, the contract
  page, the finding page: the last stream's.
- `site/build.py` outside the places that call `site/cve_stream.py`: another
  stream has uncommitted changes in it (the Detection list). Make small exact
  edits there and nothing else.

## Tests

Tests first, in `site/test_cve_pages.py` and `site/test_build.py`: facts parts
from a fixture store (a line with every key, a line with cuts, a line with
`unstated`, a row without a line), the index with sha256 and first day, an empty
store (the output of today plus the new index keys, and no facts folder if that is
cleaner: decide and say), the twice-build test, the page's script for a CVE with
and without a line (the script tests that exist show how), and hostile text in
every field.

## Commands that must pass

```
python3 site/test_cve_pages.py
python3 site/test_build.py
python3 site/test_components.py
python3 site/build.py            # twice: say what the second run writes
python3 tools/check_run.py --all # one warning about the duration of the audit run 2026-12-27T1406Z is main's own
```

`node site/browser_check.js` cannot run in this sandbox. Say in your report what
the operator has to check by hand.

## What you report

Write `work/matchable-data-2026-12-28/done.site-rows.md`: the files you changed,
the index of a fixture build, one facts part of it, how the page loads and shows
the facts, the proof of determinism, the size of the built site before and after
and what a year of facts costs by your count, the last lines of each command,
anything you could not do or prove, and open questions. Return at most 300 words
with the same points.
