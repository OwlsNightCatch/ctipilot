# Fix set T4b: the gate and the entry tool, second pass

Read `work/platform-review-2026-12-26/spawn.common.md` first. It holds the rules and the output contract. Then read `work/platform-review-2026-12-26/contracts.md` (binding shapes), `impl/T4.md` (what the first pass built) and the "Needed elsewhere" part of `impl/T5.md`. Your report file is `work/platform-review-2026-12-26/impl/T4b.md`.

**Your files:** `tools/check_run.py`, `tools/test_check_run.py`, `tools/entry_record.py`, `tools/test_entry_record.py`, `tools/claim_ledger.py` and its test, `tools/threat_records.py` (one docstring). Not yours: `site/`, prompts, docs (another implementer builds the site side of C3 right now, and an integrator writes the prompts, both from the same contracts file. Do not wait for them).

## Items

1. **C1, citation exception.** `BLOCKED_SOURCE_PATTERNS` at `tools/check_run.py:190`. Build exactly the contract. Find every place that counts sources (two-source rule, `multi-source`, primary checks, the new `source-label` check) and make sure the CVE record never counts. Tests: allowed case, each refused case (primary role, no other primary, CVE id not in `cves[]`, an NVD page, the API endpoint, an entry of an older run). Read decision record 0011 or whichever covers the ban first (`grep -l "cve.org\|NVD" docs/adr/*.md`).
2. **C2.** Set the switch to `True`. Run the replay again and confirm the five questioned lines of `impl/T4.md`. Confirm that `check_run.py --all` still ends 0 warn (the check judges runs from v4.163 on only).
3. **C3, correction change line.** Build the contract in `tools/entry_record.py` (`add`, `amend`, `apply`, the batch form) and in the gate (`check_change_lines` at about `tools/check_run.py:7536` and wherever a change line on a non-update record is refused today). Read decision record 0042 first. Replay: the 73 corrections since 2026-10-01, how many meet the condition (the challenge counted 22 that changed a task or the priority, 17 of them on critical or high entries, `work/architecture-challenge-2026-12-26/lanes/G.md`). Old records must pass unchanged.
4. **Notification rows in the run record.** The gate rule set T5 asks for (`impl/T5.md`, "Needed elsewhere", first block), exactly as written there. Old records without the key pass.
5. **`tools/claim_ledger.py:169` and `:1326`:** add `cvss_version` to the key tuple and to `_CVE_KEYS`, so the verifier sees the version with the score. Run its test.
6. **`tools/threat_records.py:723`,** docstring of `tasks`: "`asked` maps a key to the time a fire last carried it." becomes "`asked` maps a key to the time a fire last asked it, which takes a trace of a search."
7. **Version gate.** The release is v4.163, so `ARCH_REVIEW_FROM` stays. Use the same constant for C1 and C3.

Run `python3 tools/test_check_run.py`, `python3 tools/test_entry_record.py`, the claim ledger test, and once at the end `python3 tools/check_run.py --all --no-link-check` (report the summary line. The prompt banner still says v4.162 while you work, so a version check may complain: say so and go on). Under "Needed elsewhere" give the exact prompt and doc wording for C1 and C3 (Phase 4 source rules, the `check-run-fixes.md` rows, `docs/pipeline.md` § Entry lifecycle, the verifier's rule for C1).
