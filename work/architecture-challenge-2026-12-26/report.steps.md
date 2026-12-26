Full ledger with input, output and full rule references: `work/architecture-challenge-2026-12-26/lanes/steps.md`. Marks: E no evidence, e tested but never seen live or correctness unmeasured, L lost without a record, l lost with a record nobody reads, 2 done by two components.

| # | Step | Cycle | Who decides | Rule | Lost | Cost (12-24 / 12-26) | Evidence | Mark |
|---|---|---|---|---|---|---|---|---|
| 1 | Operator writes organization profile | Direction | operator | CLAUDE.md § What this repo is, 0005 | nothing | n.m. | test only, test_filled_profile.py |  |
| 2 | Profile composed into the prompts | Direction | tool | CLAUDE.md § Hard rules, 0005 | nothing | n.m. | test, compose_prompts.py --check |  |
| 3 | Scope rules and attack surface | Direction | operator + agent + tool | P:102, 0029 | recorded, returns, scoped items as drops | n.m. / 0 marks | test only, never live | e |
| 4 | Threat model directs collection | Direction | tool + agent + operator | P:106, 0034 | nothing, it excludes nothing | n.m. / 0 tasks | test, question loop never live | e |
| 5 | Research missions given to agents | Direction | operator + agent + tool | PS:2140 | nothing | n.m. | none | E |
| 6 | Window from last good fire | Direction | tool | P:63, 0035 | unrecorded, older items without a new fact | seconds | test, test_cadence.py |  |
| 7 | Digests and coverage index built | Processing | tool | P:288, 0016 | recorded, returns, quiet entries leave brief | 2.5 / 2.6 min (steps 6-17) | test, test_build_prior_coverage.py |  |
| 8 | Coverage backlog rows picked up | Collection | agent | P:305 | recorded, returns, rows stay until struck | n.m. / 9 rows cleared | test, check_backlog_ids, seen live |  |
| 9 | KEV additions diffed against coverage | Collection | tool + agent | P:309 | nothing, every row needs disposition | 4 rows / 0 rows | test, test_kev_window_diff.py | 2 |
| 10 | CVE stream picks leads | Collection | tool | P:317, 0044 | recorded, unread, unknown-vendor criticals and overflow | n.m. / 0 leads | replay, met 22 of 36 | l 2 |
| 11 | Vendor lists and estate read | Collection | tool | vuln.py update, 0045 | nothing, not assessable while inert | n.m. | test only, never live | e |
| 12 | Rule advisories computed for estate | Collection | tool + operator | P:325, 0049 | recorded, a wait | n.m. / 0, inert | test only, never live | e |
| 13 | Computed run between two fires | Collection | tool | VS:686, 0052 | nothing, not assessable | n.m. | test only, never live | e |
| 14 | Closed intel drops listed | Collection | operator + agent | P:333, 0007 | nothing | n.m. | none | E |
| 15 | Feeds probed by the planner | Collection | tool | P:335, 0034 | recorded, failed feeds, item caps | 346 / 349 probed | test, test_plan_sweep.py |  |
| 16 | Slices cut for four agents | Collection | tool | P:335 | recorded, unread, quiet and capped titles | 147 / 95 slice records | test, cut losses unmeasured | e l |
| 17 | Rotation reads unreadable sources | Collection | tool | P:335 | recorded, returns, left-out records wait | up to 10 per domain | test, test_plan_sweep.py |  |
| 18 | Press sweeps, home and neighbours | Collection | tool + agent | PS:1668 | unrecorded, headlines over cap, count only | 45+20 / 45+16 lines | test, test_plan_sweep.py | L 2 |
| 19 | Threat and supplier name watch | Collection | tool | PS:1827, 0034 | recorded, overflow counted per name | 13 / 8 lines | test, test_plan_sweep.py |  |
| 20 | ENISA EUVD window read | Collection | tool + agent | PS:2109 | recorded, repeats folded to a count | 55 / 16 critical | test, test_plan_sweep.py | 2 |
| 21 | Cited advisories checked for change | Collection | tool + agent | PS:1200 | unrecorded, changes before first snapshot | 26 / 15 changed pages | test, test_revision_watch.py | L 2 |
| 22 | Research agents sweep four domains | Collection | agent | P:354, 0018 | unrecorded, below-borderline items, counts only | $16.21 / $11.05 | metric, audit re-sweeps, first drops | L |
| 23 | Search beyond the slice | Collection | agent | AR:109 | unrecorded, results not followed | n.m. | none | E 2 |
| 24 | Two agents claim one story | Collection | agent + tool | P:397 | recorded, unread, released stories | 93 / 52 rows | test, test_claim.py | l 2 |
| 25 | Page read through fetch ladder | Processing | tool + agent | P:38, 0020 | recorded, raw bodies stay out of git | n.m. | test, test_fetch_source_*.py |  |
| 26 | Findings file closed and checked | Processing | tool | AR:276 | nothing, failed quotes go back | n.m. | test, test_findings_close.py | 2 |
| 27 | Findings condensed for main agent | Processing | tool | P:429 | recorded, summaries cut, full file stays | n.m. | test, test_findings_digest.py |  |
| 28 | Candidate checked against the store | Processing | tool + agent | P:442, 0016 | recorded, matches without new fact dropped | n.m. | test, test_coverage_lookup.py | 2 |
| 29 | Entity linked in the registry | Processing | agent + tool | P:617, 0011 | recorded, wrong merges undone by tombstone | n.m. | test, CR:693, test_sync_products.py |  |
| 30 | Candidate checks: source, date, fake | Processing | agent | P:435, 0002 | recorded, unread, failed InfoScale lead | n.m. | test, CR:3805 dates, verifier | l |
| 31 | Inclusion gate, PD-11 | Analysis | agent | P:444, 0017 | recorded, unread, non-CVE drops after 14 days | 25.0 / 29.8 min (steps 26-47) | metric, drops against later facts | l 2 |
| 32 | Stream lead gets a disposition | Analysis | agent + tool | P:447, 0046 | recorded, returns, reason and note | n.m. / 0 leads | test only, never live | e 2 |
| 33 | Rule advisory skips the triage | Analysis | operator | P:455, 0049 | nothing | inert | test only, never live | e |
| 34 | Rank and priority | Analysis | agent | P:445, 0027 | nothing | 2H 7N / 4H 4N | metric, F16, monthly review | 2 |
| 35 | Deep dive selected | Analysis | agent | P:461 | nothing | none / none | none | E |
| 36 | Deep read of chosen pages | Analysis | agent | P:482 | nothing | in step 31 time | none | E |
| 37 | Claim table before writing | Analysis | agent | P:492 | recorded, unchosen facts stay in findings | n.m. | metric, first-pass truth findings |  |
| 38 | Entry written | Analysis | agent | P:503, 0008 | unrecorded, facts cut for word budget | 9 / 8 entries | test, test_word_budget.py | L |
| 39 | Existing entry updated | Analysis | agent + tool | P:563, 0016 | recorded, old wording stays in git | 9 / 8 records | test, test_entry_record.py | 2 |
| 40 | Admiralty rating given | Analysis | agent | P:183, 0010 | nothing | n.m. | test, form only, CR:4732 | e |
| 41 | ATT&CK techniques mapped | Analysis | agent + tool | P:626, 0009 | nothing | n.m. | test, CR:4576, correctness verifier only |  |
| 42 | Do-now actions chosen | Analysis | agent | P:595 | unrecorded, generic advice left out | n.m. | test, CR:4022 |  |
| 43 | Indicators kept out | Analysis | agent + tool | P:55, 0001 | nothing, indicators excluded by design | n.m. | test, test_check_run.py | 2 |
| 44 | Entry linked to threat model | Analysis | agent | P:634, 0034 | nothing | n.m. / 1 event | test, test_threat_model.py |  |
| 45 | State files updated | Processing | agent + tool | P:668 | recorded, in git | n.m. | test, test_state_edit.py |  |
| 46 | Source kept, promoted or demoted | Feedback | tool + agent | P:691 | recorded, demoted source not swept | n.m. | none for coverage effect | E |
| 47 | Run record written | Dissemination | tool + agent | P:644 | recorded, notes cut to decisions | n.m. | test, test_run_record.py |  |
| 48 | Mechanical gate | Analysis | tool | P:746, 0013 | nothing, failure blocks commit | n.m. / 14 runs | test, test_check_run.py | 2 |
| 49 | Restating sheet read once | Analysis | agent | P:784, 0032 | nothing | 1 trial fire | metric, fire_review.py, 1 fire |  |
| 50 | Scope cut for each pass | Analysis | tool | P:773, 0024 | recorded, settled claims skip later passes | 235 to 265 claims per pass | test, test_claim_ledger.py, measurement |  |
| 51 | Cold verifier reads claims | Analysis | agent | P:761, 0025 | recorded, unread, low-confidence findings | $21.57 / $36.42 | metric, fire_review.py defect rates | l 2 |
| 52 | Findings remediated | Analysis | agent | P:826 | recorded, unshown clauses cut | 20 / 36 min | metric, 40 of 41 fixes held |  |
| 53 | Entry dropped by verification | Analysis | agent | P:837 | recorded, drop line | 0 / 1 entry | test, CR:4268 |  |
| 54 | Fire closed, committed and pushed | Dissemination | tool | P:857, 0003 | recorded, raw bodies stay local | n.m. | test, test_publish_run.py |  |
| 55 | Branch merged into main | Dissemination | tool | CLAUDE.md § Branching, 0003 | nothing, unknown conflicts stop loudly | in step 57 | test, test_merge_state.py |  |
| 56 | Site built and deployed | Dissemination | tool | docs/pipeline.md:1459, 0006 | unrecorded, some path-only pushes skip deploy | in step 57 | test, site/test_build.py |  |
| 57 | Publication confirmed live | Dissemination | tool | P:907 | recorded, a miss | about 6 to 7 min | metric, run record publish status |  |
| 58 | Landing brief filters by time | Dissemination | tool | site/reader_view.py:191, 0006 | nothing, older entries leave default view | n.m. | test, site/test_build.py |  |
| 59 | Feeds, data files and exports | Dissemination | tool | site/build.py:224 | recorded, capped windows, archive keeps all | n.m. | test, form only, use unmeasured | e |
| 60 | Store queried by an agent | Dissemination | tool | lookup.py, 0040 | nothing, miss stated as no all-clear | median 380 tokens an entry | test, test_lookup.py |  |
| 61 | Push notification to the operator | Dissemination | agent | CLAUDE.md § Operator notification policy, 0014 | unrecorded, sent or withheld message | n.m. | none | E l |
| 62 | Dropped CVE returns on a new fact | Feedback | tool | VH:100, 0050 | nothing, non-CVE drops have no trigger | n.m. | test only, never live | e 2 |
| 63 | Fire answers its retrospective | Feedback | agent | P:869, 0023 | nothing, each suggestion disposed | n.m. | test, test_retro.py |  |
| 64 | Audit re-verifies the week's truth | Feedback | agent + tool | Q:101, 0012 | recorded, settled claims skipped, 10% sampled | $55.35 truth passes | metric, defect counts, --settled-rate | 2 |
| 65 | Audit sweeps for missed stories | Feedback | agent | Q:129 | recorded, below-bar misses as borderline | $14.39 | metric, 2 entries recovered | 2 |
| 66 | Outside yardstick for misses | Feedback | tool + agent | Q:160, 0040 | unrecorded, incidents and campaigns outside it | n.m. | test, test_recall_check.py, 9 of 9 |  |
| 67 | Systemic review of the fires | Feedback | agent | Q:143 | unrecorded, unfixed advisory findings not listed | $81.42 audit main agent | test, test_fire_review.py | 2 |
| 68 | Priority calibrated each month | Feedback | agent | Q:180 | nothing | n.m. | none for calibration effect | E 2 |
| 69 | Threat model reviewed and pinned | Feedback | tool + agent + operator | Q:170, 0034 | nothing | never ran | test only, never live | e |
| 70 | Old entries audited in turn | Feedback | tool + agent | Q:102, 0026 | recorded, unaudited entries labelled | n.m. | test, test_legacy_review.py |  |
| 71 | Duplicate entries folded | Feedback | agent + tool | Q:162, 0016 | recorded, duplicate file removed, survivor names it | n.m. | test, test_fold_entries.py |  |
| 72 | Source health swept | Feedback | tool | P:701 | nothing | n.m. | test, test_source_health.py | 2 |
| 73 | Usage and cost recorded | Feedback | tool | P:710 | unrecorded, main agent per-phase token split | $50.84 / $60.75 | test, estimate, unchecked against bill |  |
| 74 | Memory carried to next session | Feedback | agent | CLAUDE.md § Hard rules, 0004 | unrecorded, uncommitted memory | n.m. | none | E L |
| 75 | Platform review by the operator | Feedback | operator + agent | prompts/platform-review.md, docs/architecture.md:103 | nothing, not assessed | not scheduled | none | E 2 |

**Done twice**

- KEV additions read: `kev_window_diff.py`, P:309, CVE stream, VS:341 (field `also_kev_window`), P:317
- Critical CVEs of the window listed: EUVD window, PS:2109, CVE stream, VS:167
- Duplicate check: `coverage_lookup.py:702` and `claim.py:179`, CR:1635, CR:6446
- Quote against the cached page: `findings_close.py:239`, P:499, CR:2942, then the verifier, AV:130-197
- CVE, version and date against the page: CR:3219, CR:3512, CR:3651, CR:3805, Verifier, AV:130-197
- Relevance judged: Main agent, P:444, Verifier, AV:175, and the audit, Q:129
- Priority judged: Main agent, P:445, Verifier, AV:177, and the audit, Q:180
- Entry truth verified: Verifier loop, P:761, Audit truth passes, Q:106
- Cited page read again for changes: Revision watch, PS:1200, Update step, P:567, and the audit, Q:166
- Drop recorded: `triage.json` and `borderline-drop:` lines, P:444, P:457, `cve_stream.json`, VS:570, and `cve_history.jsonl`, VH:303
- Home-region incident press searched: Planner, PS:1668, Agent with `news-search`, AR:109, AR:155
- Source health swept: Fire, P:701, Weekly workflow, `.github/workflows/source-health.yml:28`
- Indicators kept out: Composer, P:55, CR:2114
- Drops judged again: Next fire's brief, `coverage_lookup.py:154`, Audit re-sweeps, Q:129
- Fire workflow reviewed: Audit item 16, Q:168, Platform review, `prompts/platform-review.md:62`
