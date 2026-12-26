# Architecture challenge 2026-12-26: commander ledger

Program: `prompts/architecture-challenge.md` v4.162. Branch: `claude/loving-gauss-q4tig1` (session-assigned, stands in for `claude/architecture-challenge-<id>`).
Clock at start: 2026-12-26 14:15Z Sat. Last fire 2026-12-26T0355Z-intel. Next fire 03:55Z Sun, audit Sun 14:05Z. Never push inside those windows.

## Lanes

| Lane | Brief | Status | Verdict |
|---|---|---|---|
| steps (Phase 1) | spawn.steps.md | done (75 steps) | |
| A direction | spawn.A.md | returned | holds with changes |
| B collection | spawn.B.md | returned | holds with changes |
| C triage | spawn.C.md | returned | holds with changes |
| D tradecraft | spawn.D.md | returned | holds with changes |
| E vuln layer | spawn.E.md | returned | holds with changes |
| F verification | spawn.F.md | returned | holds with changes |
| G dissemination | spawn.G.md | returned | holds with changes |
| H feedback | spawn.H.md | returned | holds with changes |
| I operations | spawn.I.md | returned | holds with changes |
| J crosswalk | spawn.J.md | returned, reconcile owed after A-I,K | holds with changes |
| K outside view | spawn.K.md | returned | holds with changes |
| cold (Phase 3) | spawn.cold.md | pending | |

## Findings

(ids F1.. added as lanes return)

## Decisions

- 14:23Z: step ledger stands (75 steps, three mark lists). Lanes A to I spawned in parallel, J and K a few minutes earlier. Next: collect returns into Findings, send J the reconcile message, then the cold lane (Phase 3) gets ranked findings plus the records they speak against, without the commander's view.
- Cost facts from the step ledger for the report: fire 12-24 $50.84 / 99 min, fire 12-26 $60.75 / 139 min. Verifier passes 42% / 60% of cost. Audit 12-20 $202.29.
- steps lane returned. Fires against prompts: (1) 0 of 8 verifier loops since 12-20 ended on two consecutive CLEAN (6 left early on a CLEAN fix-check, 2 on NEEDS_FIXES), although P:852 states double CLEAN as the norm. (2) 12-26 dropped CVE-2026-112890 (InfoScale) without a borderline-drop line or triage.json row. (3) 12-24 dropped MongoDB Ops Manager as "patch cycle" (ADR 0028 came a day later). (4) 72 to 83% of main-agent calls used a single tool, against guard 11. Lane did not run test suites.
- Lanes have no Agent tool. Lane C asked the commander to spawn its two blind gate readers (C/spawn.reader.md, outputs C/reader1.md sonnet and C/reader2.md opus). Spawned unchanged. Other lanes may ask the same.

### Lane J return (unreconciled)
- J1 exports always TLP:WHITE / MISP all communities (`site/stix_model.py:173`, `site/misp_model.py:200`), ignores closed_sources and deployment. Matters on private instance. Operator question vs ADR 0007 (label, not filter).
- J2 prompt injection held by instruction only (ADR 0038 "enforces nothing"). Proposal: push stops on undeclared changes to tools/prompts/.claude/.github. Lane F owns depth.
- J3 CVSS score without version: 144 of 222 scored entries name a version (32 of 50 since 12-07). `tools/check_run.py:2266`.
- J4 no reader feedback channel (only 404 page link `site/build.py:15362`), `threat-model/requirements/` empty. Lane H owns.
- J5 likelihood words undefined: 117 sentences. Lane D owns.
- J6 STIX `/stix/recent.json` INVALID per OASIS validator. Cause: `state_edit.py cve --source` accepts any string, 2 of 1,978 rows hold an entry id as URL (CVE-2026-149358, CVE-2026-145459).
- J7 timeliness weak: median 28.6 h over 28 critical/high since 12-12 (lanes B, I).
- Measured: 509/509 rated, 80% B2 or A2. EPSS on 52 of 877 CVE rows, undated. ATT&CK pin current. PyMISP loads newest event.
- Reporting duties: ISG 74a-h 24 h to BACS, CSV Art.16 14 days, FADP Art.24. Judgment: no field needed.
- Set aside by decision: IOCs 0001, TLP 0007, strategic 0015, TAXII (operator 2026-08-29, no ADR). Named and left: CSAF/VEX/OSV export, CPE/purl, D3FEND, SSVC outcome.
- Not verified: ISO 5.7 from one vendor summary, AJP-2.1 and PHIA originals unread, CTI-CMM 4 of 11 domains, OWASP 4 of 10.

### Lane A return
- Measured: 0 PIRs, 0 RFIs, 0 scenarios, 1 event in `threat-model/`. Real standing questions live in `prompts/research-missions.md` (no owner/priority/review date, changed by agent sessions 5x since 12-19, vs ADR 0034 "agents never write requirements"). Arrows run store to model: all 26 watched names were in the store first. Headline watch: 17 fires, 172 headlines, 5 items, 1 entry record. 0 of 1,315 entries carry `requirements`. 56 of 121 December entries carry neither Swiss region nor public-sector tag. Filled fixture changes 99 of 2,084 prompt lines, S2 source list identical.
- A1 fires guess the estate against ADR 0030: 10 of 81 December CVE drop lines lean on "no Swiss use known", 2 published later (ServiceNow CVE-2026-138442 high/exploited ~60 h late, Movable Type). Seen again 12-26 (imperia). P3: ban guessed non-use as drop reason, only `scope:<rule>`. Cost: one gate pattern, one sentence. Test: replay the 10 drops.
- A2 no stated question or admission reason behind an entry. 6 policy topics swept every fire, 0 policy entries in December, no tool reports. P2: triage.json publish rows get PD-11 test + PIR id.
- A3 47 of 379 drop lines reopen on a Swiss deployment/use, no tool detects, profile change reopens nothing.
- A4 profile does not reach sources (376 records no region). Instances only. P5.
- A5 "asked" means printed, not searched: `tools/threat_model.py:174`.
- A6 home region exact tag `site/threat_landscape.py:320,:420`. Instances only.
- P1 at most six operator-owned PIRs replacing mission questions and policy_watch (pilot: 41 of 121 entries unmatched by 5 draft PIRs, 10 high). P4 PIR terms replace rising/rotating watch names (0 items).
- Operator question: will you write/approve 3 to 6 PIRs? If not, PIR/RFI machinery is unused weight.

### Lane K return
- Events: E1 NemesIIS CVE-2026-142748, E2 PLUME CASTLE, E3 Ivanti cloud ITSM. Comparators CERT-FR, CISA, NCSC.ch, CCB, Microsoft, Unit 42, GTIG, OpenCVE, MISP feeds. OpenCTI from docs only, Talos 403.
- Measured: first signal to live E1 36 h, E2 21 h, E3 26 h. NCSC.ch had E1 29.4 h earlier. Against NCSC.ch on 18 critical/high since 11-26: first in 10 by discovered_at (median 2.6 h earlier). On 8 critical by live time first in 4, median 4.4 h later. Late >24 h: 5 of 18 (3 in the 72 h no-fire gap 12-07 to 12-10). CERT-FR: all 8 alerts ALE-018..025 have an entry.
- K1 joined state is the real strength: E1 folds 58 sources into 520 words, carried the 12-24 Hyper-V offering gap none of 7 comparator pages has.
- K2 entries do not point to ready material (YARA, hunting queries, MISP event): grep 0 hits. ADR 0001 bars content, not pointer. P1: `offers` label per source replacing prose paraphrase of vendor queries.
- K3 Triage line missing at the top: 0 of 12 critical, 7 of 33 high since 11-26. E1 has such sentences inside Detection, `triage` field empty. P2: move them.
- K4 action gaps: E1 no fixed build for .NET 3.5 / 4.6.2-4.7.2 (CERT-FR lists all). E2 omits GTIG's secret rotation.
- K5 relevance shows in 1 of 3 events. Computed layer untestable: `config/org-profile.yaml:126,:215` empty.
- K6 home CERT named in 8 of 20 matching entries. P3 link its post.
- K7 a drop can be invisible: `vuln.py history CVE-2026-151113` says no drop, `runs/2026-12-18/2026-12-18T0355Z-intel.md:1904` dropped it without CVE id. P4: id in each drop line.
- Build around (judgment): the current state of a finding for one constituency and the decision about it, including what was left out. Reliability of the daily fire before a second fire.

### Lane H return
- Measured. Latency: platform prints 28.8 h (`tools/fire_review.py:262`) but 0 of 1,315 `event_date` values carry a time, so it only means "the day after". From CVE record timestamps median 12.8 h (n=26 critical/high since 11-27, excl. no-CVE and >168 h), 11 of 26 over a day. Misses since 11-26: 0 of 20 NCSC-NL H/H and CERT-EU advisories absent. KEV 46 of 62 covered, 2 mention-only, 14 not covered (relevance not judged). No reference set for incidents/campaigns. Residual error 32 of 434 audited entries (7.4%) held a factual error (per entry, hand sum of 8 audit reports, not random). Acted on: not computable. Suggestions since 12-02: 195 made, 139 adopted, 45 rejected, 6 deferred, 5 open. Median 1.7 h to decision. Of 24 self-numbers, 12 drove a decision, 10 none, 1 misleads.
- H1 no reader can change a fire. Only invitation on 404 page (`site/build.py:15362`). 2 outside issues in 8 months, #7 a false malware alarm addressed to "@claude" (abuse case). Proposal: per-entry prefilled issue link, read by one tool call, lead only. Free today: operator row in `state/coverage_backlog.md` (`prompts/cti-run.md:305`).
- H2 the cadence question to the operator rests on the 28.8 h figure (`docs/audits/2026-12-25-platform-review.md:346`), which cannot show an hour-level gain.
- H3 error rate only in report prose, `/ops/` leads with activity. Proposal: weekly `state/outcomes.json` + four tiles, replacing clean-rate, stall, fetch-failure, duration tiles, fetch heatmap, bridge panel, bridge_uses, three fetch counters, event_date median.
- H4 adopted changes are not measured. First-pass truth findings per 100 claims weeks 45-52: 4.4, 5.6, 5.6, 6.1, 7.5, 8.7, 8.8, 12.0 (verifiers also got stricter). Proposal: an adopted change names the metric it should move, checked after five fires.
- H5 the loop lost its engine 12-25: review sessions made 174 of 184 final decisions, now disabled (`prompts/CHANGELOG.md:430-438`). Audit inherits ~40 suggestions/week at median 153 USD a run. Proposal: cap three ranked suggestions a fire.
- H6 one operator recommendation ("non-adversarial items") stands in all 11 reports since 10-11. Proposal: expire after three reports with a stated default.

### Lane D return
- Measured (264 entries since 11-01, one rater). Q1: 20 entries, 290 sentences: source 80%, marked inference 4%, unknown 4%, cannot tell 12%. Cannot-tell is 32 of 87 labelled-line sentences (37%) vs 3 of 203 in narrative. Q2: no yardstick, 9 of 42 likelihood uses have no owner. Q3: B2 43% + A2 43% = 86%, credibility 2 in 87%. Corrected share A2 20%, B2 15%, B3 17% (rating does not predict correction). 0 of 50 corrections touched rating. Q4 holds, 32 of 81 `attributed-to` edges without note. Q5: random 90 of 287 corrections: 65 (72%) entry says what its page does not, 13 metadata, 9 overtaken, 3 (3%) source wrong (2 of those multi-source). 59% of entries ship single-source. Sourcing main drop reason in ~36 of 434 lines since 11-15, 4 published later, none shown false.
- D1 platform advice stands under a source's citation or none (`prompts/cti-run.md:557` marks inference by position). Example `entries/2026-11-20/usi-lugano-online-forms-vulnerability-exploited.md:87`. Of 10 cited pages, 2 lack the advice, 2 part. Proposal: own step opens with "Derived:", replaces position rule. Test: recompose 20, two cold readers, cannot-tell under 3%.
- D2 trust labels conflict: 85 of 108 `multi-source` entries carry credibility 2 "not independently confirmed". Gate checks only the reverse (`tools/check_run.py:4791`). `confidence` undefined (`docs/pipeline.md:214`). Proposal: one basis value (who looked at the decisive claim) replacing `confidence` and `multi-source`, or smaller: gate FAILs multi-source + credibility 2.
- D3 error class is paraphrase not bad sources (72% vs 3%). F3/F4/F13/F14 = 1,241 of 2,387 verifier findings since 11-15.
- D4 one hold against carve-out: `runs/2026-12-17/2026-12-17T0355Z-intel.md:2355` FileMaker "KEV listing only". Proposal: first-hand single source (owner, authority, victim) is a label, never a drop reason.
- D5 gate notes a likelihood word without an owner, own estimates use ICD 203 terms.
- Operator questions: (a) Admiralty (ADR 0010) keep in data, off the reader's first line? (b) Two-source rule (ADR 0002): evidence does not speak against it, aim effort at paraphrase.

### Lane C return
- Measured. Replay of 30 candidates (seed 20261226, two blind readers): readers agree with each other 26 of 30 (kappa 0.59), with the fire 19 and 23 of 30. Neither dropped any of 15 published. They would publish 11 and 7 of the 15 dropped. Priority agreement 13 of 22. Drop regret: 30 dropped CVEs later got a first entry, in 24 entries (1 critical, 7 high). Deciding facts public on the last drop day in 16 of 24. No live `returned` event yet. False inclusion (30 below high, one judge): 9 change nothing: 4 of 5 incidents, 4 of 11 threat/research, 1 of 14 vulns. SSVC on ten: 6 fit, other 4 exploited but `notable`. 10 of 27 exploited December entries are `notable`. No rule settles anything live (0 leads). A pure "exploited / public exploit / automatable+total" rule would also drop 13 of 64 published (5 high). ADRs 0028 and 0046 hold.
- C1 exposure has no yardstick: Acronis, Roller, Movable Type, ServiceNow exploited, dropped for no shown Swiss use, then published. P1: one class list from `site/product_classes.yaml` replaces three differing product lists. Half a day. Test: replay 74 December CVE drop lines. (Joins A1.)
- C2 written gate looser than practice. PD-11 is 1,075 words (`prompts/cti-run.md:86-107`), grown over ~12 releases. Both readers read item 8 as a reason to publish though 0028 says it does not widen the gate. P2: four tests each with a "not when" line and minimum evidence for "exploited", replacing calibration and breach-gate paragraphs and (b) examples, 600 words max. Test: same cards, two new readers, 26 of 30 against the fire.
- C3 incident floor (`cti-run.md:615`) contradicts "only for awareness: drop" (`:100`). 22 of 23 routine incidents since 11-01 have no action. P3 operator question (v4.79 chose the opposite): a dated one-line list replaces these entries.
- C4 most drops cannot come back: 298 of 378 December drop lines carry no CVE. Backfilled drops return only on exploitation (`tools/vuln_history.py:119`), a drop already exploited never returns (`:121`). P4: typed reopen condition replaces free "Reopen on" text. (Joins K7, A3.)
- C5 27 of 74 CVE drop lines rest on missing exploitation or patch cycle alone, all predate v4.157: watch.

### Lane F return
- Measured. Residual error: 25 seeded claims from 25 of 45 critical/high entries since 11-26: 23 supported, 2 partly, 0 unsupported, 0 contradicted. Any defect 1-26% (95%), unsupported/contradicted up to ~14%. Detection lines not sampled. Larger check: 12-13 and 12-20 audits read 1,169 claims on such entries, 23 defects (2.0%), in 4 of 15 and 6 of 20 entries. Loop cost $391 over 20 fires. Per truth finding: pass 1 $0.31, pass 2 $0.86, pass 3 $1.70, pass 5+ $3.51, confirmation $2.90. 32 of 167 passes found nothing (16 cheap fix-checks). Flat cap at 4 saves $85, misses up to 21 truth findings: bad trade. Confirmation holds. Corrections: audit wrote 44 of 45 visible since 11-26, median 995 h after first publication, 107 h after previous record.
- F1 citation rule withholds public fix data. Evidian `entries/2026-12-23/cve-2026-146670-…md:29` says builds need login, CVE record listed five fixed builds, composer declined "CVE record not citable" (`work/2026-12-24T0355Z-intel/iter1.record.json`). Related: F5 APM mitigation, Visual Studio builds for IIS flaw. P1 OPERATOR QUESTION (hard rule): allow the CVE record as corroborating source for fix/workaround only (`tools/check_run.py:196-212`).
- F2 corrections never return to the brief (`docs/pipeline.md:470`, `site/build.py:2812`). Since 10-26, 33 of 73 touched an action, CVE row or priority (22 action or priority). Example JFrog critical. P2 OPERATOR QUESTION (directive 08-28): a correction that moves a task may carry a change line.
- F3 late sweeps find nothing on current Sonnet: passes 3+ re-read 734 unchanged claims, 0 truth defects (older generation 41 in 4,999). P3: drop class-sweep and remediated-entry for already-ok claims from pass 3, double random sample. Saves ~$3-5 a fire. Test five fires.
- F4 unknown publisher invisible: 39 of 139 entries have a primary host outside `sources/sources.json`, 9 critical/high. Forged advisory gets a clean header, verifier checks the claim against the same page.
- F5 text addressing the agent arrives unmarked: local fixture passed `extract_readable` word for word (hidden elements and comments dropped). Only control a prompt sentence (`cti-run.md:45`). P4: header marks `host_known` and `addresses_ai`, ~40 lines, easy to evade.
- F6 open path, no proposal: research agent reads open pages with Bash/Write/Edit under bypass permission mode, merge workflow runs no gate. (Joins J2.)
- Reader trust: 119 of 139 entries B2 or A2.

### Lane G return
- G1 no push reaches a responder, operator push leaves no trace. `docs/pipeline.md:385` and `prompts/cti-run.md:607` name notification hooks, none in the repo. Intel prompt never tells the agent to send. No sent/withheld record for 32 critical findings since 09-01. `feed-signal.xml` items carry no priority (`site/build.py:10722`, `:10782`). P1: `publish_run.py live` prints the text, run record stores sent/withheld/failed. P2: priority in feed title and category, replaces bare "Update:" prefix.
- G2 guidance and tasks do not reach OpenCTI: four guidance lines sit in own STIX extension, pycti reads only its own three extension ids, misp-stix converter lost them. `recent.json` hides 234 Detection lines. `actions[]` in neither STIX nor MISP feed. P3: write both into report `description` plus one MISP text attribute, replaces the extension guidance keys, ~30 lines.
- G3 21% of findings say how to tell a true hit from a false one (40 of 195 since 11-15). No proposal (quota invites invention).
- G4 tasks do not say by when. Of 40: what 40, which systems 40, "now" 3, date 0, who 0. 65% of findings carry a task although empty is the stated normal, one day showed 24. P5: Tasks tab grouped "Today"/"This week", replaces priority headers.
- G5 STIX export invalid since 12-22 (2 errors bundle.json and recent.json). Unchecked source at `tools/state_edit.py:128,:156`. P4: refuse non-http sources. (Same as J6.)
- G6 on a phone "Do now" starts at ~1 screen down on a finding page. P6: swap order.
- G7 Detection lines, 20 sampled: 11 buildable, 6 with a guess, 3 not. Missing most: event/log name on an appliance (5). P7.
- Holds: rendered brief (0006), change line (0042), first screen in ~10 s (judged) but never says whom the site is for. No server (0040). No TAXII (operator 2026-08-29). 458 ATT&CK tags match MISP galaxy.
- Operator question: should an instance send critical findings to its on-call channel by webhook (one config key, one secret, ~2 messages a week)?

### Lane B return
- Measured (12-07 to 12-20, outside lists KEV, Swiss NCSC, CERT-FR, BSI, NCSC-NL, CERT-EU, 7 PSIRT lists). Recall: 36 of 36 core items reached a fire's files, 33 have an entry (92%, one judge on the bar). Missing, all dropped: Exchange CVE-2026-118158 (`runs/2026-12-10/2026-12-10T0355Z-intel.md:2227`), XWiki CVE-2026-152679, Xen Orchestra CVE-2026-91974 (Swiss NCSC advisories with PoC). Signal to discovered_at, 18 items: median 22.2 h, the 9 without drop or pause 9.2 h. Of 635 delay hours: 53% dropped first, 32% daily slot, 15% no fire 12-08/09. Schedule replay 82 CVEs: 03:55 daily live after 12.0 h median, four a day 4.9 h, signal start 1.6 h. But 69% ready by the next Swiss office hour under 03:55 and also under four or six a day. First source of 116 entries: KEV/EUVD 28, press 27, labs 25, CERTs 14, PSIRT 10. `intel/` empty.
- B1 found then dropped. Also PaperCut (dropped 12-12, critical zero-day entry 12-25) and Abacus (supplier to ~570 municipalities, drop lines in 4 fires, published by audit 12-20 despite PD-11(c)).
- B2 v4.157 drop warning catches about half: replay on 9 core items warns at first drop for 5, later for 2, never for Samba and XWiki. Skips incidents, runs after writing. P1: run the drop check in Phase 2. "Dropped before", "same as X", "no known deployment here" stop counting. Home-CERT items and home-supplier incidents need the failing PD-11 clause named. Replaces the late warning. ~$10 a week max. Test: replay 16 drop lines.
- B3 a missed day is silent, the alarm patch is unapplied (`docs/operator-patches.md`). P3: apply it.
- B4 `news-search` has one engine, Google News (`tools/fetch_source.py:5005`), first source for 7 of ~20 Swiss incident entries, failed almost fully 12-10. P4: Bing News RSS fallback replacing third retry + WebSearch fallback.
- B5 `vuln.py watch` starts no work (ADR 0052 agrees).
- P2: keep one fire at 03:55. With a night duty, a small signal-started fire on exploited flaws replacing the CVE-watch patch, ~$8 each (+11%). Needs overlap lock and a start route.
- Operator questions: (1) does anyone act between 18:00 and 07:00 Swiss time? (2) 14 old CVEs KEV added 12-16 dropped for "no reported use against European public bodies", a test PD-11(b) does not contain. One short batch entry?

### Lane E return
- Trial (22 made-up products added to fixture): 454,175 records, 17,918 rows: 12,272 fixed installed, 2,922 affected, 2,449 cannot tell, 275 not affected. 12 advisories. Name sample 148 records: exact 44 of 44 right. Near misses 94 of 104 right, 7 missed, 3 unclear.
- E1 LIVE: the CVE page shows another product's fix. `site/build.py:6026` takes `fixed`/`affected` from the newest entry. 18 of 28 multi-entry CVEs have differing fix texts, 6 show the wrong product. CVE-2026-109618 (PHP, KEV, 12 entries) shows Xerox printers. P1: list Fix and Affected per entry with a link, replaces "newest wins".
- E2 a target can lie below a known KEV fix: BIG-IP target 17.5.1.10, entry `2026-10-29/f5-big-ip-php2shell-k000163821-critical-releases` says 17.5.1.11, record names only PHP. P2: join entries by CVE and product id as "cannot tell" rows, replaces `bundles` field (3 of 24 filled).
- E3 41 of 103 BIG-IP "affected" rows false by the record itself: `tools/vuln_engine.py` reads "13.1.0 to *" as all later versions. P3: open range holds only its own branch when the row names a higher one.
- E4 false sentence "names no fixed version": `trim()` in `tools/vuln_sources.py` drops `solutions`, `workarounds`, `configurations` (in 14.5% of 90,720 records). ADR 0045's reason (no such field) is wrong. P4: keep and quote them, new ADR. (Joins F1: public fix data withheld.)
- E5 29 of 52 .NET Framework CVEs on Windows 11 24H2 have no row (exact platform string compare). P5 prefix compare.
- E6 `explain` gives false reasons (`tools/vuln.py:883`), 5,960 Red Hat CVEs in that group.
- E7 smaller: no origin label on agent-written Fix/CVSS/Affected on CVE page. Keycloak 26.4: 75 CVEs name only 26.6, no row (P7 `branch-not-listed`).
- Q3 "not affected" safe only from vendor statement for product+branch, package absent from complete dated list, or vendor condition a person answers with name/date/expiry. Q4: 0 of 12 advisories pass CSAF schema as held, 12 of 12 with full CPE and placeholders. "Cannot tell" shown as `under_investigation` misstates CSAF (P8 remove). No export until an instance asks.
- No proposal adds fire tokens.

### Lane I return
- Measured. Site 382 MiB, 20,143 files, +41 to 56 MiB a month. Checkout 708 MB (94% `work/`). Build 91 s. Fire median 105 min (17 since 12-10), 3.70 USD per new or updated entry, mean 44 USD (13 since 12-14): main 25%, research 28%, first verifier pass 13%, post-fix 28%, confirmation 5%, fix-check 2%. USD per truth defect: first pass 0.31, post-fix 1.84, confirmation 4.47. Filled profile 8 / 23 products: 2 / 10 advisories in first fire (~37 USD once), prompt grows 1%.
- I1 `main` has no outside check, two docs say otherwise: API `rules/branches/main` returns only `deletion` and `non_fast_forward`, `docs/operating.md:45` and `docs/operator-patches.md:23` claim direct pushes are refused. No workflow runs `check_run.py`. P1: merge workflow runs main's own gate (replaces unconditional merge and second gate run `tools/publish_run.py:619`), 1.5-2 min a merge. P2 correct docs.
- I2 `cloud.umami.is/script.js` on every page without a hash. P3 self-host with hash or switch off.
- I3 site hits 1 GB Pages limit in 11 to 16 months. 3,235 single-entry entity pages = 118 MB (31%). P5 index rows.
- I4 audits cost 107, 153, 202 USD in three weeks.
- I5 `source-health.yml:67` installs an unpinned package beside a write token. P4.
- I6 dead scheduler alerts nobody (72 h gap 12-07 to 12-10). Badge after 36 h on landing page, feeds/data silent. Fire-watch patch waits for the operator.
- I7 first cut: post-fix re-reads of claims already read correct twice: 2,093 of 5,788 claims gave 11 of 87 defects (0.53%). The 12-17 study refused this cut at 1.2%. Saves ≤4.40 USD a fire, risks ≤0.85 defects a fire. (Compare F3.)
- Operator question: should fires still merge `tools/`, `site/`, `prompts/`, `.claude/` changes unattended? 11 of 83 intel runs since 10-01 changed a tool or hook.
- Clock note: container clock runs slow against agent durations. Take real time from an HTTP Date header before the push.
- Phase 3: findings.ranked.md R1..R17 written without commander's view. Cold lane spawned.

## Phase 3: cold lane rulings (first batch)
- Survive narrowed: R1 (exploited flaw: "no known use here" never the deciding reason + drop check also in Phase 2. No PD-11 rewrite, no class list), R2 (CVE page per entry, cve-record prints solutions/workarounds, layer keeps fields. Citation exception = operator question), R5 (measure 20 entries under v4.159+ first, then try "Derived:"), R6 (WARN multi-source + cred 2 on new entries, define `confidence`), R7 (push record, priority as feed category, hook sentences. Correction line + webhook = operator questions), R10 (latency from timestamps, audit error count in a field), R11 (apply fire-watch patch), R13 (correct two docs, header marks optional, main rule = operator question. Merge gate trial: v4.159 and v4.161 fail the parent's gate), R14 (URL check + engine fixes now, rest with first instance), R16 (size warning at 700 MiB).
- Survives whole: R17.
- Do not survive: R3 (v4.161 shipped ids first, wait and measure), R4 (v4.152 cut already, 325 once-read claims vs 1,000 in ADR 0024), R8 (Triage half shipped v4.157, pointer rests on two entries), R9 (operator orders 12-04, 12-25), R12 (v4.79 on a real miss), R15 (no own proposal).
- Across the board: old behaviour charged to new rules (one fire on v4.157+), base rates missing (92% of drops stood, 28 of 1,645 CVEs multi-entry), single raters.
- Commander decision: accept all rulings. Keep the gate-agreement number (kappa 0.27 / 0.53 with the fire) as a measurement with a named re-test, not as a proposal. Second batch R18 to R24 sent to the cold lane. Records lane spawned for five drafts (R1, R2, R7, R10/R11, R13).
- Top three for the verdict: (1) R1 narrowed, (2) R2 narrowed, (3) silent failures loud: fire-watch patch, notification record, docs vs main protection.

## Phase 3 second batch and Phase 4
- Cold second batch: R18, R19, R20, R21, R22, R23 survive narrowed, R24 does not (pairs differ, but drop the weekly source-health workflow rather than the fire's sweep). Total 24 findings: 17 survive (16 narrowed), 7 do not.
- Records lane: five drafts in `records/`, all `proposed`, none supersedes. Added facts: `source-health.yml` pushes to `main` directly (ADR 0003 says the merge workflow is the only writer). Audit run records print the error count as a generated sentence, not a field.
- Commander spot checks: API `rules/branches/main` = deletion, non_fast_forward. `docs/operating.md:45` and `docs/operator-patches.md:23` name a `main-protect` ruleset that refuses direct pushes. `source-health.yml:67` unpinned install, `:87` `git push origin main`.
- Report written: `docs/audits/2026-12-26-architecture-challenge.md` (313 lines, cap 400). Report numbering: F1=R2, F2=R1, F3=R11, F4=R7, F5=R13, F6=R10, F7=R5, F8=R6, F9=R14, F10=R17, F11=R16, F12=R18..R23 survivors. Appendix: R3, R4, R8, R9, R12, R15, R24.
- Next: gates (sonnet), commit named paths, push, confirm on main, 20-line message to the operator.
