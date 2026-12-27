# Cold review of Wave 3 (v4.166): prompts, agents, docs, records, site

Read-only. Nothing in the tree was changed except this report. The code was read where a text makes a statement about it.

## Fix before ship

1. **`site/cve_stream.py:98` says "The hourly watch reads it, a fire does not".** False, on the public page and in `data/vulns/index.json`. `.github/workflows/cve-watch.yml:20` runs three times a day (`17 10,16,22 * * *`). It is also a fixed cadence, wrong for an instance, and `tools/vuln_stream.py` does read GitHub in a fire where the network allows it. `site/test_cve_pages.py:394` asserts the same words. Fix in both: "Read by the watch between the fires".
2. **`prompts/rule-admitted.md:18` and `:22`, a second finding on a flaw already due.** Its id is the same (hash of the lowest CVE), so the entry's block already holds it. The text says that the record "adds" the block and names `rule_admission` in `--fields`. An agent that does so with an unchanged block gets the `changelog-fields` WARN of `tools/check_run.py` (a declared field that did not change). Fix, one sentence after line 22: "When the block already has the id, leave the block and do not name it in `--fields`. The CVE's `status: exploited` closes the finding."
3. **"Every CVE" on the reader's surfaces.** Rows exist for CVEs published since 2026-11-27 (`FIRST_DAY`, `tools/vuln_rows.py:36`) and for older ones that changed since or were seeded. The page says "Every CVE from six public sources" (`site/cve_stream.py:856`, `site/build.py:6391`, `:7749`, `:14224`, `README.md:19`), and nothing in that sentence limits it. A reader who misses a row can take it for an all-clear. Fix: "New and changed CVEs from six public sources". `CLAUDE.md:7`, `docs/pipeline.md:1191`, `docs/vulnerability-layer.md:5` and `prompts/cti-run.md:216` and `:318` have the same words. There it is a note, because `cti-run.md:324` and the S8 text say that the rows are not complete.

## Notes

4. `prompts/verification.md:67-74`: "Older material qualifies only as one of these" does not name a due finding or a stream lead older than the window. `prompts/cti-run.md` PD-7 (d) allows the lead. Add one bullet.
5. `prompts/rule-admitted.md:45`: nothing says what to do with a finding that already waits. Add: "One with `wait.tried` waited before. Look for what is new since, then compose it or say `wait` again."
6. `prompts/rule-admitted.md:39` and `tools/vuln_stream.py`, `settle`: the agent's word `covered` is refused only while a CVE is in no entry. It is accepted while no entry says that the flaw is exploited, so it can close the case of lines 17 and 18. Either the tool also checks `unsaid()`, or line 44 says that it does not. Read in the code, not run.
7. The entry rule stands in full in `prompts/cti-run.md:324` and in `prompts/rule-admitted.md:7`. Every fire pays for the first. One sentence and the pointer are enough there.
8. `tools/coverage_lookup.py:224` says "S8 researches it" also for `due_carried`, which is not in S8's slice.
9. `prompts/check-run-fixes.md:62` names `due` only. The gate also accepts `due_carried`.
10. `data/cve-stream.json`, `advisories[].priority` is always null. Contract § 6 drops it. Harmless in a deprecated file.

## Clean

- **Commands and keys.** Every `vuln.py` call the prompts quote matches `--help`. The keys they name are the keys the tool writes. The fallback calls of S8 (`enisa-euvd window --hours`, `ghsa --days`) exist.
- **Priority and PD-11.** No text says that the tool sets a priority. PD-11 has the two stated exceptions and no other loosening.
- **Records 0071 to 0074.** Form, index, superseded lines and content agree with the code read. No live document outside `docs/adr/`, `docs/audits/` and memory points to 0046 or 0049.
- **The page.** Up to 100 rows stand in the HTML without script. `vulns.js` stores nothing and fetches only from the site's own path. The CSP is unchanged. `build.py` has no new identity literal. `/cves/` and `/stream/` redirect and keep query and fragment.
- **Banner and CHANGELOG 4.166** are there. The sizes in the CHANGELOG match the files now.

## Size, bytes

| File | Before | After |
|---|---|---|
| `prompts/cti-run.md` | 177,336 | 179,584 |
| `prompts/quality-audit.md` | 81,048 | 82,637 |
| `.claude/agents/cti-research.md` | 71,434 | 72,753 |
| `.claude/agents/cti-verification.md` | 62,528 | 62,851 |
| `prompts/verification.md` | 8,274 | 8,862 |
| `prompts/check-run-fixes.md` | 30,162 | 31,478 |
| `CLAUDE.md` | 31,056 | 31,547 |
| `prompts/rule-admitted.md` | none | 3,987, read only when a finding is due |

## Checks

Keys blanked: `test_prompt_commands.py` 8/8, `test_adr.py` 12/12, `adr.py check` 74 records and 0 problems, `compose_prompts.py --check` in sync, `site/test_cve_pages.py` 167/167, `site/test_build.py` all passed (it skips the browser), `test_vuln.py` 126/126, `test_vuln_known.py` 22/22, `test_vuln_rows.py` 34/34.

Not done: `site/browser_check.js` was read in the diff and not run (no browser here), so layout, focus and the redirect script are unproven. `check_run.py --all` belongs to the gate agent. No replay. No trial fire has read the new prompts. The diff of `site/test_build.py` was run, not read.

Skill: `engineering:code-review`. Confidence: high on 1 to 3, medium on how an agent works S8.

**Ship after fixes.**
