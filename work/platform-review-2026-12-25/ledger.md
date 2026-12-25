# Platform review 2026-12-25: ledger

Commander session on branch `claude/adoring-knuth-h0bxac` (the session's assigned branch, used in place of `claude/platform-review-<id>`). Base: `d6589159` (v4.156). Started 2026-12-25T12:16Z. Next intel fire 2026-12-26T03:55Z, next audit Sunday 2026-12-27T14:05Z. No heavy lanes and no push inside those windows.

Replay id for L5: `2026-12-25T1220Z-replay` (delete `work/2026-12-25T1220Z-replay/` when L5 is done).

## Operator input this session

- Run the platform review (`prompts/platform-review.md`).
- New idea (2026-12-25): a continuous organization threat map. Agents keep a threat landscape for the organization up to date from incidents, actor activity and vulnerabilities, and the fires use it for relevance. The attack surface comes only from the organization's own configuration. No scanning. This reopens the mechanism side of the 2026-12-04 watchlist decision (values in the demo profile stay empty). Lane L10.

## Phase 1 lanes

| Lane | Topic | Agent | Status |
|---|---|---|---|
| L1 | Cost and telemetry | opus | returned |
| L2 | Verifier loop | opus | returned |
| L3 | Retros and audits | opus | returned |
| L4 | Prompt and rule health | opus | returned |
| L5 | Discovery replay S1 to S4 | cti-research x4, then opus analyst | returned |
| L6 | Actionability and reader value | opus | returned |
| L7 | Store and format health | sonnet | returned |
| L8 | Publish chain and operations | sonnet | returned |
| L9 | Relevance scoping, exclusions (design) | opus | returned |
| L10 | Organization threat map (design) | opus | returned |

## Findings

(numbered F1, F2, ... as lanes return)

### From L8 (publish chain), report `lanes/L8.md`, patch `operator-workflow.patch.md`
- **F1** (high) A failed merge run cancels the live deploy: workflow-level `concurrency` in `deploy-site.yml:48-52`. 11 deploys cancelled in 8 episodes, the 12-25 fire off the site 19.9 min. Fix in operator patch (job-level concurrency).
- **F2** (high) All 13 merge failures are `couldn't find remote ref` at `auto-merge-claude.yml:132` with the commit already in main. Fix in operator patch (exit 0).
- **F3** (mechanism) `git push origin --delete "$BRANCH" || true` can drop a push that lands between fetch and delete. Fix in operator patch (`--force-with-lease` delete).
- **F4** (info) 38 records: 35 ok, 3 main-only, 0 pending. 0 deploy job failures.
- **F5** (low) Merge pushes main once with no retry, concurrency group keeps one pending run. Not seen in window.
- **F6** (medium) The gate may not run a full `site/build.py`, so a build crash would show only as `main-only`. To verify.
- **F7** (low) Deploy `paths` omit `config/**` and `attack/**`. In operator patch.

### From L7 (store health), report `lanes/L7.md`
- Store and build are clean: `check_run.py --all` 36 pass, 0 warn, 0 fail, 30 acknowledged. Build warning-free, all suites pass.
- **F8** (lead) 209 non-legacy main analyses over their word bound store-wide (window example: zammad entry 1021 words, bound 550). Past content is not reworked here. Feeds the length question for L6.
- **F9** (lead) 8 sources with no usable read in `state/source_health.json` (2 bridge-fail, 3 reader-quota, binarly shell page, schneier unreadable, horizon3 webfetch-only). Goes to the L5 analyst.
- **F10** (lead, low) Essential sources `cert-pl` and `watchtowr` cited by no window entry. Goes to the L5 analyst.

### From L3 (retros and audits), report `lanes/L3.md` (25-row decision table for deferred suggestions)
- **F11** (high) 58 corrections in window, 57 from audits. Mostly source misreads in older (Jul to Sep) entries. 309 Jul to Sep non-legacy entries have no audit record, 100 of them high or critical. Proposal: about 15 a week in the audit, replacing scope.
- **F12** (high, live defect) Java4Shell entry lists Ubuntu 18.04 and 20.04 fixes without the Ubuntu Pro condition. The 12-25 fire saw the revision and dropped it as "already in entry". Fix: the next fire or audit writes the update record (this session writes no changelog records), plus one slice-header sentence that "already in entry" must cover the fix's condition.
- **F13** (high) `parlament-ch-odata` returns HTTP 403 on bridge and WebFetch. To L5 analyst.
- **F14** (high) Deferred retro suggestions are not reopened: 18 of 25 predate the last audit's window, at least 6 already shipped. Fix: dispose per the L3 table, and the audit decides every deferral older than 14 days (one tool change, one clause).
- **F15** (medium) "Already the rule" rejections: 20 of 34 notes. Three such were later shipped. Fix: judge repeats on defect counts since (one clause).
- **F16** (high) The v4.121 hedge sweep did not hold: first-pass modality findings 18 on 12-24, 10 on 12-25. v4.154 hedge list not yet run in a fire. Watch item for the audit.
- **F17** (info) "Last fix not re-read" worry in 19 of 31 retros, audits found 1 defect in 54 such fixes. No extra pass.
- **F18** (medium) Carry-forwards: non-adversarial items since 10-11 retire into L9. Three over-length entries. 209 over-length entries without an owner (same as F8).

### From L6 (reader value), report `lanes/L6.md`
- **F19** (high) Triage line collapsed: 35 to 41% of entries Aug to Nov, 12% in Dec, 0 of 12 criticals. Likely cause `cti-verification.md:176` ("An absent Triage line is never a defect"). Fix: "unexpected/unfamiliar" names its baseline or goes, absence is a finding when the entry's own cited facts hold the discriminator.
- **F20** (high) Live page order: rows inside a fire sort by stamp minute (`site/build.py:4163`), criticals were rows 13 and 14 of 14 on 12-25. Action items sort region before priority (`site/build.py:2669`, `brief.js:273`). Fix: priority first in both.
- **F21** (high) JSON gap: `briefbook.json` has the labelled lines only inside `html`. Fix: add the guidance fields (`site/build.py:5642`), strip from `timeline.json`, update `llms.txt`.
- **F22** (medium) Restated instructions: fixed version on a median of 4 surfaces, `immediate_action` median 87 words. Fix: cap at 60 words and two sentences with a gate WARN, takeaway adds only what `actions[]` lacks.
- **F23** (high) Routine incidents: 11 of 16 exceed the two-sentence floor, summary and narrative repeat. Fix: summary at most 50 words, body does not repeat it, takeaway speaks to peer defenders.
- **F24** (high) Detection lines opening with "nothing to detect": 7 of 111, two after the v4.130 rule. Fix: gate WARN, no prompt text.
- **F25** (high) Generic authority advice in `actions[]` (BACS entry). Fix: authority's general advice goes in the takeaway.
- **F26** (medium) Marginal entries shipped (Kansas portals, LeaderboardCoup, God mode, Czech update re-float). Fix: verifier's relevance check asks for the inclusion clause. No new rule.

### From L4 (prompt and rule health), report `lanes/L4.md`, drafts in `scratch/L4/`
Scale: all cuts save about 4.9M of 142.7M cache-read tokens a fire (3.4%, about $0.49 of $43.10). The gain is clarity more than cost.
- **F27** (high) `CLAUDE.md` plus MEMORY.md are about 42% of the main agent's prefix. Command table `:13-54` 15,656 to 2,140 chars, hard rules 12,814 to 3,369 chars. About $0.24 a fire, $2.34 an audit. `CLAUDE.md` is the operator's file: proposal only.
- **F28** (high) Correction wording contradicts itself across `quality-audit.md:180`, `check-run-fixes.md:23`, `cti-run.md:498`, `cti-run.md:569`, `cti-verification.md:158`. Six rewrites. Fix: one sentence in cti-run, pointers elsewhere.
- **F29** (high) Audit spawn budget contradiction: `quality-audit.md:39` (10 research spawns) vs `:231`, `:249`, `docs/routines.md:56`, `MEMORY.md:13` (20 spawns). The 12-20 audit logged 33. The 20 was an operator directive: operator question.
- **F30** (high) Stale memory: `verification-lessons.md:154-156` and `MEMORY.md:20` keep the class sweep v4.113 removed. `verification-lessons.md:55-57` wrong about defanged domains.
- **F31** (medium) `cti-run.md` cuts, 26,933 chars (15% of the file): low-risk set `:677-684`, `:312`, `:791-807`, `:686-688`, `:694`, `:659`, `:284,513,655,759`. Medium-risk set `:829-858`, `:498-499`, `:771-775`, `:714`, `:496`, `:302`.
- **F32** (medium) Unstable designs (3+ rewrites): post-fix scope, shard budget, hedges, fix-text sweep, KEV tag. Stable form: the tool owns scope and sizing. Add to `prompt-editing.md`: a new rule names the text it replaces.
- **F33** (low) About 244 bare version tags in five prompt files break `changelog-hygiene.md`. Strip, add a lint.
- **F34** (medium) `cti-verification.md:83` audit paragraph loads in every intel verifier (1,026 tok). `cti-research.md:104-105` recipe catalogue could move into the slice (3,012 tok, needs `plan_sweep.py` change).
- **F35** (high) `verification.md:74-110` duplicates the checklist and Phase 5.7, no phase orders a read. Delete, keep the `org-certs` block.
- **F36** (low) Smaller: MEMORY.md index line cap, `cti-run.md:572` vs `:827,852`, `CLAUDE.md:123` compaction 400K vs measured 303K, `cti-research.md:131` builds NVD URLs `:82` forbids, `source-fetch-blocks.md:22` github.com no longer blocked.

### From L9 (exclusion scoping design), report `lanes/L9.md`, scripts `scratch/L9/`
- **F37** (design) Build one dimension: technologies the organization states it does not run. Top-level `scope_exclusions: []`, rule fields `id, name, match[], effect (drop|brief), reason, added, review_by` (at most 12 months). Ships empty. Theme, region and sector dimensions rejected on replay (19 theme matches, 1 published entry, a false match).
- Replay over 15 fires (12-11 to 12-25) with six sample rules written after the fact: 24 of 435 findings items, 8 of 76 new entries (10.5%), 590 of 11,168 verifier claim checks (5.3%, about $17 of $676). No critical or high exploited item wrongly dropped. Dropped: Proxmox (high, not exploited) and seven notable entries.
- Safeguards: wording "confirmed or suspected exploited" (confirmed alone drops SonicWall SMA 1000). Match only when every affected product is excluded. An expired rule goes inactive, never fails validation. Unknown top-level profile keys must WARN. Drops reuse the `borderline-drop: <title> — scope:<rule-id>` line. The tool marks, the agent decides.
- Fit with L10: `attack_surface` is a sibling key, a term in both is a config error and "here" wins.
- Build list: `compose_prompts.py`, new `tools/scope_rules.py` (match, check, replay), marks in `plan_sweep.py` and `coverage_lookup.py`, `check_run.py` WARN, `run_summary.py` line, one audit sampling item, docs, tests.
- Operator decision: keep the public profile empty and use rules only in a private fork, or adopt some as an editorial choice.

### From L2 (verifier loop), report `lanes/L2.md`, scripts `scratch/L2/`
Verdict: keep the loop and double-CLEAN. Verifier is $389 of $841 since 12-04 (46%), post-fix passes 67% of it. Later-pass cost tracks first-pass claim count (r 0.82, about $0.12 a claim). First-pass truth defects since 12-14: 215 (scope 66, modality 50, attribution 23, date 19).
- **F38** (high) Responder facts never reach the composer: 74 F8 findings since 12-10, 56 quoted passages in no findings file. `cti-research.md` `claims:` schema omits detection, exposure, post-compromise check, interim steps. Fix: add the four kinds plus a `findings_close.py` warning.
- **F39** (high) Restating fields break truth: summary 17.9%, title 14.9%, headline 14.3%, Detection line 21.1%, body 9.6%. Fix A: vulnerability titles name the weakness class, never the effect. Fix B: a pre-ledger sheet of restating fields beside their source passages (about $0.20 a fire), trial 5 fires.
- **F40** (high) Unneeded `sourcing_note`: 42 of 47 multi-source entries carry one, 12 of 30 note findings sat there. `cti-run.md:402` asks for it on all, PD-5 (`:58`) does not. Fix: null unless sources disagree or a score owner needs naming.
- **F41** (high) `tools/fire_review.py` counts advisory findings and silently omits fires before 12-14. Fix: filter with `claim_ledger._advisory_finding`, before Sunday's audit.
- **F42** (high) Advisory hedge list is weak outside its tuning fires (40 flags, 1 hit). Retire if the F39 sheet works. Do not build the "named term" list.
- **F43** (info) Double-CLEAN: keep whole. 5 confirmation passes since 12-04, all 5 found real truth defects, $0.82 a fire.
- **F44** (medium) Pass 3+ sweeps of unchanged claims on the new sonnet find 1 truth finding in 631 reads. Do not cut yet. Add yield by scope reason to `fire_review.py`, decide at about 1,000 once-read claims.
- **F45** (medium) Fixes create defects and the log hides why: 80 of 84 remediation notes on 12-24 are one identical sentence. Fix: `run_record.py verification ingest` warns when over a third are identical.

### From L10 (organization threat map design), report `lanes/L10.md`, prototype `scratch/L10/`
Verdict: build in three stages, boost only. Derive the map from the store on demand (0.3 s), do not commit it. No measured recall gain. Value: explanation, a better headline watch, a visible supplier pattern.
- **F46** (high) The S3 headline watch reinforces itself: `tools/plan_sweep.py:1637` searched 8 of the same 10 names in six fires, 48 of 65 headlines name one actor. Fix: 5 map names, 3 new, 2 rotating home-region actors, one name per entry, `THREAT_WATCH_PER_NAME` 8 to 3.
- **F47** (high) The map must never exclude: 56 of 77 actor-bearing entries in the next 14 days were off the top 15.
- **F48** (medium) Supplier incidents under-read: 9 of 23 Swiss public-sector incidents since 09-26 involve a supplier. Four fires dropped Abacus. Fix: one PD-11 (c) sentence.
- **F49** (medium) KEV as outside check: telephony and backup rank low on the map but appear in KEV.
- Design: `attack_surface` block (`reviewed`, `publish: false`, `components`, `suppliers`, `services`), shipped empty, organization-provided only, factor 1 to 2 and never below 1. Sibling to `scope_exclusions`, shared `site/product_classes.yaml`. Fires rebuild the map, the weekly audit writes `state/threat_map.json` snapshots and compares with real hits and KEV. Digest about 261 tokens a fire.
- Stages. One: `site/product_classes.yaml`, `site/threat_map_model.py`, `tools/threat_map.py` with tests, headline names, digest, `data/threat-map.json`, gate WARN when a drop reason cites the map, one PD-11 paragraph, docs. Two: `attack_surface` and the `/threat-map/` page. Three: audit review and snapshot, with an exit rule after four audits.
- Open decisions: (a) replace `watchlist.products` and `watchlist.suppliers` with `attack_surface` (old form stays accepted), (b) ship the supplier sentence and headline fix ahead of the map.

### From L1 (cost), report `lanes/L1.md`, scripts `scratch/L1/`
State: intel mean 57.0 USD (12-10 to 12-13), 46.6 (12-14 to 12-20), 38.0 (12-21 to 12-25). Split: main 26%, research 33%, verifier 41%. Audits 107, 153, 202 USD. Cost = 10.5 + 0.169 USD x first-pass claims (r2 0.93).
- **F50** (medium) Restated fields are 23% of first-pass claims and 30% of findings. Record `summary` 83 claims 19.3% defective, `sourcing_note` 101 claims 18.8%. Fix: `entry_record.py` builds the record summary from its section's first sentence, `sourcing_note` shrinks (F40). 19 to 24 USD a week.
- **F51** (medium) Audit main agent: 81 USD, 1,156 calls, 98% single-tool. Fix: one tool print per truth finding. About 11 USD.
- **F52** (medium) Audit truth passes: 847 of 3,636 claims already read ok twice with a cached page, 1.2% defects against 5.4%. Fix: `claim_ledger.py --truth` skips them. 11 to 13 USD an audit, up to ten small defects lost.
- **F53** (medium) Verifier definition is 59,879 chars, about 2.1 USD a fire over 19 passes. Halving saves 11 to 12 USD a week. Needs a replayed first pass.
- **F54** (high) Compaction fails open on a new model id: 12-23 main peaked at 755K. Fix: a top-level compaction window fallback in `.claude/settings.json`.
- **F55** (info) v4.152 sweep rule: 3,671 reads dropped, 16 truth findings lost (0.44%). Keep. In audits spend the freed budget on re-reading the last fixes.
- **F56** (info) Volume: notable entries are 42% of claims. A 30% cut needs about 20% fewer claims.
- **F57** (low) Scope file `_dump` repeats passages and ids (0.25 USD a fire). The retro digest should print cost per first-pass claim.

### From the L5 replay agents (return messages, analysis pending in `lanes/L5.md`)
- **F58** (high, miss candidate) ZeroTier vendor intrusion, notice timed 12-25T01:00Z, before the 03:55Z fire. Not in the store.
- **F59** (high, miss candidate) Mass exploitation of WordPress file-upload plugins (Censys 12-23). `censys-blog` feed stale since 12-18, the blog has newer posts.
- **F60** (high) Revision watch does not watch the vendor pages the critical SEPPmail entry cites (`revision_watch.watched()` False for all three). Sent to set B.
- **F61** (lead) authentik forward-auth bypass of 11-25, critical identity flaw, not in the store.
- **F62** (lead) amendes.gouv.fr reopen condition met. Swiss pharmacies McDrogerie.ch and Benu.ch.
- **F63** (medium) `tools/claim.py` `prior_drops()` matches only the claim key and CVE ids, so an entity-keyed claim never prints an earlier borderline drop. Sent to set C.

### From L5 (discovery completeness), report `lanes/L5.md`, source commands `scratch/L5/edits.sh`
- **F64** (high, open miss) MongoDB Ops Manager CVE-2026-155101: the 12-24 fire dropped it as "patch cycle" although its own S1 note says pre-auth Global Owner takeover with default self-registration. Still missing.
- **F65** (high) Repeated wrong drop: 9 of 39 critical or high entries were dropped first and published later (Mirth, Ivanti ITSM, ServiceNow, Keycloak, Samba, FortiWeb, Cacti, Trellix, NetScaler). Median delay 76 h against 28.6 h. Fix: Phase 2 item 8, a drop of an unauthenticated flaw on an edge, mail, identity or management product names the precondition that stops it. Gate WARN limited to unauthenticated 9.0+ flaws.
- **F58 resolved** ZeroTier was a timing gap: vendor notice 01:00Z, fire probe 03:55Z, first carriers 07:30Z. Proposed: an RSS record for Hacker News incident titles (likely, not proven). Next fire picks it up.
- **F66** (info) Latency: adjusted median 28.8 h from first public report to `discovered_at` (39 critical or high entries, 12 criticals the same). The daily schedule explains 20 of 39. 53% of delay hours fall after the first available slot. No fire ran on 12-08 or 12-09 (72 h gap, no recorded cause).
- **F67** (high) SEPPmail critical entry needs an update record (only 15.1.2.2 closes the flaw).
- **F59 resolved** Censys WordPress campaign is `notable` and short, not high. `censys-blog` feed stale, probe fix proposed.
- **F62 resolved** amendes.gouv.fr reopens as `routine`. Other S4 items stay dropped. **F61** authentik was never seen, now too old, no action.
- **F68** Sources: 376 of 389 relevant, 9 unsolved. Reader pool out of credit since 12-24. 12 exact edits proposed (4 to `webfetch`, `censys-blog` and `binarly-blog` health commands, demote `schneier`, `cert-pl` to standard, swap the two watchtowr tiers, HN record). `parlament-ch-odata` 403 since 12-24, `api.openparldata.ch` reads: add as fallback in the recipe. F10's watchtowr lead was wrong (4 entries cite it).

## Decisions

(L1 and L5 pending. Decisions on L2, L3, L4, L6, L8, L9, L10 taken 2026-12-25T13:05Z.)

| Finding | Decision | Reason or condition |
|---|---|---|
| F1, F2, F3, F7 | operator action | Workflow files, the repo token cannot push them. Patch in `operator-workflow.patch.md`. |
| F4 | no action | Informational. |
| F5 | defer | Reopen when a merge push fails without retry or a third near-simultaneous push is cancelled. |
| F6 | ship (set C) | Add a build smoke to the publish path if the gate lacks one and it costs no tokens. |
| F8, F18 over-length | defer | Past content is not reworked here. Reopen if the operator orders a trim wave. |
| F9, F10, F13 | to L5 analyst | Source health. |
| F11 | operator question | Changes the audit's scope under the 2026-10-19 audit budget directive. |
| F12 | ship (set C) | Backlog row for the next fire plus one revision-watch sentence. This session writes no changelog record. |
| F14, F15 | ship (sets C, E) | Dispose per the L3 table, audit decides deferrals older than 14 days, repeats judged on defect counts. |
| F16 | watch | Audit item 16 watches first-pass modality counts after v4.154 and this review. |
| F17 | reject | 1 defect in 54 unread fixes. No extra pass. |
| F19, F22, F23, F25, F26 | ship (set E) | Composer and verifier rules. |
| F20, F21 | ship (set D) | Site order and JSON fields. |
| F22 WARN, F24 | ship (set C) | Gate warnings. |
| F27, F36 CLAUDE.md part | operator action | `CLAUDE.md` is the operator's file. Proposal file. |
| F28, F30, F32, F33, F35, F36 rest | ship (set E) | |
| F29 | operator question | The 20-spawn cap was an operator directive. |
| F31 | ship low-risk set (E), defer medium-risk set | Reopen the medium set after four fires show no rise in first-pass findings. |
| F34 | ship the audit-paragraph move (E), defer the recipe catalogue | Catalogue move needs a `plan_sweep.py` design. Reopen at the next review. |
| F38, F39A, F40 | ship (sets C, E) | |
| F39B | ship as trial if its replay surfaces the source words for at least half of past modality defects | Exit rule: drop if the restating-field rate stays above 10% after five fires. |
| F41, F44, F45 | ship (set C) | |
| F42 | defer | Retire the hedge list once the F39B sheet has run five fires. |
| F43 | keep | Double-CLEAN stays whole. |
| F37 | ship (sets A, B, C, E) | `scope_exclusions`, empty default, one dimension. |
| F46, F48 | ship (sets B, E) | |
| F47, F49 | design constraints | The map boosts and never excludes. KEV is the outside check in the audit review. |
| Threat map | ship all three stages (sets A, B, D, E) | The operator asked for the loop. `attack_surface` is the organization-provided input, old `watchlist` form stays accepted. Exit rule from L10 stage three stays. |
| F50 | ship (set C, E) | Record summary derived from the section's first sentence. |
| F51 | defer | Reopen after the 12-27 audit shows what the v4.149 locators did to the call count. |
| F11 + F52 + F55 | operator question | One audit-scope proposal: skip twice-read settled claims and spend the budget on never-audited Jul to Sep high and critical entries and on re-reading the last fixes. |
| F53 | defer | Needs a session that replays a past first pass against the trimmed definition. F34's paragraph move ships now. |
| F54 | operator action | `.claude/settings.json` is harness configuration. Written up, not edited here. |
| F56 | info | Feeds the scoping proposal. |
| F57 | ship (set C) | |
| F60 | ship (set B) | Watch first-party pages of critical and high entries. |
| F64, F67, F58, F59, F62 | ship as backlog rows (set S) | This session writes no entries. The next fire publishes them from `state/coverage_backlog.md`. |
| F65 | ship (sets E, C) | Top finding of the review: the composer drops high-severity unauthenticated flaws on generic reasons. |
| F66 | operator information | Cadence is the operator's. A second daily fire would cut the 28.8 h median. The 12-08 and 12-09 gap has no recorded cause. |
| F68, F9, F10, F13 | ship (set S) | Source edits through `state_edit.py`, parliament fallback in `fetch_source.py`. |
| F61 | no action | Too old under PD-7. |

## Fix plan

Status 12:45Z: wave 1 implementers A, B, C, D running, E wave 1 returned (`impl/E.md`). E needs from C: summary derivation in `entry_record.py add` (blocking, same commit), four claim kinds accepted, lint on. `README.md:259` stale line for the integration agent. Operator proposal `operator-claude-md.proposal.md` written (28,337 to 7,581 chars).


File sets (disjoint). Wave 1 in parallel, wave 2 after the APIs exist.
- **A profile and scoping**: `config/org-profile.yaml`, `tools/compose_prompts.py`, new `tools/scope_rules.py` + test, `tools/coverage_lookup.py` + test, `docs/customization.md`.
- **B threat map**: new `site/product_classes.yaml`, `site/threat_map_model.py`, `tools/threat_map.py` + test, `tools/plan_sweep.py` + test, `tools/revision_watch.py` + test, `docs/pipeline.md`, `docs/architecture.md`.
- **C gate and tools**: `tools/check_run.py`, `fire_review.py`, `run_record.py`, `findings_close.py`, `retro.py`, `publish_run.py`, `run_summary.py`, `claim_ledger.py`, `test_prompt_commands.py`, their tests, `state/coverage_backlog.md`.
- **D site**: `site/build.py`, site JS and templates, `site/test_build.py`, `llms.txt`. Wave 2: `/threat-map/` page and `data/threat-map.json`.
- **E prompts** (after A, B, C report): `prompts/*.md` except CHANGELOG, `.claude/agents/*.md`, `.claude/memory/*`, `.claude/rules/prompt-editing.md`, `docs/routines.md`, `docs/operating.md`.
- **Integration**: banners, `prompts/CHANGELOG.md`, compose, retro disposes. Then cold review, gate, commit.

Status 12:50Z: D wave 1 returned (`impl/D.md`): fires with rows out of priority order 26 of 39 to 0, criticals of 12-25 from rows 13 and 14 to rows 1 and 2, `briefbook.json` 4.80 MB to 5.20 MB with `guidance`, 993 checks pass, build 1 min 46 s. D wave 2 (threat map page, `site/README.md` lines 175 and 177) waits for B. All four replay domains returned, L5 analyst running. F63 and the doc lines routed to C and B.
Status 12:58Z: A returned (`impl/A.md`). `scope_exclusions` and `attack_surface` ship empty, rendered blocks byte-identical. Replay equals L9: 24 of 435 items, 8 of 76 entries, 590 of 11,168 claims. Six sample rules in `scratch/A/six-rules.yaml`. Decision: a rule never applies to any critical, nor to an exploited high (sent back to A). Routed: build.py strips `ATTACK-SURFACE:PRIVATE` markers on `/about/` (D wave 2), audit sampling item for `scope:` drops (E wave 2), `docs/architecture.md` names both blocks (B), CLAUDE.md command table line (operator proposal).
Status 13:00Z: B returned (`impl/B.md`). Threat map model, tool (19 tests), 25 product classes (983 of 1,014 product keys classed), headline watch from the map (13 distinct names before, 28 after over six fires), scope marks, revision watch now reads vendor pages cited by active critical and high entries (20 to 28 more pages a fire, F60), digest about 235 tokens. Limits stated: no recall gain shown, 73% of actor-bearing entries name none of the top 15. Routed to C: `state/threat_map.json` in `FIXED_PATHS` and gate validation. D wave 2 started (page, JSON, privacy strip). E wave 2 waits for C and gets: PD-7 lookback for watch names, S1 mission "when it ran", scope and map prose, audit items, sheet wiring if C's replay reaches one half, the S2 event line (retro 12-02T1823Z#R8).
Status 13:10Z: C returned (`impl/C.md`). All 35 tool suites and `site/test_build.py` pass, `check_run.py --all` 36 pass, 0 warn, 0 fail, 30 acknowledged. `fire_review.py` now matches the run record (12-24: 43 truth, 18 editorial). Four run-scope gate warnings active from v4.157 (`REVIEW_2026_12_25_FROM`). Responder-kind warning 21 of 25 right. Summary derived in `add`, `apply`, `amend` (20 of 23 past record claims would go). Scope files 13.5 to 15.9% smaller. `claim.py` prints prior drops on 2 of 25 claims. Build smoke in `push` adds 105 s. Lint on, no tag left. Java4Shell backlog row open.
Decision F39B: wire the sheet as a five-fire trial that replaces the hedge list. Evidence: 33 of 69 strict over 12 fires (48%), 21 of 37 on the last three (57%), against the hedge list's 1 hit in 40 flags outside its tuning fires. Cost 13 to 20K tokens. Exit rule in audit item 16. F42 thereby ships (hedge list retired from the prompt).
E wave 2 started. Version v4.157.
Status 13:25Z: E wave 2 returned (all nine items, bytes: cti-run 175,488 to 164,781, verification 15,436 to 6,777, cti-verification 59,879 to 57,997, MEMORY 10,702 to 5,806, quality-audit 73,662 to 77,258). D wave 2 returned: `/threat-map/` (156 KB) and `data/threat-map.json` (71 KB), 1,039 site checks pass, build 1 min 15 s, zero warnings. Private surface: map built without it, snapshot trend left out (confirmed). Open follow-ups running: C (retire hedge print, sheet metric in `fire_review.py`), B (watch yield in `review`, doc lines). Then integration (`spawn.I.md`), cold review (`spawn.R.md`), gate, commit.
Status 13:35Z: C and E follow-ups returned. Hedge list removed from `claim_ledger.py`. Sheet exit rule is comparative (restating fields at or below the other claims' rate over five trial fires, baseline 13.5% against 8.5%), sheet file `sheet.md`. B follow-up returned: headline watch baseline yield is 180 headlines, 5 items, 1 entry record over 17 fires (12-11 to 12-25), and 65 headlines, 1 item, 0 records for 12-20 to 12-25. The new name selection has not run yet. `threat_map.py review` prints the yield from the research agents' `discovery_trace`. Open for E: `cti-research.md` S3 traces open with "first seen at: Active-threat press watch". L5 report file landed, hand-back pending.
Status 13:45Z: all ten lanes returned. Replay directory deleted by L5. Wave 3: set S (sources, backlog rows, parliament fallback), E (drop-reason rule, S3 trace line), C (drop-reason gate WARN).
Status 14:00Z: E wave 3 returned (precondition rule in Phase 2 item 8, replaces "no count to hit, none to cut to", S3 trace opening). C wave 3 returned: `drop-reasons` WARN flags 12 of 232 drop lines over 15 fires, MongoDB among them, 4 of the 9 known wrong drops in window (precision 5 of 12 known wrong, the other 7 unproven). E wave 4 started (research-side patch-cycle drop, fix texts). S running.
Status 14:15Z: S returned (`impl/S.md`): 12 source edits applied, parliament fallback live (9 affairs, PUBLICA answer found), five backlog rows open (MongoDB, ZeroTier, SEPPmail, Censys WordPress, amendes.gouv.fr), all suites pass. E wave 4 returned (research-side drop gap closed in `cti-research.md` and the S1 mission, five fix rows in `check-run-fixes.md`). Final prompt bytes: cti-run 175,488 to 165,403, quality-audit 73,662 to 77,242, cti-research 66,882 to 67,979, check-run-fixes 17,836 to 19,345. Integration and cold review spawned in parallel.
Status 14:25Z: integration returned (`impl/I.md`). Banners v4.157, CHANGELOG head entry 106 lines, 20 retro dispositions (8 adopted, 11 rejected, 1 re-deferred, 6 stay deferred) in `retros/dispositions/session_01L6RbRT2QeEauGKTr7kDpoJ.yaml` (must be staged). `check_run.py --all` 36 pass, 0 warn, 0 fail, 30 acknowledged. Open: `CLAUDE.md:27` names the retired hedge list (added to the operator proposal). Retro 12-10#R5 (parliament essential) reopen condition may be met through the fallback: left deferred for the audit. Cold review running.
Status 14:40Z: cold review round 1 returned (`impl/R.md`): no blocker, 4 major, 8 minor. Major: (1) the drop-reason rule's automatic pass widened PD-11 (b), (2) the threat map paragraph admitted on a row match, (3) a site build failure in `push` committed nothing even with `--accept-warnings`, (4) `BUILD_MAX` equal to the Bash timeout. All 12 sent back to their owners (E: 1, 2, 3 text, 10. C: 3, 4, 5, 6, 9, 11. B: 7, 8. A: 12). Decision on (1): the rule covers control-giving unauthenticated flaws only, and without a named precondition the composer judges against (b)'s own-mechanics test and names the failing part. No automatic pass. Then: CHANGELOG aligned, review round 2 (same reviewer), gate, report, commit.
Status 15:00Z: review round 1 fixes in. E: Phase 2 item 8 rewritten (control-giving flaws, no automatic pass), threat map paragraph rewritten, publish sentence, staging list. C: failed build exit 4 and `--accept-warnings` commits, `BUILD_MAX` 420, `scope:` pattern, both CVEs named, clean first pass counts, registry summaries on the sheet, generic list reduced. Drop-reasons replay now 9 of 232 lines, 5 known wrong drops (NetScaler, Ivanti ITSM, Keycloak, ServiceNow, MongoDB). B: failed searches keep their lookback. R item 8 rejected with evidence (`failed_sweeps` already writes the notice, new test). A: em dash fixed. `check_run.py --all` 36 pass, 0 warn, 0 fail. Integration aligning the CHANGELOG. Review round 2 running.
Status 15:25Z: CHANGELOG aligned (107 lines). Review round 2 returned: all four majors fixed, CHANGELOG sound, reviewer withdrew its round 1 item 8. New minors: `_PRECONDITION_RE` too lenient (`check_run.py:6498`), typo at `:6561`, `fire_review.py` counts a stalled first pass as clean, one prompt sentence on when to go to `--accept-warnings`. Sent to C and E (round 3, final). Report draft running. Scratch pruned to 1.2 MB (test repos, artifact copies and ignored text files removed).
Status 15:50Z: review round 3 fixes in (C: precondition matcher, typo, closed-shard rule. E: one sentence). Drop-reasons replay unchanged at 9 of 232, 5 known wrong. Gate (`scratch/G/`): `compose_prompts.py --check` in sync, `state_edit.py check` canonical, `check_run.py --all` 36 pass, 0 warn, 0 fail, 30 acknowledged, `site/build.py` exit 0 with no warning. Report `docs/audits/2026-12-25-platform-review.md` written (round 2 line filled by the commander). Memory note `operator-directive-2026-12-25-threat-map.md` added. Next: commit, push, confirm merge.

## Final state of every finding

Shipped in v4.157: F6, F12 (backlog row and watch sentence), F14, F15, F19 to F26, F28, F30, F31 (low-risk set), F32, F33, F34 (paragraph move), F35, F36 (prompt part), F37, F38, F39A, F39B (trial), F40, F41, F42 (hedge list retired), F44, F45, F46, F48, F50, F57, F60, F63, F65, F68, the threat map (all three stages), and backlog rows for F58, F59, F62, F64, F67.
Operator actions (written up in the report section 7): F1, F2, F3, F7 (workflow patch), F27 and the `CLAUDE.md` part of F36 (proposal file), F54 (settings line), F11 + F52 + F55 and F29 (audit scope and spawn budget), F66 (cadence), scoping values and attack surface.
Deferred with condition: F5 (a merge push fails without retry), F8 and F18 over-length (operator orders a trim wave), F31 medium-risk set (four fires without a rise in first-pass findings), F34 recipe catalogue (next review, needs a `plan_sweep.py` design), F51 (after the 12-27 audit shows the v4.149 locators' effect), F53 (a session that replays a first pass against a trimmed verifier definition).
Rejected with evidence: F17 (1 defect in 54 unread fixes), the theme, region and sector exclusion dimensions (19 matches, 1 published entry, a false match), a ZeroTier status source (L5), the "named term not on cited page" list (24 flags, 3 hits), reviewer item 8 of round 1 (already handled at base, new test).
No action: F4, F43, F47, F49, F56 (information or design constraints), F9, F10, F13 (resolved through F68), F16 (watch item in audit item 16), F61 (too old).
