# Fix set T3: state edits and the threat model tool

Read `work/platform-review-2026-12-26/spawn.common.md` first. It holds the rules and the output contract. Your report file is `work/platform-review-2026-12-26/impl/T3.md`.

**Your files:** `tools/state_edit.py`, `tools/test_state_edit.py`, `tools/threat_model.py`, `tools/test_threat_model.py`, and `state/cves_seen.json` for exactly two rows, changed through the tool.

## Items

1. **F9: `state_edit.py cve --source` accepts any string.** `tools/state_edit.py:128` and `:156`. Two rows of `state/cves_seen.json` (CVE-2026-149358 and CVE-2026-145459, near lines 13559 and 13566) hold an entry id where a URL belongs. The STIX export has been invalid since 2026-12-22 for it (two errors of the OASIS validator in `bundle.json` and `recent.json`). Evidence: `work/architecture-challenge-2026-12-26/lanes/G.md` finding 5 and `lanes/J.md`. Build: the tool refuses a source that is not an http or https URL, with a message that says what to pass. Then correct the two rows through the tool: find from the entries that cover these CVEs which source URL belongs there (the URL the fire meant, from the entry's `sources[]` or the run's work folder). If you cannot tell which URL was meant, say so and propose the value, do not guess. Check the whole file for other values of that field that are not URLs and report the count. Run `python3 tools/state_edit.py check`.
2. **F9: "asked" means printed.** `tools/threat_model.py:174` counts a threat-model question as asked when it was printed into a fire's plan, not when an agent searched it. Evidence: `lanes/A.md` finding 5. No live case exists yet (no requirement record is on file, by the operator's order, so do not add any). Make the word true: either the state says "printed" until an answer or evidence line arrives, or the count is named for what it is. Keep stored state readable (old values must still load). Read decision records 0034 and 0041 first.

Run your two test files. Do not touch other state files.
