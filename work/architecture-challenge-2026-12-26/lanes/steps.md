# The information step ledger

Lane `steps`, Phase 1 of the architecture challenge of 2026-12-26. This file maps. It does not judge.

## How to read it

- **Two fires, read end to end:** `2026-12-24T0355Z-intel` (v4.152) and `2026-12-26T0355Z-intel` (v4.160). The prompt on disk is v4.162, so some rules cited here are newer than the fire that is measured. Such rows say so. Latest audit: `2026-12-20T1406Z-audit` (v4.147).
- **Short names:** `P` = `prompts/cti-run.md`, `Q` = `prompts/quality-audit.md`, `V` = `prompts/verification.md`, `AR` = `.claude/agents/cti-research.md`, `AV` = `.claude/agents/cti-verification.md`, `PS` = `tools/plan_sweep.py`, `CR` = `tools/check_run.py`, `VS` = `tools/vuln_stream.py`, `VH` = `tools/vuln_history.py`. Other files are under `tools/` unless a path is given. `NNNN` = `docs/adr/NNNN`.
- **Numbers** are written "12-24 value / 12-26 value". They are measured from run records, `work/<run-id>/` files and checkpoints. Dollar values are the estimate in `usage.json`, not a bill. The main agent's tokens are not split by phase, so most steps it does alone say "not measured".
- **Evidence** means a test, a replay or a metric. "Test" means that a test file covers the code. I did not run the test suites. "Test only" means that no live use was found in the two fires.
- **Loss** says "recorded" when a file holds what was dropped, and "returns" when a rule can bring it back.

## A. Direction

| # | Step | Phase | Input and output | Who decides | The rule | What is lost | Time and cost | Evidence that it works |
|---|---|---|---|---|---|---|---|---|
| 1 | Operator writes organization profile | Direction | `config/org-profile.yaml` | Operator | `CLAUDE.md` § What this repo is, 0005 | Nothing. Watchlists, attack surface, scope rules, triage scheme and layer products ship empty | Not measured | `test_filled_profile.py` with a filled fixture. Test only for the filled values |
| 2 | Profile composed into the prompts | Direction | Profile to managed blocks at P:11-16, P:118-161, P:385-395, V:13-16 and both agent definitions | Tool by rule (`compose_prompts.py`) | `CLAUDE.md` § Hard rules, 0005 | Nothing | Not measured | `compose-profile.yml` on push, `compose_prompts.py --check` |
| 3 | Scope rules and attack surface | Direction | Profile to marks on slice lines and drop reason `scope:<rule>` | Operator writes, tool marks, agent judges | P:102, `scope_rules.py`, PS:2072, 0029, 0030 | A scoped item is a recorded drop. Critical or exploited high items are protected (CR:7042) | 0 marks on 12-26 | `test_scope_rules.py`, `scope_rules.py replay`. Test only, the profile has no rule |
| 4 | Threat model directs collection | Direction | `threat-model/` and the store to `threat-model.md`, tasks and watched names | Tool ranks (`site/threat_landscape.py`), operator or agent writes records | P:106, P:338, P:634-642, `docs/pipeline.md:1036-1106`, 0034, 0041 | Nothing is excluded by it | 0 tasks on 12-26. Today 0 requirements, 0 scenarios, 1 event | `test_threat_model.py`. The landscape runs live, the question loop is test only |
| 5 | Research missions given to agents | Direction | `prompts/research-missions.md` to each slice | Operator and agent wrote it, tool copies | PS:2140-2156 | Nothing | Not measured | None |

## B. Start of a fire

| # | Step | Phase | Input and output | Who decides | The rule | What is lost | Time and cost | Evidence that it works |
|---|---|---|---|---|---|---|---|---|
| 6 | Window from last good fire | Direction | Run records to window hours | Tool by rule (`cadence.py:82`) | P:63-74, 0035 | Items older than the window without a new fact. The gap itself is caught up | Seconds | `test_cadence.py` |
| 7 | Digests and coverage index built | Processing | `entries/`, `runs/` to `prior_coverage.json`, `prior_coverage_brief.md`, research view | Tool by rule (`build_prior_coverage.py`) | P:288-299, P:76, 0016 | Entries without activity in 14 days leave the brief. The store-wide CVE index still finds them | Start to first research agent, steps 6 to 17: 2.5 / 2.6 min | `test_build_prior_coverage.py`, `test_coverage_lookup.py` |
| 8 | Coverage backlog rows picked up | Collection | `state/coverage_backlog.md` to slices and candidates | Agent by judgment | P:305 | Rows stay until struck. Recorded | 12-26 cleared 9 rows. Tokens not measured | `check_backlog_ids` (CR:4268). Live: it returned MongoDB Ops Manager after a wrong drop |

## C. Collection

| # | Step | Phase | Input and output | Who decides | The rule | What is lost | Time and cost | Evidence that it works |
|---|---|---|---|---|---|---|---|---|
| 9 | KEV additions diffed against coverage | Collection | CISA KEV and the store to `kev-window.txt` | Tool lists, agent disposes | P:309-315, P:110, `kev_window_diff.py:86` | Nothing silent. Every row needs a disposition | 4 rows, 3 uncovered, 0 left open / 0 rows | `test_kev_window_diff.py`, the counter "left open" in the run record |
| 10 | CVE stream picks leads | Collection | Public CVE records to `work/<run>/cve-stream.json`, `state/cve_stream.json` | Tool by two fixed rules (VS:44-45, VS:167) | P:317-323, 0044, 0046 | Over 15 leads are carried over (VS:38). Critical flaws at unknown vendors are no lead. They are counted and named on `/stream/` for 14 days (VS:40) | Not in 12-24. 12-26: 0 leads, 6 critical flaws at 6 unknown vendors | `test_vuln.py`. 30-day replay met 22 of 36 critical and high entries, KEV alone 18, at 9.8 leads a day (`docs/vulnerability-layer.md`). Live: 1 fire, 0 leads |
| 11 | Vendor lists and estate read | Collection | Vendor lists and the profile's products to `state/vuln/` | Tool by rule (`vuln_vendor.py`, `vuln.py update`) | 0045, 0048, 0051 | Not assessable here | Inert, no product configured | `test_vuln.py`. Test only |
| 12 | Rule advisories computed for estate | Collection | Estate matches to `work/<run>/advisories.json` | Tool by the operator's rule (`vuln_rules.py`) | P:325-331, 0047, 0049 | A wait is recorded (`advisory-wait`) | Inert, 0 advisories | `test_vuln.py`, CR:4223. Test only |
| 13 | Computed run between two fires | Collection | CVE records to `state/` on `main` | Tool by rule (VS:686) | 0052, `docs/operator-patches.md` item 3 | Not assessable | Not scheduled today, needs an operator workflow | `test_vuln.py`. Test only |
| 14 | Closed intel drops listed | Collection | `intel/<date>/` to agent S5 | Operator drops, agent reads | P:333, P:399-401, `intel/README.md`, 0007 | Nothing by rule | Never used: `intel/` holds only its README, no run record names an S5 agent | None |
| 15 | Feeds probed by the planner | Collection | 391 source records (257 active) to `probe.json` | Tool by rule (PS:1151, PS:327, PS:610) | P:335-342, 0034 | Failed and stale feeds are named in the slice and the run record. A feed gives at most 60 items (PS:119), a sitemap 400 (PS:124) | 346 / 349 probed: quiet 234 / 288, new 103 / 44, failed 5 / 10. Sweep limit 420 s (PS:371) | `test_plan_sweep.py`, probe states in the run record |
| 16 | Slices cut for four agents | Collection | `probe.json` to `slice.S1` to `S4` | Tool by rule (PS:93, PS:498, PS:910, PS:1103, PS:2105) | P:335-342 | Quiet feeds stay out (222 / 272). 12 items per record. A title an agent saw in 48 h and did not cite becomes a count (11 / 16). General press with no security word goes quiet (88 / 139 headlines). `probe.json` holds the items, and an agent can print them with `plan_sweep.py --items`. A title not shown stays unseen for the next fire | Slice records 147 / 95 | `test_plan_sweep.py`. No live measure of what the cuts hide |
| 17 | Rotation reads unreadable sources | Collection | Failed, stale and unprobed records to the slices, oldest first | Tool by rule (PS:1103) | P:335-342 | A record left out waits for a later fire. Recorded in `plan` | Up to 10 per domain | `test_plan_sweep.py` |
| 18 | Press sweeps, home and neighbours | Collection | Google News to `slice.S4` | Tool lists, agent judges | PS:1668, PS:1576 | Home cap 45 (PS:1534), neighbours 20 (PS:1563). 12-26: 230 headlines over the cap, 0 of them home press. Only the number is kept, not the titles | 45 and 20 / 45 and 16 lines shown | `test_plan_sweep.py` |
| 19 | Threat and supplier name watch | Collection | Names from the threat model to `slice.S3` and `S4` | Tool by rule (PS:1877, PS:1851) | PS:1827-1829, 0034 | 20 lines, 3 per name. The overflow is counted per name | 13 / 8 lines for 10 names | `test_plan_sweep.py` |
| 20 | ENISA EUVD window read | Collection | EUVD to `slice.S1` | Tool lists, agent judges | PS:2109, PS:437 | A line an earlier fire showed is folded into a count | 55 critical, 6 exploited / 16 critical, 0 exploited | `test_plan_sweep.py` |
| 21 | Cited advisories checked for change | Collection | Cited pages to `revisions.json`, `slice.S1`, victim pages to `slice.S4` | Tool detects, agent judges | PS:1200, `revision_watch.py:69` | A page without a snapshot is seeded. The slice does not list it, `revisions.json` does. An unreadable page keeps its old snapshot. Pages of entries quiet for 14 days are not watched unless no patch exists | 341 pages, 26 changed, 2 unreadable / 380 pages, 15 changed, 23 seeded, 13 unreadable | `test_revision_watch.py`, Q:166 reviews `revisions.json` |
| 22 | Research agents sweep four domains | Collection | Slices to `findings.S1` to `S4.yaml` | Agent by judgment | P:354-419, AR:53, AR:63, AR:192, AR:276, 0018 | A borderline item is recorded with a reason. An item below that shows only as a count in the source ledger | Wall 30.5 / 21.3 min. $16.21 / $11.05. 683k / 630k tokens. 577 / 395 tool uses. 29 / 27 items | Audit re-sweeps (step 65). First drops: 4 of 17 critical and high entries since 12-20 were dropped by an earlier fire first (`fire_review.py`) |
| 23 | Search beyond the slice | Collection | `news-search`, web search to findings | Agent by judgment | AR:109, AR:155-158 | Queries are in the discovery trace. Results not followed are not kept | Not measured apart from step 22 | None |
| 24 | Two agents claim one story | Collection | `claimed.tsv` | Agent claims, tool answers (`claim.py`) | P:397, AR:73 | The second agent drops the story. An agent that gives up a story writes `RELEASED` and a reason (`claim.py:337`). The next fire's prior-drop check reads the run notes (`claim.py:179`), not these rows | 93 / 52 rows, 22 / 12 of them released | `test_claim.py` |

## D. Processing

| # | Step | Phase | Input and output | Who decides | The rule | What is lost | Time and cost | Evidence that it works |
|---|---|---|---|---|---|---|---|---|
| 25 | Page read through fetch ladder | Processing | URL to a cached body and `bodies.tsv` | Tool, agent picks the rung | P:38, AR:92-124, 0020, 0038 | Raw bodies stay out of git (0022), so a later check must fetch again. A client-rendered page can leave an empty shell (12-26 retro R1) | Not measured | `test_fetch_source_*.py` (5 files), weekly `source_health.py` |
| 26 | Findings file closed and checked | Processing | `findings.S*.yaml` against cached bodies | Tool by rule (`findings_close.py:239`) | AR:276 | Nothing. A failed quote goes back to the agent | Not measured | `test_findings_close.py` |
| 27 | Findings condensed for main agent | Processing | Findings to the digest | Tool by rule (`findings_digest.py`) | P:429 | Summaries are cut at 600 characters (`findings_digest.py:72`). The full file stays | Not measured | `test_findings_digest.py` |
| 28 | Candidate checked against the store | Processing | Candidate to `dedup.txt` | Tool matches, agent decides new, update or drop | P:442, `coverage_lookup.py:702`, `:756`, `:774`, 0016 | A match without a new fact is a drop | Not measured | `test_coverage_lookup.py`, `test_lookup.py`, CR:1635 |
| 29 | Entity linked in the registry | Processing | Names to `entities/registry.yaml` keys | Agent by judgment, tool checks | P:617-619, P:672-674, `docs/pipeline.md:707-950`, 0011 | A wrong merge is undone by a tombstone. Recorded | Not measured | CR:693, `test_sync_products.py` |

## E. Triage

| # | Step | Phase | Input and output | Who decides | The rule | What is lost | Time and cost | Evidence that it works |
|---|---|---|---|---|---|---|---|---|
| 30 | Candidate checks: source, date, fake | Processing | Findings to candidates | Agent by judgment | P:435-443, V:7-72, 0002 | A failed candidate should become a drop line. 12-26: one unreadable lead (InfoScale) stands in the `Coverage gaps:` line (`runs/2026-12-26/2026-12-26T0355Z-intel.md:1941`) and as a released row in `claimed.tsv`, not in `triage.json`, the backlog or the CVE history | Not measured | CR:3805 for dates, the verifier for the rest |
| 31 | Inclusion gate, PD-11 | Analysis | Candidates to `triage.json` and `borderline-drop:` lines | Agent by judgment | P:86-108, P:444, 0017, 0028 | 17 / 10 drop rows. Recorded with a reopen condition. With a CVE id it returns by step 60. Without one it is only visible for 14 days in the brief (`coverage_lookup.py:154`) | First research end to first verifier pass, steps 26 to 47: 25.0 / 29.8 min | Drops against later facts: 379 CVEs dropped in 161 days, 32 later got an entry, 9 entered KEV (`docs/vulnerability-layer.md`). CR:7042 checks the reasons |
| 32 | Stream lead gets a disposition | Analysis | `cve-stream.json` to entry, update or `stream-drop` | Agent by judgment, tool closes (VS:570, VS:585) | P:447-453, 0046, 0050 | Recorded with reason and note. Returns on a new fact | 0 leads on 12-26 | CR:4201, `test_vuln.py`. Test only so far |
| 33 | Rule advisory skips the triage | Analysis | `advisories.json` to agent S6 | Operator's rule | P:455, P:403-405, `prompts/computed-advisory.md:1-34`, 0049 | Nothing | Inert | CR:4223, `test_vuln.py`. Test only |
| 34 | Rank and priority | Analysis | Candidates to `priority` | Agent by judgment | P:445, P:605-615, 0027 | Nothing | 12-24: 2 high, 7 notable. 12-26: 4 high, 4 notable. 0 critical | Verifier finding F16 (AV:177), monthly review (step 68) |
| 35 | Deep dive selected | Analysis | Candidates to a deep-dive entry | Agent by judgment | P:461-474 | Nothing | None in either fire | None |

## F. Analysis and writing

| # | Step | Phase | Input and output | Who decides | The rule | What is lost | Time and cost | Evidence that it works |
|---|---|---|---|---|---|---|---|---|
| 36 | Deep read of chosen pages | Analysis | Cached bodies to notes | Agent by judgment | P:482-490 | Nothing | In the 25.0 / 29.8 min of step 31 | None of its own, the verifier's truth findings show its misses |
| 37 | Claim table before writing | Analysis | Notes to a claim table with quotes | Agent by judgment | P:492-501 | Facts not chosen stay in the findings file | Not measured | First-pass truth findings per fire since 12-20: 3, 2, 11, 29, 43, 23, 18 |
| 38 | Entry written | Analysis | Claim table to `entries/<date>/<slug>.md` | Agent by judgment | P:503-561, 0008, 0043 | The word budget cuts facts. Not recorded | 9 / 8 new entries | CR:7243 (budget), `test_word_budget.py`, verifier |
| 39 | Existing entry updated | Analysis | New fact to `updates[]` and a section | Agent writes, tool records (`entry_record.py`) | P:563-593, 0016, 0042 | Old wording stays in git. An update without a change line does not return to the feed (1 of 6 since 12-20) | 9 / 8 records (1 internal) | `test_entry_record.py`, gate |
| 40 | Admiralty rating given | Analysis | Sources to `classification` | Agent by judgment | P:183-193, 0010 | Nothing | Not measured | CR:4732 checks form. Agreement between raters not measured |
| 41 | ATT&CK techniques mapped | Analysis | Behaviour to `techniques[]` | Agent by judgment, tool checks ids | P:626, 0009 | Nothing | Not measured | CR:4576 checks ids and presence. Correctness: verifier only |
| 42 | Do-now actions chosen | Analysis | Mechanics to `actions[]` | Agent by judgment | P:595-603 | Generic advice is left out. Not recorded | Not measured | CR:4022 |
| 43 | Indicators kept out | Analysis | Entry text | Agent, then tool | P:55, 0001 | Hashes, addresses and names an attacker chose. By design, the source link stays | Not measured | CR:2114, `test_check_run.py` |
| 44 | Entry linked to threat model | Analysis | Entry to `requirements`, new events | Agent by judgment | P:634-642, 0034 | Nothing | 12-26 added 1 event | CR:647, `test_threat_model.py` |
| 45 | State files updated | Processing | Entries to `cves_seen.json`, `sources.json`, backlog, stream | Agent through tools (`state_edit.py`, `vuln.py stream-close`) | P:668-699 | Recorded in git | 12-26 main agent's last state write 04:41:05 | `test_state_edit.py`, `state_edit.py check` |
| 46 | Source kept, promoted or demoted | Feedback | Yield to `sources/sources.json` status | Tool counts, agent decides | P:691 | A demoted source is not swept. The record stays, 15 today | Not measured | `test_state_edit.py` for the edit. The effect on coverage: none |
| 47 | Run record written | Dissemination | Telemetry to `runs/<date>/<run-id>.md` | Tool fills facts, agent writes notes | P:644-648, P:710-742, `run_record.py:370` | Notes are cut to decisions | Not measured | `test_run_record.py`, gate |

## G. Verification

| # | Step | Phase | Input and output | Who decides | The rule | What is lost | Time and cost | Evidence that it works |
|---|---|---|---|---|---|---|---|---|
| 48 | Mechanical gate | Analysis | Entries, record, state to PASS or FAIL | Tool by rule | P:746-757, 0013 | Nothing. A failure blocks the commit | First run 04:51:03 / 04:42:20. 14 runs on 12-26, 12-24 not measured | `test_check_run.py` |
| 49 | Restating sheet read once | Analysis | `claim_ledger.py --sheet` to fixes | Agent by judgment | P:784, 0032 (trial of five fires) | Nothing | 1 trial fire so far | `fire_review.py`: 7.7% defects in restating fields against 6.8% in others, 1 fire |
| 50 | Scope cut for each pass | Analysis | Entries and earlier verdicts to a claim ledger and shards | Tool by rule (`claim_ledger.py:2006`) | P:773-780, 0024 | Claims settled by earlier passes are left out of post-fix passes | 235 to 265 claims in a full pass, about 1 shard per 40 claims | `test_claim_ledger.py`, `docs/measurements/2026-12-17-verifier-scope-yield.md` |
| 51 | Cold verifier reads claims | Analysis | Entries, cached bodies to findings F1 to F16 | Agent by judgment | P:761-853, AV:130-197, 0025, 0033 | Low-confidence findings are advisory (P:806). The iteration record holds them | Passes 20.4 / 49.1 min. $21.57 / $36.42. 3.13M / 5.31M tokens. 19 / 34 shards. 4 / 8 iterations | `fire_review.py`: first pass finds 14.4% defects in restating fields and 8.9% in other claims (since 12-20). A confirmation pass finds 0.6% in claims with two ok reads |
| 52 | Findings remediated | Analysis | Findings to edited entries | Agent by judgment | P:826-837 | A clause that cannot be shown is cut. The iteration record keeps it | Fix rounds about 20 / 36 min | 40 of 41 post-verifier fixes held (`docs/measurements/2026-12-02-post-verifier-fixes.md`) |
| 53 | Entry dropped by verification | Analysis | Finding to `git rm` and a drop line | Agent by judgment | P:837 | Recorded as `borderline-drop:` | 0 / 1 entry | CR:4268 for left-over backlog rows, `test_check_run.py` |

## H. Dissemination

| # | Step | Phase | Input and output | Who decides | The rule | What is lost | Time and cost | Evidence that it works |
|---|---|---|---|---|---|---|---|---|
| 54 | Fire closed, committed and pushed | Dissemination | Working tree to feature branch | Tool by rule (`publish_run.py:113`, `:516`, key check `:286`) | P:857-903, 0003 | Raw bodies and caches stay local | 12-26: record completed 06:14:55, commit 06:17:15 | `test_publish_run.py` |
| 55 | Branch merged into main | Dissemination | Branch to `main` | Tool by rule (`auto-merge-claude.yml`, `merge_state.py`) | `CLAUDE.md` § Branching, 0003 | Nothing. A conflict outside the known files stops loudly | In step 57 | `test_merge_state.py`, step 57 |
| 56 | Site built and deployed | Dissemination | Store to static pages | Tool by rule (`site/build.py`, `deploy-site.yml`) | `docs/pipeline.md:1459-1583`, 0006 | A push that changes only `config/`, `attack/`, `tools/` or `threat-model/` does not deploy (`docs/architecture.md:334`) | In step 57 | `site/test_build.py` |
| 57 | Publication confirmed live | Dissemination | `main` and `briefbook.json` to publish status | Tool by rule (`publish_run.py:650`) | P:907-915 | Nothing. A miss is recorded as `main-only` or `pending` | Live 05:41:07 / 06:21:34, about 6 to 7 min after completion | Status in each run record. 12-25 ended `main-only` |
| 58 | Landing brief filters by time | Dissemination | Entries to the 24 h view | Tool by rule (`site/reader_view.py:191`, `site/build.py:4159`) | `docs/pipeline.md:1459-1583`, 0006, 0042 | An entry leaves the default view after 24 h. It stays in the longer windows and the archive | Not measured | `site/test_build.py` |
| 59 | Feeds, data files and exports | Dissemination | Entries to RSS, `data/*.json`, `cves.csv`, STIX, MISP, `/stream/`, CVE pages | Tool by rule | `site/build.py:224`, `:5428`, `:5845`, `:5916`, `:10900`, `site/stix_model.py:542`, `site/misp_model.py`, `site/cve_stream.py:35` | Feed caps: 14 days, 50 items. Windows: alerts 7 days, actions 14, hunts 30, changes and briefbook 35, stream page 7 | Not measured | `site/test_build.py`, `site/test_cve_pages.py` for form. Use by any reader: not measured in the repo (`docs/analytics.md` describes page analytics) |
| 60 | Store queried by an agent | Dissemination | CVE, name or words to guidance lines | Tool by rule (`lookup.py`) | 0040 | A miss is no all-clear, and the tool says so | Median 380 tokens an entry (0040) | `test_lookup.py` |
| 61 | Push notification to the operator | Dissemination | A critical finding or a broken pipeline to the phone | Agent by judgment | `CLAUDE.md` § Operator notification policy, 0014, one mention at P:607 | No run record, retrospective or intel prompt step names a sent or withheld message | Not measured | None |

## I. Feedback

| # | Step | Phase | Input and output | Who decides | The rule | What is lost | Time and cost | Evidence that it works |
|---|---|---|---|---|---|---|---|---|
| 62 | Dropped CVE returns on a new fact | Feedback | `state/cve_history.jsonl` (331 CVEs) to a lead | Tool by rule (VH:100, VH:114, VH:303, VH:347) | `docs/vulnerability-layer.md`, 0050 | Drops without a CVE id have no such trigger | Arrived with v4.161, after both fires | `test_vuln.py`, the backfill in step 31. Live: none yet |
| 63 | Fire answers its retrospective | Feedback | The fire to `retros/<date>/<run-id>.md` | Agent by judgment, audit decides (`retro.py dispose`) | P:869, Q:164, 0023 | Nothing. Each suggestion gets a disposition | Not measured | CR:5086, `test_retro.py`. 12-26 R2 led to CR:4268 |
| 64 | Audit re-verifies the week's truth | Feedback | Entries of the week to corrections | Agent by judgment, tool sets scope | Q:101-127, 0012, 0021, 0037 | Settled claims are skipped except a 10% sample | Audit 12-20: $202.29, 4020 calls. Truth passes $55.35. 89 entries: 40 clean, 9 factual error, 40 imprecision | The defect counts themselves, `claim_ledger.py --settled-rate` |
| 65 | Audit sweeps for missed stories | Feedback | The week's sources to new entries | Agent by judgment | Q:129-141 | A miss below the bar is counted as borderline | $14.39. 29 items, 20 borderline. 2 entries recovered | The recovered entries |
| 66 | Outside yardstick for misses | Feedback | NCSC-NL and CERT-EU advisories to open rows | Tool lists, agent decides (`recall_check.py`) | Q:160, 0040 | Incidents and campaigns are outside it | Arrived with v4.158, after the last audit | `test_recall_check.py`. First check: 9 of 9 covered, 1 rated lower (0040) |
| 67 | Systemic review of the fires | Feedback | Run records, `fire_review.py`, revisions, stream review to fixes | Agent by judgment | Q:143-178, Q:191-205 | Advisory verifier findings that no fix took up are not collected as a list | Audit main agent $81.42, 1156 calls for all its steps | `test_fire_review.py`, `test_window_review.py` |
| 68 | Priority calibrated each month | Feedback | Priority mix and F16 findings to a verdict | Agent by judgment | Q:180-187, alarm Q:161 | Nothing. Section in the audit report | Not measured. Last found in the audit of 2026-12-06 | `window_review.py` prints the mix. Effect of a calibration: none measured |
| 69 | Threat model reviewed and pinned | Feedback | Store and records to `state/threat_model.json` | Tool proposes, agent and operator confirm | Q:170-174, 0034 | Nothing | Never ran: the state file does not exist | `test_threat_model.py`. Test only |
| 70 | Old entries audited in turn | Feedback | High and critical entries no audit has read | Tool queues (`legacy_review.py`), agent reads | Q:102, 0026 | Labelled entries (573 rows in `state/legacy_review.json`) are shown as unreviewed | Not measured apart from step 64 | `test_legacy_review.py` |
| 71 | Duplicate entries folded | Feedback | Two entries to one survivor | Agent decides, tool folds (`fold_entries.py`) | Q:162, 0016 | The duplicate file is removed. The survivor's record names it | Not measured | `test_fold_entries.py` |
| 72 | Source health swept | Feedback | Source recipes to `state/source_health.json` | Tool by rule | P:701-708, `.github/workflows/source-health.yml:28` | Nothing | 12-26 fire's sweep ended 04:36:06 | `test_source_health.py`, probe states |
| 73 | Usage and cost recorded | Feedback | Transcripts to `usage.json` and `/ops/` | Tool by rule (`publish_run.py:136`) | P:710-742 | Tokens are not split by phase for the main agent | Total $50.84 / $60.75 | `test_session_usage.py`. An estimate, not checked against a bill |
| 74 | Memory carried to next session | Feedback | Session to `.claude/memory/` | Agent by judgment | `CLAUDE.md` § Hard rules, 0004 | What is not committed is lost without a trace | Not measured | None |
| 75 | Platform review by the operator | Feedback | The whole platform to changes | Operator starts, agent decides | `prompts/platform-review.md`, `docs/architecture.md:103` | Not assessed here | Not scheduled. Last report `docs/audits/2026-12-25-platform-review.md` | None for the review as a step |

## Mark 1: No evidence

Evidence "none" in the table:

- 5 Research missions given to agents
- 14 Closed intel drops listed (never used)
- 23 Search beyond the slice
- 35 Deep dive selected
- 36 Deep read of chosen pages (none of its own)
- 46 Source lifecycle (its effect on coverage)
- 61 Push notification
- 68 Priority calibration (its effect)
- 74 Memory carried to the next session
- 75 Platform review as a step

Tests or fixtures only, never seen live: 3 scope rules, 4 the threat model's question loop, 11 vendor lists, 12 and 33 rule advisories, 13 the run between fires, 32 leads (1 fire, 0 leads), 62 return of a dropped CVE, 69 threat model review.

Form is tested, correctness or use is not measured: 16 what the slice cuts hide, 40 Admiralty agreement, 59 use of feeds, STIX and MISP.

## Mark 2: Silent loss

Lost without a record:

- 18 Press headlines over the cap. 230 on 12-26, only the number is kept.
- 21 A change on a page before its first snapshot. 23 pages were seeded on 12-26.
- 22 Items an agent read and left out below the borderline mark. The source ledger holds counts, not titles.
- 38 Facts cut for the word budget.
- 74 Memory that is not committed.

Lost with a record nobody reads (I found no prompt step or tool that reads it for this purpose):

- 10 Critical flaws at unknown vendors, on `/stream/` for 14 days. 6 on 12-26. No step gives them a disposition. The audit judges "the holes it names" as load (Q:178).
- 16 Headlines of quiet press feeds and titles triaged in 48 h. `probe.json` holds them. An agent sees them only when it asks with `--items`.
- 24 Stories an agent released, with the reason. 22 on 12-24, 12 on 12-26.
- 30 InfoScale lead of 12-26, in the `Coverage gaps:` line and `claimed.tsv` only.
- 31 Drops without a CVE id, after 14 days. One line can hold many items: `runs/2026-12-24/2026-12-24T0355Z-intel.md:1723` names eight.
- 51 Low-confidence verifier findings that were not applied.
- 61 A notification sent or withheld leaves no record at all.

## Mark 3: Done twice

| What | First | Second |
|---|---|---|
| KEV additions read | `kev_window_diff.py`, P:309 | CVE stream, VS:341 (field `also_kev_window`), P:317 |
| Critical CVEs of the window listed | EUVD window, PS:2109 | CVE stream, VS:167 |
| Duplicate check | `coverage_lookup.py:702` and `claim.py:179` | CR:1635, CR:6446 |
| Quote against the cached page | `findings_close.py:239`, P:499 | CR:2942, then the verifier, AV:130-197 |
| CVE, version and date against the page | CR:3219, CR:3512, CR:3651, CR:3805 | Verifier, AV:130-197 |
| Relevance judged | Main agent, P:444 | Verifier, AV:175, and the audit, Q:129 |
| Priority judged | Main agent, P:445 | Verifier, AV:177, and the audit, Q:180 |
| Entry truth verified | Verifier loop, P:761 | Audit truth passes, Q:106 |
| Cited page read again for changes | Revision watch, PS:1200 | Update step, P:567, and the audit, Q:166 |
| Drop recorded | `triage.json` and `borderline-drop:` lines, P:444, P:457 | `cve_stream.json`, VS:570, and `cve_history.jsonl`, VH:303 |
| Home-region incident press searched | Planner, PS:1668 | Agent with `news-search`, AR:109, AR:155 |
| Source health swept | Fire, P:701 | Weekly workflow, `.github/workflows/source-health.yml:28` |
| Indicators kept out | Composer, P:55 | CR:2114 |
| Drops judged again | Next fire's brief, `coverage_lookup.py:154` | Audit re-sweeps, Q:129 |
| Fire workflow reviewed | Audit item 16, Q:168 | Platform review, `prompts/platform-review.md:62` |

## Where the two fires spent the most (12-24 / 12-26)

Total $50.84 in 99 min / $60.75 in 139 min. 1149 / 1427 calls.

1. Verifier passes (51): $21.57 / $36.42, 42% / 60% of the cost. 3.13M / 5.31M tokens. 20.4 / 49.1 min.
2. Research agents (22): $16.21 / $11.05, 32% / 18%. 683k / 630k tokens. 30.5 / 21.3 min.
3. Main agent, all steps: $13.06 / $13.28, 26% / 22%. 48.3M / 46.8M cache reads. 4 compactions in each fire.
4. Fix rounds between passes (52): about 20 / 36 min. Cost sits in the main agent.
5. Triage, writing, state and first gate (26 to 48): 25.0 / 29.8 min. Cost sits in the main agent.
6. Three full passes on 12-26 (first, two confirmations): $22.71. The two confirmations found 2 and 1 truth defects.
7. Largest single re-read of the main agent: `prompts/cti-run.md`, about 2.0M tokens on 12-26, then `findings.iter1.txt`, 1.07M.
8. For scale: audit of 12-20, $202.29 (main $81.42, truth $55.35, verifier $51.13, re-sweeps $14.39).
