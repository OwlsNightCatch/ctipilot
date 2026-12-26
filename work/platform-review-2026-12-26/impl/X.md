# X: the texts of round 3

Release v4.163, banner unchanged, CHANGELOG entry extended. Nothing committed.
`prompts/cti-run.md` against `main`: 34 insertions, 17 deletions, net **+17** lines (984). This set added no line to it. `prompts/quality-audit.md`: net 0 (283).

## Items

1. **C3a, the age limit: done.** `CLAUDE.md` (changelog rule), `cti-run.md` step 3a, `quality-audit.md` (role paragraph, items 6b, 12 and 16, Phase 3b step 3, factual errors in Phase 4, legacy re-verification), `check-run-fixes.md` (`change-line`), `entry-template.md`, `cti-verification.md` check 10 (i), `docs/pipeline.md` (Entry lifecycle, The change line), record 0060, CHANGELOG. Also `docs/goals.md` goal 6 and `README.md` ("One living entry"), which still said that only an update returns.
2. **The number: done.** It stood in the CHANGELOG table only (0060 had it right). Two rows now: since 10-26, and since 10-01. The counts with the limit are from `impl/T4c.md`: 2 of 17 since 10-26, 9 of 80 since 10-01.
3. **T2b 2 to 5: done.** Checked against `CVE_PAGE_RE` and `cve_record_text` in `fetch_source.py`.
4. **T4b 3, 4, 5, 7: done.** "Never `internal`" stands in step 3a, `pipeline.md` and 0060, at any age.
   - It contradicted `quality-audit.md` item 12, which told the audit to lower a `high` entry with `internal: true`. Item 12 now asks for a reader-facing correction. The CHANGELOG names the replaced text.
5. **S1b 1 to 6: done.** Each checked in `site/build.py`, `stix_model.py`, `misp_model.py`.
6. **Agreement: see below.**
7. **Checks: below.**

T4c's requests 1, 2 and 5 are taken too.

## Corrected because the text differed from what was built

| Where | Was | Now |
|---|---|---|
| 0055, `pipeline.md`, `cti-run.md`, `check-run-fixes.md`, CHANGELOG | An entry of a run from v4.163 on may cite the CVE record | Only an entry **first published** from v4.163 on. A fire that updates an older entry gets a FAIL |
| 0055, `pipeline.md` | The gate checks address, role and id | It checks all conditions, the other primary source too |
| 0055 | The record is read with `cve-record` only | `cve-record` or `extract`, both cached |
| 0057, `pipeline.md` | The gate warns on an `owed` row | Only `check_run.py --all` does |
| 0060, `pipeline.md` | Kind is `action` or `priority` | Another kind the diff supports passes too (`cti-run.md` still asks for one of the two) |
| 0061 | `HASHES` holds the script's version | The file names none. `HASHES` holds the release its text matches |
| 0062 | 1,115 reports move on the first build | 1,294, 179 of them for the label alone. Rule 2 covers the label, the MISP event moves the same way |
| CHANGELOG | "as a second source", no `single-source-flag`, no label, no `extract`, no `fire_review` | Corrected and added |

0054, 0056, 0058, 0059, 0063 and 0064: nothing in T4b, S1b or T2b contradicts them. Their other numbers were not counted again.

## Checks

| Command | Result |
|---|---|
| `compose_prompts.py --check` | four files `in-sync` |
| `test_prompt_commands.py` | 7/7. It failed once on "v4.163" in `cti-run.md`, which now names a date |
| `adr.py index`, `adr.py check`, `test_adr.py` | index matches, 64 records and 0 problems, 12 of 12 |
| Relative links of the changed docs, prompts and records | 0 bad (the template's two `url` placeholders aside) |
| `site/content_model.py` | imports, comment change only |

Not run: `check_run.py --all`, `site/build.py`, `site/test_build.py`.

## Needed elsewhere

1. **The date in `cti-run.md` § Canonical phrasing**: "an entry first published before 2026-12-27 may not cite it". It holds when v4.163 is on `main` before the fire of 12-27 03:55Z. If not, move the date.
2. `site/build.py`, comment near line 8340: "CSP is `script-src 'self' https://cloud.umami.is`" is `script-src 'self'` now.
3. From T4c, not my files: the docstring of `tools/build_prior_coverage.py`, the sort in `tools/coverage_lookup.py:810`, the flaky test in `tools/test_publish_run.py` (2 failures in 7 runs, it can fail the gate).

## For the operator

The 30 days keep out 15 of the 17 corrections the first question was about, not only the review days (T4c). Since 10-01 the rule would have returned 9 entries with 30 days, 15 with 60, 20 with 90. The operator chose 30 before these counts existed. Built and written as decided, 0060 gives the numbers.
