# Set N: two new tools from the ideas lane

Read `work/platform-review-2026-12-25/wave2/common.md`. Then `work/platform-review-2026-12-25/wave2/I.md`, ideas 6 and 7 with their prototypes under `scratch/I/`. Your report file is `wave2/N.md`.

Your exclusive files: `tools/lookup.py`, `tools/test_lookup.py`, `tools/recall_check.py`, `tools/test_recall_check.py`.

1. **`tools/lookup.py`**: the store's read interface for a triage agent or an analyst at a shell. Given a CVE id, a product name, an entity name or alias, an ATT&CK technique id or a free word, it prints the matching entries' triage fields compactly (title, priority, status of exploitation, affected products, the labelled lines Exposure, Detection, Triage, Defender takeaway, techniques, entry URL path), newest activity first, a few hundred tokens per entry, `--json` for the same as structured data, `--limit N`. It reads the entry store directly and needs no per-run index. It never prints anything the entries do not carry. Measure tokens per answer against reading `briefbook.json`.
2. **`tools/recall_check.py`**: an outside yardstick for recall. For a date range it reads the high-rated advisories of NCSC-NL (the `[H/H]` class) and CERT-EU through `tools/fetch_source.py` recipes or `extract`, and reports per advisory whether the store covers it (by CVE, else by product name), with the entry and its priority, and a short list "rated high there, absent or lower here". It writes nothing to the store. Network errors are reported per source and never read as "not covered". Run it for 12-11 to 12-25 and put the result in your report. Tests run offline on fixtures.

Requests: one line each for the audit prompt (the recall check as a weekly coverage input) and for `docs/operating.md` (the lookup tool), to owner P.
