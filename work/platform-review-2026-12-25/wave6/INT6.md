# INT6: integration of v4.161

Written 2026-12-26, 10:56 UTC. Nothing is committed or staged. No site build and no `check_run.py --all` was run. Reader keys were blank.

## For the commander

1. **S6 and SU were still at work on R9's findings when I ended.** I last saw them change `site/browser_check.js` at 10:54. What they return later is not in my checks.
2. **The audit section and the CHANGELOG depend on their result.** The audit section says that the filter panel on a phone and the tasks of other products on a product page were open after the cold review, and that the `Review:` line tells what became of them. That line is yours. If S6 changes how a state is counted, check 2,230, 1,645, 262, 323, 31 and 252 again.
3. **`wave6/shots/R9/` holds 123 files, about 36 MB, and R9.md names 15 of them.** I left it alone, because R9 and then the fixers used it. Fourteen more shots appeared outside it after my cleanup, from the fixers. Thin both before the commit. With it the folder is over the 40 files of the brief.
4. **One failed test has no known cause.** See "The loop".

## Items

| # | Result |
|---|---|
| 1 | All follow-ups of V7, TF, P6, DOC, SU and S6 are done or answered below |
| 2 | Banners v4.161. CHANGELOG 4.161 has 68 lines with a byte table, regenerated after P6's last edit |
| 3 | 53 records, 0 problems. 0049 to 0053 read. One false timing in 0051 corrected, no decision touched |
| 4 | The order in the memory note equals the one in `common.md` (13 lines, compared by script). Index true |
| 5 | `fork_sync.py check` ok. `state/` is class `instance`, so `state/cve_history.jsonl` never flows. No new line needed |
| 6 | Audit section `## Wave 6 (v4.161)`, 64 lines, one decision table |
| 7 | Commands parse. No text of today names a file that is gone. No tool is missing in `docs/architecture.md`. 626 links, 16 dead, all known: 8 in four past reports, 6 in old CHANGELOG entries, 2 placeholders in `prompts/entry-template.md` |
| 8 | Nothing changed under `retros/`, `threat-model/`, `.github/` or `.claude/settings.json`. Under `entries/` and `runs/` only the two READMEs changed (DOC). No scratch file |
| 9 | 51 of 51 checks exit 0, table below |

**A fourth patch is not needed.** `deploy-site.yml` lists `state/**`, patch 1 adds `config/**`, and a merge from a `claude/**` branch deploys without a path filter. Each of the three patches passes `git apply --check` alone.

**After R8 I also did:** V7's and S6's sentences in `docs/vulnerability-layer.md`, `docs/pipeline.md` and `docs/architecture.md`, "Published entry" for "Reviewed entry", the new counts (415 events, 324 CVEs). V7's four prompt texts went in too. P6 then replaced them with its own wording at 10:52. Each stands once.

**Code nobody used, removed:** `render_cve_pill` with its test, `TS_RE`, `REGISTRY_SCHEMA_VERSION`, `_LIST_KEYS`, one import in `coverage_lookup.py`.

**`CLAUDE.md`:** its commands parse. I found no false statement.

**Counts, computed again from the store of now without a build:** 2,230 CVEs, 1,645 published, 262 dropped, 323 named, 0 leads, 31 came back, 252 small pages. History: 324 CVEs, 415 events, 15 without a reason. 195 records, 1,351 drop lines, 288 taken, 26 with the CVE only in the reason, 1,037 without one.

## Files I changed

`prompts/cti-run.md` and `prompts/quality-audit.md` (banner), `prompts/CHANGELOG.md`, `docs/vulnerability-layer.md`, `docs/architecture.md`, `docs/pipeline.md`, `docs/routines.md`, `docs/operating.md`, `docs/adr/0051-*.md`, `docs/audits/2026-12-25-platform-review.md`, `.claude/memory/operator-directive-2026-12-26-cve-history-and-advisories.md`, `.claude/memory/site-landing-live-brief.md`, `.claude/memory/design-system.md`, `site/build.py`, `site/test_build.py`, `site/content_model.py`, `site/branding_config.py`, `tools/coverage_lookup.py`.

## Checks, 10:52 to 10:54

| Check | Exit | Last line |
|---|---|---|
| `compose` | 0 | in-sync: .claude/agents/cti-verification.md |
| `state_edit` | 0 | sources/sources.json: canonical |
| `adr` | 0 | 53 records, 0 problems |
| `fork_sync` | 0 | check: ok (upstream, 30378 paths classified) |
| `prompt_commands` | 0 | 7/7 passed |
| `test_adr` | 0 | 12 of 12 passed |
| `test_build_prior_coverage` | 0 | 5/5 passed |
| `test_cadence` | 0 | 6/6 passed |
| `test_check_run` | 0 | 80/80 passed |
| `test_claim` | 0 | 18/18 passed |
| `test_claim_ledger` | 0 | 60/60 passed |
| `test_coverage_lookup` | 0 | 25/25 passed |
| `test_entry_record` | 0 | 34/34 passed |
| `test_fetch_source_extract` | 0 | 77/77 passed |
| `test_fetch_source_msrc` | 0 | 6/6 passed |
| `test_fetch_source_news` | 0 | 16/16 passed |
| `test_fetch_source_oracle` | 0 | 3/3 passed |
| `test_fetch_source_pdf` | 0 | 14/14 passed |
| `test_filled_profile` | 0 | 46/46 passed in 32 s |
| `test_findings_close` | 0 | 11/11 passed |
| `test_findings_digest` | 0 | 5/5 passed |
| `test_fire_review` | 0 | 8/8 passed |
| `test_fold_entries` | 0 | 5/5 passed |
| `test_fork_sync` | 0 | 29/29 passed |
| `test_kev_window_diff` | 0 | 6/6 passed |
| `test_legacy_review` | 0 | 3/3 passed |
| `test_lookup` | 0 | 12/12 passed |
| `test_merge_state` | 0 | 3/3 passed |
| `test_plan_sweep` | 0 | 64/64 passed |
| `test_prompt_commands` | 0 | 7/7 passed |
| `test_prompt_section` | 0 | 5/5 passed |
| `test_publish_run` | 0 | 29/29 passed |
| `test_recall_check` | 0 | 13/13 passed |
| `test_retro` | 0 | 14/14 passed |
| `test_revision_watch` | 0 | 37/37 passed |
| `test_run_record` | 0 | 30/30 passed |
| `test_run_summary` | 0 | 16/16 passed |
| `test_scope_rules` | 0 | 12/12 passed |
| `test_session_usage` | 0 | 9/9 passed |
| `test_source_health` | 0 | 24/24 passed |
| `test_state_edit` | 0 | 13/13 passed |
| `test_sync_products` | 0 | 8/8 passed |
| `test_threat_model` | 0 | 42/42 passed |
| `test_verify_close` | 0 | 7/7 passed |
| `test_vuln` | 0 | 111/111 passed |
| `test_wait_agents` | 0 | 8/8 passed |
| `test_window_review` | 0 | 9/9 passed |
| `test_word_budget` | 0 | 11/11 passed |
| `vuln_check` | 0 | The naming table is valid: 24 products. |
| `site_test_build` | 0 | All tests passed. |
| `site_test_cve_pages` | 0 | 120 of 120 checks passed |

P6 wrote six prompt files at 10:52:19, in the first seconds of this pass. After that I ran `compose_prompts.py --check` (in sync) and `test_prompt_commands.py` (7/7) again. `site/browser_check.js` changed at 10:54:16, near its end.

An earlier pass at 10:45 had two failures. `test_vuln.py` gave 110 of 111, and `test_filled_profile.py` gave 45 of 46, three times with different causes. V7 and S6 were editing the files these suites read. Both pass now.

**The loop.** `tools/test_vuln.py` 30 times: 30 passed, 104 of 104 each. The tool files changed during the loop, and the suite has 111 tests now, so the seven new ones ran only a few times. The single failure V7 saw did not come back, and its cause is not known.

## Screenshots kept, 40 of 202

162 deleted, all untracked. Kept: the before and after pairs of SU, S6 step 2, and for RU1 to RU3 what their top findings cite.

- `RU1/entry-copied.png`
- `RU1/entry-rsa.png`
- `RU1/search-ivanti-credential-theft.png`
- `RU2/filter-390.png`
- `RU2/cves-table-768.png`
- `RU2/entry-details-fold-390.png`
- `RU3/cve-42099-390.png`
- `S6/step2-cve-1440-dark.png`
- `S6/step2-cve-390-light.png`
- `S6/step2-drop-1440-dark.png`
- `S6/step2-drop-390-light.png`
- `S6/step2-index-1440-dark.png`
- `S6/step2-index-390-light.png`
- `S6/step2-indexdrop-1440-dark.png`
- `S6/step2-landing-1440-dark.png`
- `S6/step2-landing-390-light.png`
- `S6/step2-stream-1440-dark.png`
- `S6/step2-stream-390-light.png`
- `S6/step2-entry-1440-dark.png`
- `S6/step2-product-1440-dark.png`
- `SU/before-landing-1440.png`
- `SU/after-landing-1440.png`
- `SU/before-landing-390.png`
- `SU/after-landing-390.png`
- `SU/before-entry-1440.png`
- `SU/after-entry-1440.png`
- `SU/before-entry-390.png`
- `SU/after-entry-390.png`
- `SU/before-cve-1440.png`
- `SU/after-cve-1440.png`
- `SU/before-cve-390.png`
- `SU/after-cve-390.png`
- `SU/before-cves-1440.png`
- `SU/after-cves-1440.png`
- `SU/before-cves-390.png`
- `SU/after-cves-390.png`
- `SU/before-graph-1440.png`
- `SU/after-graph-1440.png`
- `SU/before-graph-390.png`
- `SU/after-graph-390.png`
