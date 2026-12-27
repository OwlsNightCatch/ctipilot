# 0074. The rows are files by day of publication

- **Status:** accepted
- **Date:** 2026-12-27
- **Deciders:** operator (decision D1 of 2026-12-27: a row for every CVE), platform review session of 2026-12-27 (design)

## Context

A row for every CVE ([0071](0071-every-cve-is-a-row-and-a-rule-chooses-the-leads.md)) means about 680 new rows a day, and older records that change. Every fire and three watch runs a day commit what changed. Two branches can write at the same time. One file for all rows would grow by 80 to 110 MB a year, and the site's loader stopped at 16 MiB.

## Decision

A row stands in `state/cves/<YYYY>/<YYYY-MM-DD>.jsonl`, by the day its CVE was published. A CVE published before 2026-11-27 stands in `state/cves/older/<YYYY-MM>.jsonl`, by month. That first day never moves, or a row would stand in two files. The path follows from the row alone, so there is no index. Inside a file the rows are sorted by id, one JSON object a line.

A file is written only when a fact of a row changes. A new date of change alone is a re-export and writes nothing. The rows hold what public records say. What was decided stays in `state/cve_history.jsonl` ([0050](0050-a-dropped-cve-keeps-its-history-and-returns-on-a-new-fact.md)), and what was published in `entries/`. `tools/merge_state.py` joins two versions of a file row by row and field by field, with the same bytes in both directions. No side ever removes a row. A withdrawn CVE keeps its row with the day (`gone`).

## Consequences

A commit touches the newest files and a few old ones: measured in the design with 21,974 rows, one daily fire rewrites 13 files and 2.1 MB on average, about 290 KB compressed. The size grows by about 87 MB a year, 12 MB compressed. The seed of 30 days made 22,979 rows in 76 files, 7.7 MB. A damaged line costs one row and a message. A question over all rows has to read all files.

## Alternatives rejected

- One file for each month: about 7 MB rewritten in every commit.
- Ranges of CVE ids: the ids of one day are spread over many ranges, so a commit touches far more files.
- One file for everything: too large for the site's loader, and rewritten whole each time.
- A database file: git cannot show or merge a change in it.

## Reopen when

`state/cves/` passes 200 MB, or one file passes the 4 MiB at which the reader stops.

## Links

CHANGELOG 4.166 · `tools/vuln_rows.py`, `tools/merge_state.py` (`merge_cve_rows`) · `docs/pipeline.md` "Vulnerability rows" · `work/platform-review-2026-12-27/contracts.md` section 2, `lanes/w3-a.md`, `lanes/w3-d.md` · [0050](0050-a-dropped-cve-keeps-its-history-and-returns-on-a-new-fact.md)
