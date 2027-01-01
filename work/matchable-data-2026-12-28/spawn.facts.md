# Brief: stream `facts`, the facts of a CVE in a store beside the rows (Part 1)

You implement one stream of a larger change in the repo at
`/Users/galdor/Local/ctipilot`, on the branch that is checked out. A coordinator
integrates and commits. You do not commit, push or switch branches.

## Read first

1. `work/matchable-data-2026-12-28/task.context.md` (goal, operator decisions,
   repo rules) and `task.parts.md` § Part 1.
2. `work/matchable-data-2026-12-28/decisions.md`, D1 to D9. They are decided. If
   one cannot be built as written, stop and say why in your report. Do not build
   something else.
3. `work/matchable-data-2026-12-28/report.gap-vuln.md`, whole. It is the analysis
   of the code you change, with file and line: what the code holds in memory when
   a row is written (§ 2), when a row is rewritten (§ 3), range reading (§ 5),
   names (§ 6), history (§ 7), the merge (§ 9), tests (§ 11), a design (§ 14 to
   16). That design puts the facts into the row. The coordinator decided
   otherwise (D1, D2), so take its facts and its key shapes, not its storage.
4. `docs/adr/0074-the-rows-are-files-by-day-of-publication.md`, 0071, 0073, 0050,
   0045, 0048, 0056.

## Goal

A later project matches an inventory against this store with a product, a version
and a range. Today a CVE row holds one score and names. You add the facts a
matcher needs, computed without a model and without a new network request, from
what `tools/vuln.py` already reads. Only what a source states.

## What to build

**The store.** `state/cve_facts/<YYYY>/<YYYY-MM-DD>.jsonl`, and
`state/cve_facts/older/<YYYY-MM>.jsonl`, one JSON object a line, sorted by id, the
same path rule as the row of that CVE (ADR 0074). One file may be at most 16 MiB.
A file above the mark costs that day's facts and never a row: the row write must
not depend on it. Row files, `ROW_KEYS`, `FILE_MAX` and every existing row stay
exactly as they are.

**When a line is written (D2).** When the code creates a row that was not on file,
it writes the facts line of that CVE. When a row is rebuilt and its CVE has a
facts line, the line is rebuilt too and written when a fact differs. A row from
before the change never gets a line. There is no day constant. Write the test
that proves it: an old row that changes for its own reasons leaves the row file
changed as today and the facts store untouched.

**The line.** Keys in this order, a key without a value is left out, except where
noted:

| Key | Value |
|---|---|
| `id` | the CVE id |
| `cvss` | every score a source states, in the order of the record, then of the marks. Each `{"score", "version", "severity", "vector", "by"}`. `severity` only as the source writes it. `by` as the row has it today (`cna`, `cisa`, `other`, `euvd`). No date (D4). No score is computed from a vector |
| `kev` | `{"added", "due", "ransomware"}` as the catalogue states them, when it lists the flaw |
| `links` | the addresses a source states behind a claim: `{"kev": [...], "ref": [...]}`. `ref` are the references the record tags `exploit`, three at most. No address is built (D9) |
| `affected` | the products of the record in its order, see below |
| `cut` | the number of products the cut left out, only when some were |
| `unstated` | what no source states: a list out of `cvss`, `affected`. A line always has `cvss` or names it here, and the same for `affected` (D3) |

A product of `affected`: `vendor`, `product`, `vendor_id` and `product_id` only
where the naming code returns exactly one (`report.gap-vuln.md` § 6, the builder
needs the full `Names`), `cpe[]`, `package`, `purl`, `collection` only as the
record carries them, `default` (the record's `defaultStatus`), `ranges[]`,
`versions[]` (exact single versions the record calls affected), `fixed_versions[]`
and `ranges_complete`, which is always written.

A range is `{"scheme", "introduced", "fixed"}` or `{"scheme", "introduced",
"last_affected"}`, `scheme` as the record's `versionType`, left out when it gives
none. The rules for `ranges_complete` are D6. The cut is D5: 50 products a record,
50 ranges and 50 CPE names a product.

Put the conversion of one `versions[]` entry beside the range code in
`tools/vuln_engine.py`, so that the reading of `versions[]` stays in one file. It
compares nothing. Do not write a second parser of version strings.

**Text from outside.** CPE strings, package names, versions and addresses come
from records that anybody can write. Give each a length bound and a pattern, in
the manner `trim` and `vs.safe` treat vectors and addresses today.

**A weaker status (D7, D8).** No new status word. One new history event `weaker`
with the reason `kev-removed`, `cisa-not-active` or `no-public-exploit`, written
where the code sees that change (`report.gap-vuln.md` § 7). KEV details that change
without a new listing must reach the line (`report.gap-vuln.md` § 16, risk 5). A
fire that started on the old code and merges after this change must not fail on
the new event kind: find out which copy of `tools/merge_state.py` and
`tools/vuln_history.py` such a merge runs, and make the change safe for it. Say in
your report how.

**The merge.** `tools/merge_state.py` learns the files under `state/cve_facts/`:
the union by id, a line is one unit, and when both sides changed a line the result
is the same bytes whichever side is ours. `python3 tools/merge_state.py resolve`
must handle a conflict on such a file, with a test in the tool's own selftest.
`state/` is one path in `config/fork-manifest.yaml` already: confirm that it
covers the new folder and say so.

**Reading.** One small reader that returns the facts line of a CVE id, for the
site build and for `python3 tools/vuln.py show` or `explain` (extend the one that
prints a row, do not add a command). `python3 tools/vuln.py check` and `readback`
know the store: a line without a row is a finding, a damaged line costs that line.

**The record and the docs.** Fill `docs/adr/0082-...md` (it exists as a template):
the decision is D1 and D2, with the numbers of the measurement
(`docs/measurements/2026-12-28-matchable-data-size.md`), the alternatives of
`decisions.md`, and the reopen condition: `state/cve_facts/` passes 300 MB, or one
file passes 16 MiB. Status accepted, deciders: the operator (the task of
2026-12-28 and its 12 month budget) and the coordinating session (design). Then
`python3 tools/adr.py index` and `check`. Update `docs/pipeline.md` § Vulnerability
rows (search for the heading, do not read the file whole) and
`docs/vulnerability-layer.md`: the store, the line, what `unstated` and
`ranges_complete` mean, and that a row without a line says nothing. Plain short
sentences, no em dash, no commercial product name.

## Out of scope

- Anything under `site/`: another stream publishes the facts.
- `tools/check_run.py`, `tools/compose_prompts.py`, `prompts/`, `.claude/`: another
  stream edits them now. If a gate fails on a file you do not own, report it and
  do not fix it.
- EPSS, `cpeApplicability`, `unaffected` entries, a converted CPE name, a backfill.
- Running `vuln.py stream`, `watch`, `update` or anything that writes `state/`.
  Work with fixtures, `$TMPDIR` and `replay`. `git status` must show no change
  under `state/`, `entries/`, `runs/` or `retros/` when you finish.

## Tests

Tests first, in the test files that exist (`tools/test_vuln_rows.py`,
`tools/test_vuln.py`, `tools/test_vuln_feeds.py`, the selftest of
`tools/merge_state.py`), with new raw records and a KEV listing under
`tools/fixtures/vuln/`. Cover at least: a record with two scores, one without any
score, a KEV listing with a due date and its removal, a record with 300 products
and one with 300 ranges, a malformed record, a record whose CPE is not a CPE, a
product with `defaultStatus: affected`, `changes[]`, a version that is words, an
old row that changes, a facts file above the mark, a merge of two changed lines
in both directions, and a second run with no change that writes nothing.

## Commands that must pass

```
python3 tools/test_vuln.py && python3 tools/test_vuln_rows.py && python3 tools/test_vuln_feeds.py && python3 tools/test_vuln_known.py
python3 tools/merge_state.py --selftest      # or however the tool runs its own tests
python3 tools/test_fork_sync.py
python3 tools/adr.py check
python3 tools/vuln.py check
```

## What you report

Write `work/matchable-data-2026-12-28/done.facts.md`: the files you changed, each
decision D1 to D9 with where it is implemented, the output of the commands above
(the last lines), the size of a facts line in your fixtures, anything you could
not do or prove, and open questions. Return at most 300 words with the same
points.
