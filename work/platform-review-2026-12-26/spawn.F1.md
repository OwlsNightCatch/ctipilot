# Fix round 1, tools: what the cold review found

Read `work/platform-review-2026-12-26/spawn.common.md` first (rules and output contract). Then `work/platform-review-2026-12-26/cold.md` (the cold reviewer's report: read each finding you fix in full) and `contracts.md`. Your report file is `work/platform-review-2026-12-26/impl/F1.md`.

**Your files:** `tools/check_run.py`, `tools/test_check_run.py`, `tools/fetch_source.py` and its tests, `tools/publish_run.py`, `tools/test_publish_run.py`, `tools/run_record.py`, `tools/test_run_record.py`, `tools/build_prior_coverage.py`, `tools/coverage_lookup.py`, `tools/revision_watch.py` and their tests. Not yours: `site/` (another implementer fixes the site findings now), prompts, docs.

## Items (numbers of `cold.md`)

1. **Finding 1, wrong output.** A spelling variant of the CVE record page (lower-case path, a percent-encoded letter) escapes the C1 rules and counts as a source. Fix it in every place that recognises the page (the block list, the C1 exception, every source count, the KEV check, the fetch tool's page pattern): one function decides whether a URL is a CVE record page, on the unquoted, lower-cased host and path. Only the exact canonical form `https://www.cve.org/CVERecord?id=CVE-…` is citable, every other spelling of that page is refused with a message that gives the canonical form. Tests for both variants, for `http://`, for a host without `www.`, and for a trailing fragment or extra query parameter.
2. **Finding 2.** A test that holds the shipped value of `QUESTION_ESTATE_GUESS_DROPS` (`True`), so that the operator's decision C2 cannot be switched off without a failing test.
3. **Finding 3.** The estate rule misses "no constituency nexus" and "no constituency path" (UnrealIRCd CVE-2026-114713 on 11-14, WhatsApp CVE-2026-23871 on 12-10, both KEV). Add the wording, replay over all run records since 2026-11-01 and list every line the rule now questions. Judge each new line: is it the case C2 means (an exploited flaw dropped on a guess that nobody here uses the product), or a drop with a stated precondition? Report the count and any false question. Keep it a WARN.
4. **Finding 5.** The notification line that `live` prints is sent to the operator's phone as it stands. Make the text to send free of a bracket tag: say in words whether the finding is new or was raised to critical, or print the tag outside the text to send. Keep the test in step.
5. **Finding 6.** A test for a second `live` call while a row is still `owed`.
6. **Finding 7.** A second `pipeline` notification in one run must not overwrite the first: both stay as rows. Test.
7. **Finding 10, unconfirmed.** Check whether `tools/revision_watch.py` reports noise for a cited CVE record page (the record changes often for reasons that do not touch the fix). If it does, say what a fire would see and fix it in the smallest way that keeps a real change of the fix data visible. If it does not, say how you know.
8. **Leftovers of the implementers:** the module docstring of `tools/build_prior_coverage.py` and the sort at `tools/coverage_lookup.py:810` (`impl/T4c.md`, "Needed elsewhere" 3 and 4).

Finding 8 of `cold.md` is left as it is (record 0060 gives it to the composer). Finding 9 is the commander's.

Run the test files of every tool you touch, `python3 tools/test_prompt_commands.py`, and at the end `python3 tools/check_run.py --all --no-link-check` (report the summary line).
