# Architecture challenge: 2026-12-26

**Program:** `prompts/architecture-challenge.md` v4.162 · **Base:** `main` at v4.162 · **Evidence:** `work/architecture-challenge-2026-12-26/` (`ledger.md`, `lanes/steps.md`, `lanes/A.md` to `K.md`, `lanes/cold.md`, `records/`) · **Changed:** nothing. This report judges and proposes.

Numbers marked "judged" rest on one reader. All others were counted or replayed. Rules v4.157 to v4.162 are two days old and one fire has run on them, so several findings say "measure first".

## 1. Verdict

- **The architecture holds.** Eleven lanes judged their area "holds with changes". None found a part that should be rebuilt, and a cold review that argued for the present design cut 7 of 24 findings and narrowed 16.
- **World class:** the truth of what is published (0 of 25 sampled claims on critical and high entries unsupported, 2.0% defects in 1,169 audited claims), the reach of collection (36 of 36 outside reference items reached a fire), and one joined, current, sourced state per finding, which no comparator gave.
- **Not world class:** triage is not repeatable (two blind readers of the gate text match the fire at kappa 0.27 and 0.53, and 3 of 36 reference items were seen and dropped), the fixed version is the weakest fact on the platform, and the platform cannot see its own failures (a missed day, a push that was or was not sent, a latency figure that is an artefact).
- **Untested:** everything an organization's own instance would use. The requirement records, the scope rules, the rule advisories and the leads have never run live.
- **Three changes that matter most:** (1) show the right fix: per entry on the CVE page, and from the record's own fix fields (F1). (2) For a flaw with reported exploitation, a guess about the estate never decides a drop, and the drop check runs before writing (F2). (3) Make silent failures loud: apply the fire-watch patch, record every notification, and make the documents about `main` true (F3 to F5).

## 2. The measured state

| Number | Value | How it was measured | Limits |
|---|---|---|---|
| Time from signal to entry | Median **12.8 h** from the CVE record's timestamp to `discovered_at`. Median **22.2 h** from the first public signal on outside lists, **9.2 h** for the items no fire dropped and no pause hit | 26 critical and high entries since 11-27 (lane H). 18 outside reference items of 12-07 to 12-20 (lane B) | Items with a CVE only. The platform's own 28.8 h rests on `event_date`, which carries no time in 0 of 1,315 entries, so it only says "the day after" |
| Where the delay comes from | 53% dropped first, 32% the daily slot, 15% two days without a fire | 635 delay hours on the 18 items (lane B) | Two weeks |
| Against the home CERT | First in 10 of 18 critical and high entries by `discovered_at`. Late by more than 24 h in 5, three of them in the 72 h without a fire | Matched by CVE id against NCSC.ch posts since 11-26 (lane K) | One month, one comparator |
| Miss rate | **0 of 36** reference items never reached a fire. **3 of 36 (8%)** have no entry, all three dropped by triage. 0 of 20 NCSC-NL and CERT-EU advisories absent. All 8 CERT-FR alerts covered | KEV, seven national CERTs and seven vendor lists for 12-07 to 12-20 (lane B). Advisories since 11-26 (lanes H, K) | One judge set the relevance bar. No outside list exists for incidents and campaigns. 14 of 62 KEV additions have no entry and their relevance was not judged |
| Residual error | **0 of 25** claims unsupported or contradicted, 2 partly supported. Audits: 23 defects in 1,169 claims (**2.0%**). 32 of 434 audited entries (7.4%) held a factual error | 25 seeded claims from 25 of the 45 critical and high entries since 11-26, read against the cited passage (lane F). Audit reports of 12-13 and 12-20, and 11-01 to 12-20 | For 25 claims the 95% interval for any defect is 1 to 26%. Detection lines were not sampled. The audit set is not random |
| What the errors are | 72% the entry says what its page does not, 3% the source was wrong | 90 random of 287 corrections (lane D) | One reader. Errors stopped before publication leave no record |
| False inclusion | **9 of 30** entries below `high` change nothing for a responder, 4 of the 5 incidents among them | Seeded sample since 11-01 (lane C) | Judgment of one reader |
| Drop regret | 30 dropped CVEs later got a first entry, in **24 entries** (1 critical, 7 high). The deciding facts were public on the last drop day in 16 of 24 | `state/cve_history.jsonl` and the drop lines (lane C) | Source dates read by one reader |
| Agreement on the gate | Two blind readers agree with each other on 26 of 30 candidates (kappa 0.59), with the fire on 19 and 23. They would publish 11 and 7 of the 15 dropped | 30 fact cards from ten December fires, seed 20261226 (lane C) | Half the sample was published, the true share is about 30%. Readers used today's gate text |
| Told apart: source, inference, unknown | 12% of sentences cannot be told. 37% in the labelled lines, 1% in the narrative | 20 entries, 290 sentences (lane D) | One reader |
| The discriminator | A Triage line on 40 of 195 findings (21%), on 0 of 12 critical | Entries since 11-15 and 11-26 (lanes G, K) | Counts |
| Cost of a fire | 50.84 USD in 99 min and 60.75 USD in 139 min for the two fires read. Mean 44 USD and median 105 min over December. 3.70 USD per new or updated entry. The verifier loop is 42% and 60% | `usage.json` of each fire (step ledger, lane I) | Estimates of the tool, not a bill. The main agent's cost is not split by phase |
| Cost of an audit | 107, 153 and 202 USD in three weeks | Run records (lane I) | Three runs |

## 3. The information step ledger

75 steps from the profile to the reader, read from the prompts, the tools and the fires of 12-24 and 12-26. Of these, 10 have no evidence that they work, 12 are tested but were never seen live, 5 lose information without a record, 7 keep a record nobody reads, and 23 belong to a pair that does the same work twice.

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

**Done twice** (what: first, second). KEV additions read: `kev_window_diff.py`, P:309, CVE stream, VS:341 (field `also_kev_window`), P:317. Critical CVEs of the window listed: EUVD window, PS:2109, CVE stream, VS:167. Duplicate check: `coverage_lookup.py:702` and `claim.py:179`, CR:1635, CR:6446. Quote against the cached page: `findings_close.py:239`, P:499, CR:2942, then the verifier, AV:130-197. CVE, version and date against the page: CR:3219, CR:3512, CR:3651, CR:3805, Verifier, AV:130-197. Relevance judged: Main agent, P:444, Verifier, AV:175, and the audit, Q:129. Priority judged: Main agent, P:445, Verifier, AV:177, and the audit, Q:180. Entry truth verified: Verifier loop, P:761, Audit truth passes, Q:106. Cited page read again for changes: Revision watch, PS:1200, Update step, P:567, and the audit, Q:166. Drop recorded: `triage.json` and `borderline-drop:` lines, P:444, P:457, `cve_stream.json`, VS:570, and `cve_history.jsonl`, VH:303. Home-region incident press searched: Planner, PS:1668, Agent with `news-search`, AR:109, AR:155. Source health swept: Fire, P:701, Weekly workflow, `.github/workflows/source-health.yml:28`. Indicators kept out: Composer, P:55, CR:2114. Drops judged again: Next fire's brief, `coverage_lookup.py:154`, Audit re-sweeps, Q:129. Fire workflow reviewed: Audit item 16, Q:168, Platform review, `prompts/platform-review.md:62`.

## 4. Findings

Ranked by effect on a reader times confidence, divided by cost. Each is given in the form the cold review left it. The first proposals of the lanes are in the lane files. Drafts of decision records for F1, F2, F4, F5 and F6 are in `work/architecture-challenge-2026-12-26/records/`. They are drafts, and nothing was written under `docs/adr/`.

### F1. The fixed version is the weakest fact. Recommendation: change

- **What is.** The CVE page takes Fix and Affected from the newest entry (`site/build.py:6026`). 28 of 1,645 CVEs stand in more than one entry, 18 of them with differing fix texts, and 6 show another product's fix. This is live: CVE-2026-109618 has 12 entries and shows the fix of the newest one, a printer vendor. The Evidian entry (`entries/2026-12-23/`, high, exploited) says the fixed builds need a login, while the public CVE record listed five. The verifier found them and the composer declined because the record may not be cited. The computed layer drops `solutions`, `workarounds` and `configurations` (present in 14.5% of 90,720 records, `tools/vuln_sources.py`) and then says "names no fixed version". ADR 0045 gives as a reason that no such field exists. It does (lane E).
- **Measured against.** The CVE record format and ENISA's "complete". **Alternatives:** lift the citation ban for fix data (question Q1, only one of three cases needs it). Leave it, since the public profile names no product.
- **Cost and what it breaks.** A small site change, a print path in `fetch_source.py cve-record`, one re-read of the record cache. No fire tokens. The CVE page gets longer for 28 CVEs.
- **Test.** CVE-2026-109618 shows each product's fix. `cve-record` prints the five Evidian builds.

### F2. Fires guess the estate and drop exploited flaws. Recommendation: change, narrowly

- **What is.** Collection finds the signal and triage drops it. 3 of 36 reference items have no entry, all three dropped. 53% of 635 delay hours fall on six items that were dropped first. 24 entries came from CVEs dropped earlier, and the deciding facts were public on the last drop day in 16. The base rate matters: 92% of 379 dropped CVEs stayed dropped. The clearest cause is a guess. 10 of 81 December CVE drop lines lean on "no Swiss use known" (about five for exploited flaws by the cold review's count), and ServiceNow came about 60 h late for it. ADR 0030 already says an unlisted product is "unknown, never excluded". The v4.157 drop check, replayed on nine items, warns at the first drop for five. It runs after writing.
- **Measured against.** SSVC, where exploitation is the first decision point, and the two-analyst test. **Alternatives:** rewrite PD-11 as four tests (cut: its test copies the bar it calls wrong, and one "not when" line would bring back the Abacus miss). A product class list (cut: 25 classes exclude nothing). A score rule (would drop 13 of 64 published entries, 5 of them high).
- **Cost and what it breaks.** One sentence in PD-11 and one call in Phase 2, at most about 10 USD a week (lane B). It limits the sentence "doubt about relevance resolves toward drop", so the operator confirms it (Q2).
- **Test.** Replay the 16 drop lines of lane B and the 10 of lane A. After five fires on v4.157 or later, give the same 30 cards to two new readers and compare the agreement with the fire.

### F3. A missed day is silent. Recommendation: change. The daily fire itself: keep

- **What is.** No fire ran from 12-07 to 12-10, 72 hours. Nobody was told. The landing page shows a badge after 36 h, the feeds and data files say nothing. Two missed days are 15% of the delay hours and explain three of the five entries that came more than 24 h after the home CERT. The fire-watch patch is item 2 in `docs/operator-patches.md` and is not applied.
- **The cadence holds.** A replay on 82 CVEs gives 12.0 h to live for one fire at 03:55, 4.9 h for four a day, 1.6 h for a signal start. But 69% are ready by the next Swiss office hour under one fire, and the same share under four or six. Against the home CERT the platform was first in 10 of 18.
- **Alternatives.** Four fires a day (four times the cost for readers who are not at work). A signal-started fire (8 to 18.50 USD each, no start route exists, ADR 0052 rejected more fires).
- **Cost and test.** No tokens, the operator applies the patch. Test: run the watch by hand against a day without a run record.

### F4. A notification leaves no record. Recommendation: change

- **What is.** 32 critical findings since 09-01 have no line that says a push was sent or withheld. `docs/pipeline.md:385` and `prompts/cti-run.md:607` name notification hooks that are not in the repository, and the intel prompt never tells the agent to send. Feed items carry no priority (`site/build.py:10722`).
- **Measured against.** ENISA's "timely" and "ingestible", and ADR 0014. **Alternatives:** a webhook for an instance (Q5). A change line for corrections (Q3).
- **Cost and what it breaks.** `publish_run.py live` prints the text and the run record stores sent, withheld or failed. The feed gets a priority category. The two sentences say what exists. About one call a fire. It breaks nothing.
- **Test.** The next critical finding's run record says `sent`.

### F5. The documents say `main` is protected. It is not. Recommendation: change the documents, the rest is the operator's

- **What is.** The API returns only `deletion` and `non_fast_forward` for `main`. `docs/operating.md:45` and `docs/operator-patches.md:23` say direct pushes are refused. No workflow runs the gate, `source-health.yml` pushes to `main` directly although ADR 0003 calls the merge workflow the only writer, and 11 of 83 intel runs since 10-01 changed a tool or a hook and merged unattended. A fixture page with text addressed to the agent passed the extractor word for word, and the only control is a prompt sentence (ADR 0038 says so openly). 39 of 139 entries have a primary host that is not a registered source. What holds: HTML and script injection through an entry is neutralised, every fire runs the gate before its push, and no run record shows a page that addressed an agent.
- **Measured against.** OWASP LLM01 and LLM06, the OpenSSF Scorecard check for branch protection. **Alternatives:** a gate at the merge (cut: in a trial, v4.159 and v4.161 fail their parent's gate, so legitimate releases would stop). Holding tool changes for review (rejected in ADR 0038, repairs would wait). Two header marks on fetched pages, `host_known` and `addresses_ai` (cheap, easy to evade, optional).
- **Cost and test.** Two lines in two documents. Whether `main` gets a real rule is question Q4.

### F6. The platform's latency figure is an artefact. Recommendation: change

- **What is.** The printed 28.8 h (`tools/fire_review.py:262`) rests on `event_date`, which has no time in any of 1,315 entries. It can only say "the day after". From CVE record timestamps the median is 12.8 h. Yesterday's cadence question to the operator rests on the wrong figure (`docs/audits/2026-12-25-platform-review.md:346`). The error count of the audits (32 of 434 entries) exists only in report prose.
- **Measured against.** CTI-CMM 1.3 § 3.5. **Alternatives:** outcome tiles in place of activity tiles, a cap on suggestions, an issue link on each entry (all cut: nothing piles up, and an issue link is hostile input on every entry).
- **Cost and test.** About 45 CVE API calls per audit and one field. Test: the replay gives 12.8 h and 32 of 434.

### F7. The labelled lines do not show whose word they are. Recommendation: measure, then try in one fire

- **What is.** In 290 sentences of 20 entries, a reader cannot tell source from inference in 12%. In the labelled lines it is 37%, in the narrative 1%. Of 10 cited pages, 2 lack the advice cited to them and 2 lack part. 72% of 90 sampled corrections were the entry saying what its page does not, 3% a wrong source. So the two-source rule is not the weak point. Paraphrase is.
- **Measured against.** ICD 203 (judgment apart from fact) and ICD 206. **Alternatives:** a "Derived:" marker now (the rule it would replace, `prompts/cti-run.md:557`, is one day old). A check on likelihood words (cut: it failed twice, 1 of 67 and 2 of 20).
- **Cost and test.** Two readers mark 20 entries written under v4.159 or later. Above 10% unclear, one fire tries the marker. About 40 prompt tokens if adopted.

### F8. Two trust labels contradict each other. Recommendation: change

- **What is.** 85 of 108 `multi-source` entries carry credibility 2, which means "not independently confirmed". B2 and A2 are 86% of 264 entries. `confidence` has no definition (`docs/pipeline.md:214`). The rating itself does what ADR 0010 asks: it rates the reporting.
- **Measured against.** The Admiralty system. **Alternatives:** one new basis value in place of two fields (cut: 1.93 against 1.73 bits, and it breaks consumers). A hard FAIL (cut: it pushes composers to credibility 1, which the audit of 08-02 had to correct).
- **Cost and test.** One WARN on new entries, one definition. Test: five fires without a new pair.

### F9. Defects found on the way. Recommendation: change, as bug fixes

- **Live:** the STIX export has been invalid since 12-22. Two rows of `state/cves_seen.json` hold an entry id where a URL belongs (`tools/state_edit.py:128` accepts any string). Test: `stix2-validator` passes.
- **Computed layer, seen in a fixture trial:** an open range is read as every later version, so 41 of 103 BIG-IP "affected" rows are false by the record itself. An exact platform compare leaves 29 of 52 .NET Framework CVEs without a row. `vuln.py explain` gives a false reason for one group (`tools/vuln.py:883`). `tools/threat_model.py:174` counts a question as asked when it was printed.
- **With the first instance, not before:** regions on sources, the home-region tag (`site/threat_landscape.py:320`), a truthful sharing label on exports (Q6).

### F10. Outside code beside the publish chain. Recommendation: change

- **What is.** `cloud.umami.is/script.js` runs on every page without an integrity hash. `.github/workflows/source-health.yml:67` installs an unpinned package beside a write token, against ADR 0039.
- **Cost and test.** One line in a workflow patch. For the script the operator chooses: self-host with a hash, or switch analytics off.

### F11. The site reaches its host's limit in 11 to 16 months. Recommendation: change, a warning only

- **What is.** 382 MiB in 20,143 files, plus 41 to 56 MiB a month (one slope, two builds). The repeated markup before `<main>` is 98 MB.
- **Cost and test.** The build prints the size and warns at 700 MiB. No page is removed now.

### F12. Smaller findings

- **Guidance does not reach a STIX consumer. Change.** The four guidance lines sit in the platform's own extension, which `pycti` does not read and the `misp-stix` converter lost. `recent.json` hides 234 Detection lines, and tasks are in neither STIX nor the MISP feed. Add the text to the report `description` and the tasks to MISP. Keep the extension keys. Decide first how `modified` moves for old reports. Test: an import shows the Detection line.
- **CVSS without its version. Change.** 144 of 222 scored entries name the version. It gets its own key beside the score (the form `4.0/9.3` would be read as 4.0 by `content_model.cvss_score`).
- **The task block sits a screen down on a phone. Change.** "Do now" starts 0.95 to 1.05 screens down on a finding page. Site only. Two time groups for tasks were cut: they state a deadline nobody gave.
- **Home incident press rests on one search engine. Try.** `news-search` uses one engine (`tools/fetch_source.py:5005`), the first source for 7 of about 20 Swiss incident entries. A second engine only for the case that all tries fail, after its terms are checked. It showed 3 of the 7 finds in a trial.
- **Audit item 7 checks only the audit's own fixes. Change.** Review sessions shipped 132 of 139 adopted changes. Item 7 covers fixes from every session. A metric is named only where the same fires give a comparison, as in ADR 0032.
- **One recommendation stands in all 11 audit reports since 10-11. Change.** It expires after three reports, and the default is always the present practice.

### What holds. Recommendation: keep

- **The verifier loop and its confirmation pass** (ADR 0025, 0033). First pass 0.31 USD per truth defect, confirmation 2.90. A flat cap at four passes would save 85 USD over 20 fires and miss up to 21 truth findings. The late-pass cut waits for the 1,000 once-read claims ADR 0024 names (325 so far).
- **The two-source rule** (ADR 0002). 3 of 90 corrections came from a wrong source.
- **One entry per finding** (ADR 0016). For the IIS flaw the entry joined 58 sources into 520 words and carried a gap that none of seven comparator pages had.
- **No score admits an entry** (ADR 0028, 0046). A pure exploitation and score rule would have dropped 5 high entries.
- **The incident floor** (v4.79). It was decided on a real miss. Five incidents and one judge do not overturn it.
- **The rendered brief, no server, no TAXII** (ADR 0006, 0040). The first screen gives the worst item and its fix in about ten seconds (judged).
- **The computed layer's honesty.** Exact names matched 44 of 44, and "cannot tell" is said where it is true.
- **The learning loop.** 195 suggestions since 12-02, 139 adopted, median 1.7 h to a decision.

## 5. What to stop doing

1. **Printing a latency from dates without a time** (F6). The figure misled a cadence question.
2. **Saying what is not so:** that `main` refuses direct pushes, that notification hooks exist, that a CVE record "names no fixed version" when it does (F1, F4, F5).
3. **"Newest entry wins" on the CVE page** (F1).
4. **A guess about the estate as the reason to drop an exploited flaw** (F2).
5. **The weekly source-health workflow.** The fire sweeps source health itself once the last sweep is 20 hours old (`prompts/cti-run.md:701`), and the workflow is the one place with an unpinned install beside a write token (F10). Judged by the cold review, so check first that nothing else reads its output.
6. **EPSS in entries.** No entry discovered after 11-26 carries one, and a value without a date is wrong the next day. It leaves the template.
7. **`multi-source` on a report that restates one observer** (F8).
8. **Carrying an unanswered recommendation past three reports** (F12).
9. **Proposing a cut again before its recorded condition is met.** Three findings of this program fell for that reason: the late verifier passes (ADR 0024 waits for 1,000 once-read claims, 325 exist), the PD-11 rewrite, and filled requirements (operator orders of 12-04 and 12-25). A review reads the reopen condition first.
10. **Numbers that drive no decision.** Lane H found no decision for 10 of 24 numbers the platform keeps about itself (`lanes/H.md`). The audit names a decision for each or removes it. The cold review cut the exchange of tiles, not this question.

Left to their own exit rules and not cut here: the headline watch (ADR 0034, four audits), the restating sheet (ADR 0032, five fires), the KEV and critical-CVE pairs between the sweep plan and the stream (one fire so far).

## 6. The standards crosswalk

| Standard and what it asks | What the platform does | State | Evidence | Helps a reader? |
|---|---|---|---|---|
| **[FIRST CTI SIG](https://www.first.org/global/sigs/cti/curriculum/pir)**: a cycle led by few, reviewed priority requirements, closed by feedback | Requirements can direct a fire (0034). None is on file | **partly**: direction, feedback | M (A): 0 requirements, 0 scenarios, 1 event. Agents edited the working questions 5 times in 8 days, although 0034 says they never write requirements | Yes |
| **[CTI-CMM 1.3](https://cti-cmm.org/)**: documented requirements, metrics, output improved by stakeholder feedback | Serves hunting, detection and patch priority. Indicators set aside (0001) | **partly**: requirements, feedback, outcome metrics | M (H): no fire or audit reads anything from a reader. `/ops/` shows activity, not latency or errors. A and H read the original, so their view replaces my "box" | Yes for these three. The rest rates a team: box |
| **[Admiralty](https://www.first.org/global/sigs/cti/curriculum/source-evaluation)**: source A to F and information 1 to 6, judged apart | One rating per entry, two axes (0010) | **partly** (was aligned): the values do not separate | M (D): B2 and A2 are 86% of 264 entries. 85 of 108 `multi-source` entries carry credibility 2, "not independently confirmed". 0 of 50 corrections moved a rating | Yes, small |
| **[ICD 203](https://www.dni.gov/files/documents/ICD/ICD-203.pdf)**: judgment apart from fact, set likelihood terms, stated confidence | Own inference is marked in the narrative | **partly**: labelled lines, terms, `confidence` | M (D): 32 of 87 labelled sentences (37%) cannot be told apart as source or inference, against 3 of 203 in the narrative. `confidence` has no definition | Yes |
| **[ICD 206](https://www.dni.gov/files/documents/ICD/ICD-206.pdf)**: cite at the claim, summarize the sources, keep a web source for a year | Inline links, `sourcing_note`, `evidence[]` | **partly** (was aligned): page record, advice lines | M (D): 4 of 10 pages cited by takeaway or triage lines lack all or part of the advice. Page text stays out of git (0022) | Yes for the advice lines. Keeping pages: box |
| **[PHIA yardstick](https://www.gov.uk/government/publications/explaining-uncertainty-in-uk-intelligence-assessment/explaining-uncertainty-in-uk-intelligence-assessment)**: seven bands, one term each | Nothing defines the words | **not**, remedy **disputed** | M (D): 9 of 42 likelihood words have no owner. J wants fixed bands for the platform's own judgments. D wants the owner beside each word and own terms only after "Derived:". Why: we differ on whether a relay needs its own scale | Yes, small |
| **[ENISA](https://www.enisa.europa.eu/sites/default/files/publications/Actionable%20Information%20for%20Security%20Incident%20Response.pdf)**: relevant, timely, accurate, complete, ingestible | Relevance gate, verifier, labelled lines, exports | **partly**: timely, and complete and ingestible in OpenCTI | M (B): first signal to entry, median 22.2 h, worst 120.2 h, 18 core items. M (H): 12.8 h from CVE record, 26 items. Both replace my 28.6 h, which is an artefact | Yes, most of all |
| **[CVSS 4.0](https://www.first.org/cvss/v4-0/user-guide)**: name version and metrics. The base score is only one part | Bare number (`tools/check_run.py:2266`). A score never admits an item (0028) | **partly**: version, vector, scorer | M: 78 of 222 scored entries name no version anywhere. No field holds it | Yes. 9.3 under 4.0 and 9.8 under 3.1 do not compare |
| **[EPSS](https://www.first.org/epss/faq)**: a daily 30-day probability, not a full risk score | Probability only. No lead needs it | **partly**: no date | M: 52 of 877 CVE rows carry one, shown bare (`site/build.py:4846`) | Small. Removing it is as good |
| **[CISA KEV](https://www.cisa.gov/known-exploited-vulnerabilities)**: evidence of exploitation, input to priority | A listing confirms exploitation. US deadlines ignored. A diff runs each fire | **aligned** in the rule, with lapses | M (D, C): FileMaker dropped as "KEV listing only", published a day later. M (B): 14 KEV rows with old CVE ids dropped in one line | Yes: apply the rule as written |
| **[CISA SSVC](https://www.cisa.gov/sites/default/files/publications/cisa-ssvc-guide%20508c.pdf)**: five decision points, four outcomes | Three points drive leads. Priority has its own bar (0027) | **partly**: mission prevalence, well-being. **Disputed** | M (C): 6 of 10 entries agree, SSVC asks for more in the other 4, all exploited. C: mission prevalence forces an answer where the gate resolves doubt to a drop. J: an SSVC outcome is a second scale beside priority. Why: C wants its question, I reject its label | Yes for the question (C), box for the label (J) |
| **[CVE record format](https://github.com/CVEProject/cve-schema/blob/main/schema/docs/versions.md)**: versions, ranges, status, solutions | Reads versions and ranges. Thin records give "cannot tell" (0045) | **partly** (was aligned): open ranges, dropped fields | M (E): 41 of 103 BIG-IP "affected" rows are false. `solutions`, `workarounds` and `configurations` are dropped (14.5% of 90,720 records hold one) | Yes, in an instance with products |
| **[CPE 2.3](https://nvlpubs.nist.gov/nistpubs/Legacy/IR/nistir7695.pdf)**: well-formed product names | A translation, never used to match (0048, 0051) | **partly** by choice | M (E): 44 of 44 exact name matches right, so matching needs no CPE. The author's own CPE stands in 33.7% of records and was never measured | Small: it could suggest names to whoever fills the profile |
| **[Package URL](https://www.packageurl.org/docs/purl/introduction)**: one package name across ecosystems | On open source products only | **partly** | M: 3 `purl:` lines. M (E): 11.6% of records carry one, dropped | Box |
| **[CSAF 2.0](https://docs.oasis-open.org/csaf/csaf/v2.0/os/csaf-v2.0-os.html)**: an advisory as JSON | Reads it, exports none | **not** as a producer | M (E): 0 of 12 trial advisories valid as held, 12 of 12 with completed CPE and placeholders | Box until an instance asks |
| **[VEX](https://www.cisa.gov/sites/default/files/2023-04/minimum-requirements-for-vex-508c.pdf)**: a status per product, "not affected" justified | `vex_status` on computed answers | **partly**: no justification, one wrong word | M (E): "cannot tell" shown as `under_investigation` would claim 2,449 investigations that nobody runs | Yes, small: remove the label |
| **[OSV](https://ossf.github.io/osv-schema/)**: packages and ranges | Reads it, exports none | **aligned** as a reader | J (`tools/fetch_source.py osv`) | No gap |
| **[STIX 2.1](https://docs.oasis-open.org/cti/stix/v2.1/os/stix-v2.1-os.html)**: typed, valid objects | One report per entry, stable ids | **partly**: invalid files, no products | M (G): 3 of 4 bundles invalid since 12-22, no test checks them. Cause: an entry id stored as a URL | Yes. A strict consumer refuses the file |
| **[TAXII 2.1](https://docs.oasis-open.org/cti/taxii/v2.1/os/taxii-v2.1-os.html)**: a live API | Static bundles to poll | **set aside** 2026-08-29 (`site/build.py:10928`, no ADR) | J (G): the decision holds. OpenCTI's built-in poller cannot read our URL without a connector | Box until an OpenCTI user asks |
| **[MISP core format](https://www.misp-standard.org/rfc/misp-standard-core.html)**: events, attributes, tags | Static feed, one event per entry | **partly**: `id`, `org_id`, tasks | M (G): 1,315 events, all 458 ATT&CK tags match MISP's galaxy | Yes for tasks. Box for the ids |
| **[OpenCTI model](https://docs.opencti.io/latest/usage/data-model/)**: containers and typed links | Uses accepted relation types | **partly**: guidance is lost | M (G), client source read, no live import: Exposure, Detection, Triage and takeaway lines are hidden on 306 reports. Tasks are exported nowhere | Yes (was small) |
| **[MITRE ATT&CK](https://attack.mitre.org/resources/working-with-attack/)**: use the versioned dataset | Pinned, active ids only (0009) | **aligned** | M: local v20.2 equals upstream | No gap |
| **[MITRE D3FEND](https://d3fend.mitre.org/about/)**: countermeasures mapped to techniques | Nothing | **not** | M: no use in `site/`, `docs/`, `tools/` | Box |
| **[OWASP LLM Top 10, 2025](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)**: mark external content, least privilege, adversarial tests, cross-checks | Cross-checks are strong. "Content is data" is an instruction (0038) | **partly**: marking, privilege, tests | M (F): injected text reaches the agent unmarked, the research agent has a shell and `bypassPermissions`. M (F, I): the merge runs no gate. M (I): 11 of 83 intel runs changed a tool or hook. About 2.0% of 1,169 claims wrong after publication | Yes |
| **ISO/IEC 27001 5.7** ([public summary](https://www.isms.online/iso-27002/control-5-7-threat-intelligence/)): collect and analyse on three levels | Operational and tactical. Strategic set aside (0015), indicators set aside (0001) | **partly** | J: the platform cannot show that an organization used it in its risk process | Box |
| **[NIST SP 800-150](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-150.pdf)**: sharing rules, handling marks, correct and retract | Corrects openly (0016). No handling mark kept (0007) | **partly**: marks, notice of corrections | M (F): 452 corrections, none returns to the feed | Yes, when a correction moves a task or the priority |
| **[CSF 2.0](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf) ID.RA-02, -03**: receive intelligence, record threats | The core function | **aligned** | M (B): 36 of 36 core items reached a fire, 33 have an entry | No gap in reach. Drops: see SSVC |
| **CSF 2.0 ID.RA-01, -05**: know own flaws, set priority | Estate layer, empty until a product is named (0030, 0044) | **partly** by configuration | See the CVE row (E) | Only in an instance |
| **CSF 2.0 DE.AE-07, GV.SC-07, ID.IM**: use in event analysis, supplier risk, lessons | Triage lines, supplier incidents, audit | **partly** (was aligned): supplier drops, reader lessons | M (B): a supplier incident at about 570 municipalities was dropped by 4 runs. M (G): Triage on 40 of 195 findings, which needs an honest source, so no quota | Yes for supplier drops |
| **[TLP 2.0](https://www.first.org/tlp/)**: four labels, ask before sharing wider | No gate (0007). Exports state their own label | **set aside** for filtering. **Not** for labelling | J, code: `site/stix_model.py:173` sets TLP:WHITE and `site/misp_model.py:200` sets "all communities", closed source or not. No other lane checked it | Yes, in a private instance |
| **[ISG](https://www.fedlex.admin.ch/eli/cc/2022/232/de) Art. 74a to 74h**: authorities report certain cyberattacks to BACS within 24 h | Watches the law as policy | **not** as a function | M: 8 of 31 home incidents mention a duty | Belongs elsewhere |
| **[CSV](https://www.fedlex.admin.ch/eli/cc/2025/169/de) Art. 12 to 16**: triggers, 14 days to complete | Nothing | **not** | J: Art. 12 exempts no authority | Belongs elsewhere |
| **[FADP](https://www.fedlex.admin.ch/eli/cc/2022/491/en) Art. 24**: report a high-risk breach to the FDPIC as quickly as possible | Not in `policy_watch` | **not** | J: binds private persons and federal bodies, not cantons or communes | Belongs elsewhere |
| **Sector rules**: [ISV](https://www.fedlex.admin.ch/eli/cc/2023/735/de) Art. 12 (federal), cantonal law (Bern: 24 h, 72 h for personal data) | News of a duty is covered | **partly**: no list of duties | J: Bern read in our entry, not in the law. 25 cantons not searched | Belongs elsewhere |
| **[OpenSSF Scorecard](https://github.com/ossf/scorecard/blob/main/docs/checks.md)** and **[SLSA 1.0](https://slsa.dev/spec/v1.0/levels)**: branch protection, tests before merge, pinned dependencies, least token rights, provenance | Feature branch and auto-merge (0003). No force push or deletion on `main`. No pull request rule, no status check, `contents: write` in all four workflows, one unpinned install, no provenance | **partly** | I: API `rules/branches/main`, `.github/workflows/source-health.yml:67` | Yes for the rule on `main` and the pin (F5, F10). Provenance: no reader asked |

**Count, 35 rows:** 4 aligned, 23 partly, 6 not, 2 set aside by decision (TAXII, TLP filtering). Disputed between lanes: SSVC (lane C wants its mission question in the gate, lane J rejects only a second label) and the yardstick (lane D wants the owner beside each likelihood word, lane J fixed bands).

**Reporting duties.** The Swiss texts were read at source: ISG Art. 74a to 74h (24 h to the BACS, for federal, cantonal and communal bodies), CSV Art. 16, FADP Art. 24. A mark "this class is reportable" would be on for nearly every confirmed intrusion at an authority, so it would tell nobody anything. The deadline belongs in the organization's response plan. One hole: `policy_watch` does not name data protection law.

**Gaps named and left** because no reader would gain: CSAF, VEX and OSV export, package URLs and CPE matching, a TAXII server, D3FEND ids, an SSVC outcome label, kept page copies (ICD 206), strategic reports (0015).

## 7. Questions for the operator

Each speaks to a hard rule or a standing order. The evidence is in the finding named.

1. **The citation ban on CVE record pages (F1).** May the record be cited as a corroborating source for fix and workaround only? Yes: an entry like Evidian carries its fixed builds with a citation, about one entry a month. It reopens a door closed after 21 entries had cited such pages. No: with F1 the entry can still say that the builds stand in the record the CERT links.
2. **The doubt sentence of PD-11 (F2).** Do you confirm that for a flaw with reported exploitation, "no known use here" does not decide a drop? Yes: a handful more entries a month, and a ServiceNow case no longer waits 60 h. No: fires keep guessing an estate that ADR 0030 calls unknown.
3. **Corrections and the brief (directive of 08-28, ADR 0042).** May a correction on a critical or high entry that moves a task or the priority carry a change line? 22 of 73 corrections since 10-26 did, 17 of them on critical or high entries. Yes: a reader who acted sees the change in the brief, with bursts after audits (9 fell on one Sunday). No: it stays in the closed list under the feed, on the entry page and in the feeds.
4. **`main` and unattended tool changes (ADR 0003, 0038).** Should `main` get a rule that refuses direct pushes, as two documents already say? Should a fire's changes to `tools/`, `prompts/`, `.claude/` and `site/` still merge unattended (11 of 83 runs)? Holding them closes the widest path from a hostile page to the site, and repairs would wait for you.
5. **Who is told (ADR 0014).** Does anyone act between 18:00 and 07:00 Swiss time? If not, one fire a day is right and stays. Should an instance be able to send a critical finding to an on-call channel by webhook (one key, one secret, about two messages a week)?
6. **The sharing label (ADR 0007).** Every export says TLP:WHITE and "all communities" (`site/stix_model.py:173`, `site/misp_model.py:200`), also on an instance with closed sources. Is a truthful label a filter? This waits for the first instance.
7. **The rating on the first line (ADR 0010).** 86% of entries carry one of two values. Keep the code in data and exports and take it off the reader's first line, or keep it? Lane D advises the first. The rule "exactly one rating" stays either way.
8. **Who owns `prompts/research-missions.md`?** It holds the standing questions of every fire, and agent sessions changed it five times since 12-19. ADR 0034 says agents never write requirements. Is it a requirement or a prompt?
9. **Old flaws that KEV adds in a batch.** 14 were dropped on 12-16 for "no reported use against European public bodies", a test PD-11 does not contain. One short entry for such a batch, or the drop?

## 8. What was not examined

- **No reader.** Whether anyone acts on an entry is unknown. No field or channel holds it. Page views and feed use were not read.
- **No live consumer.** No OpenCTI or MISP server took an import. The OpenCTI judgment rests on its client's source.
- **The newest rules.** One fire ran on v4.157 or later, none on v4.161 or v4.162. Findings that depend on them say "measure first".
- **Incidents and campaigns** have no outside reference list, so their miss rate is unknown. The relevance of 14 KEV additions without an entry was not judged.
- **Detection lines** were not in the residual error sample.
- **A live agent on a hostile page** was not tried. The test stopped at the extractor.
- **An instance.** The computed layer ran on a fixture with invented products. The routine token's limits were not tested.
- **Standards not read at source:** ISO/IEC 27001 and 27002 (one public summary), NATO AJP-2.1, the MISP core format, D3FEND, the OpenCTI data model. CTI-CMM was read in 4 of 11 domains, the OWASP list in 4 of 10 risks.
- **Single raters** carry the false inclusion count, the sentence marks and the correction causes. Costs are the tool's estimates, not a bill.

## 9. Review

`Review:` the cold lane (`lanes/cold.md`) argued for the present design on 24 findings. 17 survive, 16 of them narrowed, and 7 do not. It overturned the PD-11 rewrite and the product class list (F2), the typed reopen condition, the cut of late verifier passes, the `offers` field, operator-owned requirements, the one-line list for routine incidents, a priority rule for exploited flaws, and the removal of the paired KEV and critical-CVE steps. It moved four proposals to operator questions (Q1, Q3, Q4, Q6). Its own trial showed that a gate at the merge would stop legitimate releases. Its general charge stands: several lanes measured fires that ran before the rule they judged.

## Appendix: findings that did not survive

| Finding | Why it fell |
|---|---|
| Most drops cannot come back (typed reopen condition) | v4.161 already puts CVE ids first on each drop line and no fire has run on it. Two of the proposed types have no source a tool can read. Wait and measure after five fires |
| Late verifier passes buy nothing | 443 of the 734 reads were the evidence for a cut v4.152 already made. 325 once-read claims exist against the 1,000 of ADR 0024. The saving is at most 3.25 USD a fire |
| The discriminator is rare, entries do not point to ready material | v4.157 tells the composer to look for the Triage line and the verifier files a missing one. The pointer rests on two entries and fits in Detection today |
| No intelligence requirements | The records are empty by the operator's orders of 12-04 and 12-25. ADR 0034 is one day old and has an exit rule |
| Routine incident entries change nothing | The incident floor answers a real miss (v4.79). Five incidents, one judge. "No action" is not "no value" |
| Exploited flaws at `notable` | No proposal of its own. Two of the four cases are not reachable before authentication |
| Steps done twice | The pairs differ: on 12-26 the EUVD window listed 16 critical flaws and the stream gave 0 leads |
