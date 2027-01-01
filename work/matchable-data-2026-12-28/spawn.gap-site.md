# Brief: gap analysis of the site and its data files (step 1b, read only)

Read `work/matchable-data-2026-12-28/task.context.md` first, then `task.parts.md`
§ Part 6 and the export sentences of Parts 2, 3 and 5. You change nothing in the
repo except your report file. You may run `python3 site/test_build.py` and other
tests. Do not run `python3 site/build.py` (another subagent measures the build at
the same time, and two builds would write the same folder).

## Goal

The coordinator plans how the new facts are published: new row fields in the parts
of `data/vulns/` that exist, a sha256 per part and a coverage statement in
`index.json`, the key `schema` on data files that lack it, JSON Schemas, the Facts
part of a finding page, the CVE view on `/vulnerabilities/`, Detection items as
records in `data/hunts.json`, product summaries on finding pages. He needs facts
with file and line to brief implementers. `site/build.py` has 12,667 lines: read it
by search and by section, never whole.

## Read

`site/build.py` (the writers of every file under `data/`, the finding page, the
hunt page, the feeds page, `llms.txt`, the size check), `site/cve_stream.py`,
`site/cve_history.py`, `site/content_model.py`, `site/components.py`,
`site/stix_model.py`, `site/misp_model.py`, `site/data_keys.json`,
`site/test_build.py`, `site/test_cve_pages.py`, `site/test_exports_guidance.py`,
`site/README.md`, `docs/pipeline.md` (the sections on exports and data files),
`.claude/memory/design-system.md`, `.claude/memory/ui-writing-style.md`,
`.claude/memory/stix-export-layer.md`, the decision records 0040, 0062, 0079, 0080,
0081.

## Questions to answer, each with file and line

1. **The data files.** A table of every file the build writes under `data/` (and
   the CSV, STIX, MISP, feed files beside them): the function that writes it, its
   top level keys, whether it carries `schema`, its size today if a built copy
   exists in the output folder, and which of them a matcher would read. Where
   adding `schema` to a file would break a consumer or a test (for example a file
   that is a bare list).
2. **`data/vulns/`.** How `site/cve_stream.py` cuts the rows into parts under
   4 MiB, the exact shape of `index.json`, `decided.json`, `day/<date>.json`,
   `older.json`, `on-file.json`, whether rows pass through unchanged (so that a new
   row key would appear without a code change) or key by key, where `rows_since`
   stands, and where a sha256 per part and a coverage statement would go.
3. **`/vulnerabilities/`.** How the page loads the parts and filters, what it
   shows for one row today, where the label "computed, not reviewed" stands, and
   what showing the new facts for an entered CVE id would touch (script, policy of
   ADR 0079 and 0081).
4. **The finding page.** Where the Facts part and the Affected part are built,
   what they show per CVE today (`cves[]` keys used), and how a product of
   `affected_products[]` resolves to its `product:` record. Where the entity page
   shows a product `summary`.
5. **Detection.** Every place the `**Detection:**` line of an entry is parsed and
   exported: `data/hunts.json`, the hunt page, STIX, MISP, CSV, feeds, the alert
   file. The exact record shape in `hunts.json` today. What a list of items with an
   optional fenced code block per item would need in each place, and how the page
   policy treats code blocks.
6. **Does every entry already have a matchable record?** A finding without a CVE
   must be matchable by its `product:` key and a stable id. Which existing data
   file lists every entry with its id and its `product:` keys? If one does, say
   which and with which keys. If none, say what is missing.
7. **`cves.json` and `cves.csv`.** Their shape, how exploitation and CVSS appear,
   and where the entry's `affected` and `fixed` text goes. Where an entry's
   structured ranges and the row's ranges could stand side by side with their
   origin.
8. **Determinism.** How the build decides not to rewrite an unchanged file, what
   makes output order stable, and the test that proves a second build writes
   nothing.
9. **`site/data_keys.json` and schemas.** What it promises, how the tests use it,
   whether any JSON Schema exists in the repo, and whether a schema validator is
   available without a new dependency (check `requirements*.txt`, the workflows
   and decision record 0039 on pinned packages).
10. **The size check** (`SITE_SIZE_WARN_MIB`) and any other warning of the build.
11. **Commercial names.** Every place in `site/`, `docs/`, `tools/`, `prompts/`,
    `config/` and `.claude/` that names a commercial security or log product as an
    example (the task names `site/README.md` and a comment in `site/build.py`
    about `cves.csv`). File, line and the phrase.
12. **The feeds page and `llms.txt`:** where they are written and what they say
    about the data files.
13. **Anything in the task context that is wrong** against the repo at HEAD.

## What you write and return

Write the full answers to `work/matchable-data-2026-12-28/report.gap-site.md`, as
long as the facts need. Add at the end the smallest design you would choose for
Part 6 and the export sides of Parts 2, 3 and 5, the files it touches, the tests
to extend, and its risks. Return at most 400 words: the findings that change the
plan, and your recommended design in a few lines.
