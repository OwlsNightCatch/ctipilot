# Brief: stream `site-data`, the data files, their schemas and the matching contract (Part 6, the rest)

You implement the last stream of a larger change in the repo at
`/Users/galdor/Local/ctipilot`, on the branch that is checked out. A coordinator
integrates and commits. You do not commit, push, stash, reset or switch branches.
Scratch goes into one folder from `mktemp -d "$TMPDIR/ctipilot-XXXXXX"`, and you
delete nothing outside it. You run no command that writes pipeline state.

## Read first

1. `work/matchable-data-2026-12-28/task.context.md` (goal, operator decisions,
   repo rules) and `task.parts.md` § Part 6.
2. `work/matchable-data-2026-12-28/decisions.md`: D10 to D12, D22 to D25, D26 to
   D41 (D38 is withdrawn, D39 stands), and `plan.md` § Coverage (the coverage
   statement).
3. What the streams before you built, each with the key names and an example:
   `done.facts.md` § Fix round (a facts line), `done.site-rows.md` § Fix round 2
   (the final keys of the index and of a facts part of `data/vulns/`, which its
   author left for you to add to `site/data_keys.json`, and what the site holds:
   the facts of the days whose rows it lists, the complete set in the repo's
   store), `done.entry-facts.md` § What the site
   stream needs and § Fix round (the structured versions of a `cves[]` row, the
   `summary` and `summary_source` of a product record), `done.detect-site.md`
   (`detection_items[]` in `hunts.json`, optional keys in `site/data_keys.json`).
4. `docs/adr/0084-...md`, `docs/adr/0085-...md`, `docs/adr/0079-...md`,
   `docs/adr/0062-...md`, and in `docs/pipeline.md` the entry schema, the product
   records and the section on vulnerability rows.
5. `work/matchable-data-2026-12-28/report.gap-site.md`: § 6 (the data files and
   their keys today), § 7 (`cves.json`, `products.json`, the finding page's Facts
   part), § 8 (determinism), § 9 (the three places that name a commercial
   product), and the design sections on `data/entries.json`, the schemas and the
   contract.
6. `.claude/memory/design-system.md`, `.claude/memory/ui-writing-style.md`.

`site/build.py` is long: read it by search and by section.

## Goal

A later, separate project will match an organization's inventory against this
store deterministically: product, version, range. This stream makes the site
publish everything such a matcher needs in stable files, says in one page what
each field guarantees, and proves with one small test that the data is enough. It
builds no matcher, no alert and no connector.

## What to build

1. **`data/entries.json` (D23), a new file.** One record per entry, for a machine:
   the id, kind, priority, the dates, the address of the finding page, the
   `affected_products[]` with the product and vendor ids they resolve to, and the
   `cves[]` rows with `affected`, `fixed` and, where the entry has them,
   `affected_ranges`, `fixed_versions` and `ranges_complete`. An entry without the
   structured keys has its rows without them: never an invented empty list.
   Stably ordered, `schema: 1`. Measure its size and say it.
2. **`schema`** on the data files that have an object at the top and lack it. A
   file with an array at the top stays as it is (additive: nothing is renamed or
   reshaped). List in your report which files got it and which could not.
3. **Products.** The file that lists products carries `summary` and
   `summary_source` where the record has them. The finding page shows under a
   product's name what it is, with its source as a link, where a summary exists.
4. **The finding page, Facts part,** for an entry that has the structured keys:
   the ranges and fixed versions of each CVE as a small table or list from the
   components that exist, with "incomplete" said in plain words where
   `ranges_complete` is false. Where the CVE has a facts line in `state/cve_facts/`,
   each score with version and who gave it, the KEV listing with its dates and the
   links behind a claim, labelled "computed, not reviewed" as the vulnerabilities
   page does. An entry without the keys and a CVE without a line render exactly
   as today, byte for byte. Text from the store is text from outside: escaped, and
   a link only with an http or https address.
5. **Schemas (D24).** A JSON Schema under `site/schemas/` for each file a matcher
   reads: `data/entries.json`, the products file, `data/vulns/index.json`, a row
   part and a facts part of `data/vulns/`, `data/cves.json`. The existing test
   suite checks every built file against its schema with the standard library
   only (a small checker of the subset the schemas use, no new dependency). The
   schemas are published on the site under a stable address, and
   `site/data_keys.json` is extended for the new keys.
6. **The matching contract: one page, `docs/matching.md`.** Which file to read for
   what. What each field guarantees and what it does not. How to match
   deterministically: an exact CPE or package name where a source gives one, then
   product id and version in range. What `ranges_complete: false`, an empty list,
   a missing key, `unstated`, `cut`, `cpe_cut`, `ranges_cut` and `versions_cut`
   mean. That a branch whose start no page states gives a fixed version and no
   range (D34), and what a matcher does then. Where a follow up by an agent or a
   person is needed. That rows and facts are computed and not reviewed, and
   entries are verified. The coverage statement with its numbers (sources, first
   day of the facts, that nothing older is backfilled). How version comparison is
   left to the consumer (the `scheme` key where a source gives it, no ordering
   promised otherwise). Plain short sentences, no em dash, no commercial product,
   vendor schema or query language.
7. **The proof: one test** (in the existing suite) that matches an invented
   inventory row (an invented product at an invented version) against a fixture
   facts line and a fixture entry row in a few lines, for a hit, a miss, an
   incomplete range and a branch without a range. It reads only the published
   files and follows `docs/matching.md` literally. It is the proof that the data
   is enough, and it is not a matcher: keep it in the test file and out of `tools/`.
8. **Neutral words.** `site/README.md` and a comment in `site/build.py` name two
   commercial log platforms as examples for `cves.csv`, and the feeds page does
   so in two places (`report.gap-site.md` § 9 has the lines, which have moved
   since: search for them). Replace them with neutral words ("a log platform", "a
   lookup table"). Search the whole repo outside `entries/`, `runs/`, `retros/`,
   `state/`, `intel/` and `work/` for other commercial product names used as
   tools or examples, and list what you find without changing files that are not
   yours.
9. **Docs:** `docs/pipeline.md` (the data files, small exact edits),
   `docs/vulnerability-layer.md` (where the facts are published),
   `docs/customization.md` if a key of this change is missing there, the feeds
   page and `llms.txt` (the new files, the schemas, the contract page),
   `site/README.md`, `docs/architecture.md` (rows for new files),
   `config/fork-manifest.yaml` if a new top-level path appears (the gate FAILs
   without a line).
10. **Determinism:** a second build with no change writes nothing. Test it with
    the new files in place.

## Out of scope

- A matcher, an alert, a connector, an inventory format, presence checks.
- A TLP field. The STIX export's existing marking stays as it is (D25).
- `tools/` (except a manifest line), `prompts/`, `.claude/agents/`, `state/`,
  `entries/`, `runs/`, `retros/`. If the site cannot publish something because a
  tool does not give it, say so and do not change the tool.
- A page per CVE, a new page type, a new design.

## Tests

Tests first, in `site/test_build.py`, `site/test_cve_pages.py` and
`site/test_components.py`: each new file from a fixture store, each schema against
its built file and against one broken record per rule, the finding page with and
without the keys, hostile text in every new field, the matching test, the
twice-build test, and one store test: every page and data file of an entry on
file is what it was, but for what this stream adds by design (name each
difference).

## Commands that must pass

```
python3 site/test_build.py; python3 site/test_components.py; python3 site/test_cve_pages.py
python3 site/test_exports_guidance.py; python3 tools/test_filled_profile.py; python3 tools/test_fork_sync.py
python3 tools/test_prompt_commands.py
python3 site/build.py            # twice: say what the second run writes, and that it prints no warning
python3 tools/check_run.py --all # one warning about the duration of the audit run 2026-12-27T1406Z is main's own
```

`node site/browser_check.js` cannot run in this sandbox. Say in your report what
the operator has to check by hand.

## What you report

Write `work/matchable-data-2026-12-28/done.site-data.md`: the files you changed,
one record of each new or extended file, the list of schemas and what checks
them, the matching test in full, the size of the built site and of each new file
before and after, the proof for the entries on file, the last lines of each
command, the commercial names you found elsewhere, anything you could not do or
prove, and open questions. Return at most 300 words with the same points.
