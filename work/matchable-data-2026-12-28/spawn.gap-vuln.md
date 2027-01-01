# Brief: gap analysis of the vulnerability layer (step 1b, read only)

Read `work/matchable-data-2026-12-28/task.context.md` first, then `task.parts.md`
§ Part 1 and the data bullet of § Part 6. You change nothing in the repo except
your report file. Run no command that writes state (`vuln.py stream`, `watch`,
`update`). `--help`, `show`, `explain`, `status`, `rules`, `check` and the tests are
fine when they only read.

## Goal

The coordinator plans Part 1: more facts on every new CVE row (every CVSS score
with vector, KEV details, the address behind exploitation claims, affected products
with CPE, package names, OSV style ranges, fixed versions, `ranges_complete`,
`vendor:` and `product:` ids). He needs facts with file and line to brief an
implementer. Report what is there, not what should be.

## Read

`docs/vulnerability-layer.md`, the section on vulnerability rows in
`docs/pipeline.md` (search, do not read the file whole), `tools/vuln.py`,
`tools/vuln_rows.py`, `tools/vuln_sources.py`, `tools/vuln_feeds.py`,
`tools/vuln_engine.py`, `tools/vuln_names.py`, `tools/vuln_history.py`,
`tools/vuln_known.py`, `tools/vuln_vendor.py`, their tests and
`tools/fixtures/vuln/`, `config/product-names.yaml`,
`config/vulnerability-rules.yaml`, `tools/merge_state.py`,
`config/fork-manifest.yaml`, and the decision records 0044, 0045, 0048, 0050,
0051, 0056, 0071, 0072, 0073, 0074.

## Questions to answer, each with file and line

1. **The row.** Every key of a row today, where it is written, its exact
   serialization (key order, separators), and the code path from a source record
   to a row. Three real example rows.
2. **What the code holds at that moment.** When a row is written, which parts of
   the CVE record, the KEV entry, the EUVD record, the Microsoft and GitHub data
   are in memory? For each wanted fact of Part 1: is it already read, read and
   dropped, or not fetched at all? In particular: all `metrics` of the CNA and ADP
   containers with their vectors, `dateAdded`, `dueDate` and
   `knownRansomwareCampaignUse` of KEV, reference tags (`exploit`), `affected[]`
   with `cpes`, `packageName`, `collectionURL`, `versions[]`, and
   `cpeApplicability`. No new network request is allowed, so say what would need
   one.
3. **When a row is rewritten.** A row is created once. What later rewrites it (a
   new score, a KEV listing, a record update)? This decides what "only from now
   on, no existing row is rewritten for it" means in code. Propose the cleanest
   cut: for example new facts on rows created on or after a first day, and what
   happens when an old row changes for its own reasons. Is there a `rows_since`
   and where is it published?
4. **The preferred score.** The existing rule for `score` and `way`, and where the
   rules of `config/vulnerability-rules.yaml` read them.
5. **Range reading.** What `tools/vuln_engine.py` offers that Part 1 can reuse to
   turn `versions[]` of a record into `introduced` / `fixed` / `last_affected`
   with a scheme: the functions, their inputs and outputs, what they call unclear,
   the second reader, the fixtures. What is missing for a plain conversion without
   an installed version.
6. **Names.** What `tools/vuln.py name` and `tools/vuln_names.py` return, when a
   result is unique, and how a row could get `vendor_id` and `product_id` from it
   without inventing one.
7. **History and weaker status.** How `state/cve_history.jsonl` and
   `tools/vuln_history.py` record events, and whether a status that becomes weaker
   (a KEV entry removed, an `exploited` claim withdrawn) is handled today.
8. **EPSS.** How it is read and why it stays out of the rows, the public file a
   consumer could join, and whether any cheap way exists that does not rewrite
   every file every day.
9. **State files.** How `tools/merge_state.py` merges `state/cves/` (by line, by
   key?), what a new key in a row or a new file beside the rows would need there
   and in `config/fork-manifest.yaml`, and what `tools/vuln.py check` and
   `readback` verify about rows.
10. **Coverage in words a consumer can rely on:** which sources, since which day,
    how many rows today, what the stream misses and what "holes" are. Quote the
    docs where they already say it.
11. **Tests.** Which tests cover the row writer, how they are run, how long they
    take, and whether they need the network.
12. **Anything in the task context that is wrong** against the repo at HEAD.

## What you write and return

Write the full answers to `work/matchable-data-2026-12-28/report.gap-vuln.md`, as
long as the facts need. Add at the end: the smallest design you would choose for
Part 1 (in the row or beside it, the key names, the status vocabulary for
exploitation that the sources support, the cut for "from now on"), the files it
touches, and its risks. Return at most 400 words: the findings that change the
plan, and your recommended design in five lines.
