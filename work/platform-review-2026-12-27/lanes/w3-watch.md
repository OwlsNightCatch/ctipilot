# Lane w3-watch: the attack surface replaces the watchlist (D24)

## State

Done, except one command that the sandbox refuses: `python3 tools/compose_prompts.py --write` cannot write `.claude/agents/cti-research.md` and `.claude/agents/cti-verification.md` ("Operation not permitted"). Until the commander runs it, `--check` reports drift on these two and their composed blocks still say "watchlist" (3 lines). I did not edit the blocks by hand. An in-memory compose of all four targets leaves no "watchlist" in any of them.

## What each reader did, and what does it now

| Reader | With the watchlist | With the attack surface |
|---|---|---|
| `config/org-profile.yaml` | `products`, `suppliers`, `interests` | `components`, `suppliers`, `services`. `exposure`, `criticality`, `notes`, `relationship` were already there with the same values, so no field was added |
| `tools/compose_prompts.py` | two forms, an error when both were filled | one form. `fold_old_watchlist` reads an old section, never an error, one warning |
| Prompt blocks (four targets) | product table, supplier table, interests | the two tables under the name attack surface, no interests line |
| `prompts/cti-run.md`, `cti-research`, `research-missions.md` | S1 sweeps products, S4 suppliers | the same duty and bounds. `surface_duty`, `surface_sweep`, `surface_match` |
| `cti-verification` | flags F11 and F16 | the same, on `surface_hit`. Services count as names too |
| `tools/plan_sweep.py`, `tools/threat_model.py` | text of the supplier watch and of the `ORG-` tasks | the same tasks, already computed from the attack surface |
| `tools/findings_digest.py`, `tools/findings_close.py` | print the sweep and the match | the same under the new keys |
| `tools/scope_rules.py`, `tools/vuln.py` | fell back to the old lists | read the surface, an old section already folded in |
| Entry frontmatter | `watchlist_hit`, tag `watchlist` | `surface_hit`, tag `attack-surface`. 1,319 entries carry the old key, all `false`. No entry carries the old tag. None was edited |
| `site/content_model.py`, `site/build.py` | badge "watchlist" | `surface_hit(entry)` reads both keys, one label "attack surface". The key in `briefbook.json` and `timeline.json` is `surface_hit` |
| `/threat-model/` and `threat-model.json` | fact "Interests" | gone with the key. Standing questions stand on the same page as `PIR-` records |
| Run record | `Watchlist:` line | `Attack surface: components checked=N, hits=N; suppliers checked=M, hits=M` |

## Behavior that differs

- Both sections filled was an error. Now the attack surface wins by name and the rest is added.
- An old section with a wrong value was an error. Now the row is left out and counted in the warning.
- Old `interests` reach no prompt any more. The warning says so.
- Old rows have no review date, so the run summary calls the surface not reviewed.

## Count of lines that name it: 278 before, 148 after

| File | Before | After |
|---|---|---|
| `.claude/agents/cti-research.md` | 13 | 2 |
| `.claude/agents/cti-verification.md` | 2 | 1 |
| `.claude/memory/customization-framework.md` | 2 | 0 |
| `.claude/memory/operator-directive-2026-12-04-legacy-and-watchlist.md` | 4 | 3 |
| `.claude/memory/site-analyst-surfaces-2026-12-06.md` | 3 | 2 |
| `.github/workflows/compose-profile.yml` | 1 | 0 |
| `README.md` | 3 | 1 |
| `config/branding.yaml` | 1 | 0 |
| `config/org-profile.yaml` | 9 | 0 |
| `docs/adr/0075-the-attack-surface-replaces-the-watchlist.md` | 0 | 6 |
| `docs/adr/README.md` | 0 | 1 |
| `docs/architecture.md` | 4 | 0 |
| `docs/customization.md` | 6 | 1 |
| `docs/operating.md` | 1 | 0 |
| `docs/pipeline.md` | 2 | 1 |
| `docs/private-deployment.md` | 1 | 0 |
| `prompts/cti-run.md` | 19 | 0 |
| `prompts/entry-template.md` | 2 | 0 |
| `prompts/platform-review.md` | 2 | 1 |
| `prompts/research-missions.md` | 2 | 0 |
| `site/assets/css/styles.css` | 7 | 6 |
| `site/build.py` | 17 | 10 |
| `site/content_model.py` | 1 | 2 |
| `site/data_keys.json` | 2 | 0 |
| `site/taxonomy.yaml` | 3 | 0 |
| `site/test_build.py` | 12 | 9 |
| `sources/sources.json` | 1 | 0 |
| `tools/compose_prompts.py` | 54 | 17 |
| `tools/fetch_source.py` | 1 | 0 |
| `tools/findings_close.py` | 2 | 0 |
| `tools/findings_digest.py` | 5 | 0 |
| `tools/fixtures/filled-profile.yaml` | 1 | 0 |
| `tools/plan_sweep.py` | 2 | 1 |
| `tools/scope_rules.py` | 2 | 0 |
| `tools/test_filled_profile.py` | 6 | 5 |
| `tools/test_fork_sync.py` | 3 | 1 |
| `tools/test_scope_rules.py` | 1 | 2 |
| `tools/test_threat_model.py` | 2 | 0 |
| `tools/threat_model.py` | 2 | 0 |
| `tools/vuln.py` | 1 | 0 |

Unchanged, beside the old reports under `docs/audits/`: `.claude/memory/MEMORY.md` 2, `.claude/memory/legacy-corpus.md` 1, `.claude/memory/operator-directive-2026-12-25-threat-model.md` 1, `.claude/memory/operator-directive-2026-12-27-stream-scope-site.md` 1, `docs/adr/0026-legacy-entries-stay-labelled.md` 1, `docs/adr/0030-attack-surface-from-configuration-only.md` 1, `docs/adr/0054-a-guess-about-the-estate-never-decides-the-drop-of-an.md` 1, `prompts/CHANGELOG.md` 27, `site/README.md` 3, `site/assets/js/app.js` 17, `site/assets/js/brief.js` 4, `state/cves/2026/2026-12-23.jsonl` 1.

## The reader's own watch list on the site (not touched, for the site wave)

`site/assets/js/app.js` (17 lines), `site/assets/js/brief.js` (4), `site/assets/css/styles.css` (`.watch-list*`, 6), `site/build.py` (the filter chip near 4312, `entry_watch_keys` near 9361, the panel near 11678, the comment near 12979), `site/test_build.py` (674 to 694, 1597), `site/README.md` (51, 64, 211), `/entities/?watch=`, `only=watched`.

## Checks

Keys blanked, all exit 0: composer selftest, `test_filled_profile` 52/52, `test_fork_sync` 29/29, `test_plan_sweep` 64/64, `test_findings_close` 13/13, `test_findings_digest` 5/5, `test_threat_model` 44/44, `test_scope_rules` 12/12, `test_prompt_commands` 8/8, `test_vuln` 126/126, `test_merge_state` 15/15, `test_run_summary` 17/17, `site/test_build.py`, `adr.py check` 75 records. `check_run.py --all --fast` exit 0, its two warnings are the skipped test suites.

During `test_filled_profile.py` the sandbox blocked a request to www.google.com. I did not look for the suite that sends it.
