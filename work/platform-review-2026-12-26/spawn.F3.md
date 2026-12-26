# Fix round 1, leftovers

Read `work/platform-review-2026-12-26/spawn.common.md` first (rules and output contract), then the "Needed elsewhere" and "Seen, not changed" parts of `impl/F1.md` and `impl/F2.md`. Your report file is `work/platform-review-2026-12-26/impl/F3.md`. Nobody else is editing the tree now.

**Your files:** the ones each item names.

1. **`docs/adr/0054`, `docs/adr/0057`, `docs/pipeline.md`:** `impl/F1.md`, "Needed elsewhere" 1 to 3. Check each number against `impl/F1.md` before you write it. These records were written today and are not committed, so correct them in place. Run `python3 tools/adr.py check`.
2. **`docs/adr/0055`, Consequences:** add what `impl/F1.md` item 7 found: the revision watch never reads a cited CVE record page, so a later change of the fix data in the record reaches no fire through the watch. One sentence.
3. **A test that holds the two helpers together** (`impl/F2.md`, "Needed elsewhere"): `content_model.is_cve_record(url)` on the site and `fetch_source.cve_record_page(url)` in the tools must say yes to the same URLs. Put it where the tools' tests already import the site's model (look at how `tools/check_run.py` imports `content_model`), with the variants of F1's test plus ordinary source URLs. If they disagree on any variant, do not paper over it: report it, and fix the helper that is wrong against contract C1 (`contracts.md`).
4. **`tools/check_run.py`, the NVD pattern** (`BLOCKED_SOURCE_PATTERNS`): `/vuln/detail/cve-…` in lower case passes the block. Make the per-CVE page patterns of NVD and MITRE match without regard to case, with a test. Confirm that no entry in the store newly fails (`python3 tools/check_run.py --all --no-link-check`).
5. **`tools/revision_watch.py`, `watched_pages`:** it ignores a returned correction when it computes the 14 days of activity. Use `content_model.entry_activity_ts` as the other tools do. Test, and confirm that today's watch list is unchanged (`python3 tools/revision_watch.py --help` first, then the read-only form of its check on the newest run id, or compare the function's output before and after in a scratch script).

Run the test files of what you touched and `python3 tools/check_run.py --all --no-link-check` (report the summary line).
