# Lane w4-rows: a row's title keeps its comparison signs and ends on a word

Read `spawn.common.md` first. Then rows D-152 and D-153 of `site-defects.md`, `lanes/w3-a.md` and `lanes/w3-rules.md` (how rows are built and stored), `docs/vulnerability-layer.md` (the rows, the seed, the watch) and `tools/vuln_rows.py` around `_clean` and the place that builds `title`.

**Skills:** `engineering:debug` (find the cause and every place that shares it before you change a line), `engineering:testing-strategy`.

**Your files:** `tools/vuln_rows.py`, `tools/vuln_sources.py` (only `plain` and the title's limit, if the cause is there), `tools/vuln.py` (only a command for step 3), their tests, and `state/cves/` with `state/cve_stream.json` in step 3. Another agent rebuilds the site under `site/` in this checkout: touch nothing there. Commit nothing.

## The two defects

1. **D-152.** `_clean` removes every `<`, `>` and backtick from a record's title, so "<= 1.7.1" is stored as "= 1.7.1" and an affected range reads as one version. 1,079 stored titles have the pattern. The signs were removed so that no markup of a record reaches a page. Keep that protection and keep the meaning: remove what is a tag (and say exactly what counts as one), keep a comparison sign, and never trust the row for safety: the site escapes every title where it becomes HTML (check that `site/cve_stream.py`, `site/cve_history.py`, `site/assets/js/vulns.js` and the JSON parts under `data/vulns/` do, by reading them, and name any place that does not, with the line, for the commander).
2. **D-153.** A title is cut at 120 characters in the middle of a word and without a mark ("to execute arbit"). Cut at the last word boundary before the limit and end with "…", so that a reader sees that it was cut. About 4,260 rows reach the limit. Look whether other stored texts of a row are cut the same way (`ref`, the names) and say what you found: an address is never shortened with a mark.

Tests first, each failing before the fix: a title with "<= 1.7.1" and with "< 2.0 and >= 1.4" keeps its signs. A title with `<script>alert(1)</script>` and with `<img src=x onerror=...>` loses the tags. A long title ends on a whole word with "…" and stays within the limit. A short one is unchanged.

## 3. The stored rows

The rows in `state/cves/` hold the old titles. A row is rewritten only when its record changes, so most would keep them for good. Give `tools/vuln.py` a way to read the titles of stored rows again from the CVE list (the seed has its own copy of the list: use it, download nothing that is not needed) and to change nothing else in a row: no status, no source's mark, no day. It prints how many titles changed and how many of them got a sign back or a clean end. Run it on the tree, then `python3 tools/vuln.py check`, `python3 tools/state_edit.py check` and the row tests. `main` gets new rows from the watch three times a day, so the files you rewrite will meet a merge: check with `tools/merge_state.py` and a test that a row whose title changed on one side and whose facts changed on the other merges to the new facts with the new title.

Network, if the list has to be read: `raw.githubusercontent.com`, `github.com`, `codeload.github.com`, `objects.githubusercontent.com`, with `SSL_CERT_FILE=/etc/ssl/cert.pem`. Run no replay. Use GitHub's API as little as you can: its keyless limit is shared with the watch.

## Return

At most 12 lines: the cause, what counts as a tag, the numbers of step 3, the tests, any place of the site that does not escape a title (file and line), what you did not do. Confidence. Skills used. Report: `lanes/w4-rows.md`.
