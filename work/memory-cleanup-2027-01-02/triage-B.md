# Triage, group B (2027-01-02)

Old files are all under `.claude/memory/`. `0034:9` means `docs/adr/0034-*.md` line 9. Verdicts: **E** elsewhere, **L** legacy, **K** keep.

## 1. operator-directive-2026-12-25-threat-model.md

| # | Statement (short) | V | Evidence | New place |
|---|---|---|---|---|
| 1 | Continuous threat mapping, agents keep the landscape, loop improves, fires use it | E | 0034:9 "takes requests for information, upcoming events and own scenarios, is filled by agents and by hand, and keeps improving" | none |
| 2 | Never scan, probe or enumerate; the organization configures it | E | docs/goals.md:34 "Nothing scans, probes or enumerates"; 0030:13; prompts/cti-run.md:351 | none |
| 3 | The name "threat map" became "threat model" | L | Rename done: `threat-model/`, `tools/threat_model.py` | none |
| 4 | Accurate, relevant, custom models, events, actions, RFI, filled by agents and operators, improves | E | 0034:9 | none |
| 5 | Fires do not depend on the cadence, gaps fill by themselves | E | AGENTS.md:7 "multiple fires per day and a single daily fire are equally first-class"; 0035:9,13 | none |
| 6 | A fork personalizes by profile, never gets intel, may publish another way | E | 0036:9 | none |
| 7 | Organization values stay empty in the public profile | E | 0005:23 "these values stay empty"; AGENTS.md "A new config key ships empty" | none |
| 8 | Decision records are kept | E | AGENTS.md:13 "one record per decision"; .claude/rules/decision-records.md | none |
| 9 | The threat model shows everything (operator quote) | E | 0041:9, 0041:13 "The site shows the whole model" | none |
| 10 | Why: relevance follows what presses on the organization, forks carry no findings, decisions get reopened | E | contexts of 0034, 0036 | none |
| 11 | The model directs and explains, never admits, lowers or excludes | E | 0034:13; prompts/cti-run.md:110 "It directs collection and explains relevance" | none |
| 12 | Agents add events and scenarios, requirements are the operator's, no tool changes an operator record | E | threat-model/README.md:27-28 "Your record stays yours", "Agents add events and scenarios, never requirements" | none |
| 13 | An interactive session never fills records into the public example on its own | K | found nowhere else | operator/operator-directive-2026-12-25-threat-model |
| 14 | Never add a publish or visibility flag; the control is what gets committed | E | 0041:13 "The threat model has no `publish` flag" | none |
| 15 | The supplier press watch sends supplier names to Google News | E | threat-model/README.md:32 and the sentence on Google News there | none |
| 16 | Never assume one fire a day, ask `tools/cadence.py` | E | 0035:13 "Every tool asks `tools/cadence.py`" | none |
| 17 | A new top-level path gets a line in the fork manifest | E | AGENTS.md "ALWAYS give a new top-level path a line in `config/fork-manifest.yaml`" | none |
| 18 | A memory file with an operator order is named `operator-directive*` or `decision-*` | L | Replaced by the folder: config/fork-manifest.yaml:168 `memory/operator/` | none |
| 19 | The attack surface replaced the watchlist, filling it is the operator's call | E | 0075; 0030:13; config/org-profile.yaml:97 "Never filled in by a scan or by an agent" | none |
| 20 | The audit applies the exit rules of 0034 | E | prompts/quality-audit.md:174 "Exit rule (`docs/adr/` 0034)" | none |

## 2. operator-directive-2026-12-25-feed-and-vulnerabilities.md

| # | Statement | V | Evidence | New place |
|---|---|---|---|---|
| 1 | Order one: relevant updates only, short and actionable entries | E | 0042:13; 0043:9 quotes "No large walls of text"; AGENTS.md "Every entry is relevant, accurate, actionable and short" | none |
| 2 | Change line, word bounds, grouped by priority | E | 0042, 0043, 0079 | none |
| 3 | No entry rewritten; the audit shortened ten a week until v4.165 | L | 0066 ended all shortening | none |
| 4 | Order two: OpenCVE and a deterministic part | E | 0044, 0045; docs/vulnerability-layer.md:551-569 | none |
| 5 | `vuln.py` computes, OpenCVE not imported, own instance linked, "not affected" only from vendor or person | E | 0044:13; 0045; docs/vulnerability-layer.md:71 | none |
| 6 | In step one no fire read the layer | L | Fires read it since 0046 | none |
| 7 | Open questions stand in the 2026-12-25 review | L | Later review of 2026-12-27; docs/private-deployment.md:265 | none |
| 8 | Order three: deterministic stream, rules, one name, no copy of OpenCVE | E | 0046, 0071, 0072, 0048; docs/vulnerability-layer.md:551-563 | none |
| 9 | Fires get leads from rules; profile rules make advisories; one id per product and vendor | E | 0071, 0072, 0048 | none |
| 10 | Rejected and measured: OpenCVE KB (586 MB, 95 of 6,473), NVD (47 of 893), PoC rule (87 a day) | E | docs/vulnerability-layer.md:569; 0046:21,25; 0048:22 | none |
| 11 | Next: vendor lists and the run between fires | L | Built: 0051, 0052 | none |
| 12 | Microsoft's vendor file measured, not built | E | 0051:21 "Microsoft's monthly files" | none |
| 13 | Write to the bound; conditions and "no workaround" stay | E | tools/word_budget.py:14 "The bound is the number to write to"; prompts/cti-run.md:568 | none |
| 14 | Citations cost no words | E | tools/word_budget.py:4 "A citation costs nothing" | none |
| 15 | Older notes count link text against 550 words | L | 0043 replaced the one bound | none |
| 16 | A computed row never enters the feed | E | 0044:13 "never enters the feed" | none |
| 17 | Only an advisory of a profile rule becomes an entry | L | 0072 also makes entries by rule for exploited flaws in well-known products | none |
| 18 | Foreign record text is rewritten where the self-check refuses it | E | site/cve_stream.py:141-149 (enforced in code) | none |
| 19 | Never say no vulnerability was missed | E | docs/vulnerability-layer.md:494 | none |

## 3. operator-directive-2026-12-26-cve-history-and-advisories.md

| # | Statement | V | Evidence | New place |
|---|---|---|---|---|
| 1 | Order: step three, workflow patches listed for the operator | E | docs/operator-patches.md:3-5 | none |
| 2 | Advisories without triage are researched and written by an agent | E | prompts/computed-advisory.md; 0049, 0072 | none |
| 3 | Leads visible, triage reasons and timeline visible, later relevance | E | 0050:13,15 | none |
| 4 | Names compatible with industry standards | E | docs/vulnerability-layer.md:370-378 | none |
| 5 | One-off review orders (prompts, tools, docs, UI, push) | L | One-off work of one session | none |
| 6 | A rule about own products admits, an agent composes, nobody judges | E | 0072 § Decision; prompts/computed-advisory.md | none |
| 7 | A score alone admits nothing | E | 0072:36 "a score alone admits nothing" | none |
| 8 | A dropped CVE keeps history and returns on a new fact | E | 0050:13,15; AGENTS.md:7 | none |
| 9 | Vendor lists: Red Hat RHEL 9, Atlassian, Palo Alto | E | 0051:13 | none |
| 10 | Watch between fires, applied 2026-12-27, no fire depends on it | E | 0052:13; .github/workflows/cve-watch.yml | none |
| 11 | Standard names are for other tools, never matched on | E | docs/vulnerability-layer.md:378 | none |
| 12 | Workflow change as patch file and step, never into `.github/` | E | docs/operator-patches.md:5 "A Claude session does not change a file under `.github/workflows/`" | none |
| 13 | A drop reason is public text: name the missing fact, no internals | K | "public" is at prompts/cti-run.md:104, "no internals" for a drop reason nowhere | vulnerability-rules-and-leads |
| 14 | The shipped profile names no product; test with `tools/fixtures/` | E | docs/pipeline.md:2253-2255; docs/architecture.md:468 | none |

## 4. operator-directive-2026-12-27-stream-scope-site.md

| # | Statement | V | Evidence | New place |
|---|---|---|---|---|
| 1 | Built lists of v4.165 to v4.167 | L | History; records 0065 to 0077 | none |
| 2 | Not built yet: redesign, documentation layers, security review | L | Built: 0079 to 0081, docs/security.md | none |
| 3 | Brief and decisions under `work/platform-review-2026-12-27/` | L | The folder leaves the tree (0077), records are the lasting source | none |
| 4 | Order: agent sets priority, one stream, rules, ENISA, Microsoft, GitHub, one view | E | 0072:13, 0071, 0073 | none |
| 5 | Order: `work/` keeps 14 days | E | 0077 | none |
| 6 | Order: outages without an attacker are in scope | E | 0065:13 | none |
| 7 | Order: do not trim past entries | E | 0066; prompts/cti-run.md:592 "No record shortens a published entry" | none |
| 8 | Order: GitHub issues are the feedback channel | E | 0070:13 | none |
| 9 | Order: only relevant updates return, 30 days | E | 0067; AGENTS.md changelog rule | none |
| 10 | Order: fires may change tools, the audit reviews | E | 0068; AGENTS.md § Self-evolution | none |
| 11 | Order: notifications come later | E | AGENTS.md:87 "The channel is not in use yet (operator, 2026-12-27)" | none |
| 12 | Order: keep the Google News feed | E | 0069:13 | none |
| 13 | Order: both views simple, elegant, clean, structured, professional | K | 0079 holds the redesign, not these wishes | operator/site-look-and-analytics |
| 14 | Order: publish no details of the analytics report | K | found nowhere else | operator/site-look-and-analytics |
| 15 | Order: tracking with a config switch, time window, external links | E | 0076; docs/analytics.md | none |
| 16 | "Time since your last visit" is strange | E | 0081 | none |
| 17 | Use engineering skills, which model, sub-agents use skills | L | Orders for one build session | none |
| 18 | UX massively improved, no invisible sub pages | K | redesign is 0079; "no page no menu reaches" is in no record, doc or test | operator/site-look-and-analytics |
| 19 | D17, D19, D22, D23 and "not just a safety net" quotes | E | 0072:13-17 | none |
| 20 | Attack surface replaces the watchlist; `surface_hit` | E | 0075 | none |
| 21 | Reader watch list removed, "since your last visit" stays | E | 0081 | none |
| 22 | GitHub star stays, count written by the build | E | site/components.py:595-614; docs/analytics.md:10; docs/customization.md:81 | none |
| 23 | Security review ordered | L | Done: docs/security.md | none |
| 24 | A repository setting is put to the operator, never changed by a session | K | near it: 0059:15 "Whether to add a rule is the operator's choice", docs/security.md:207; neither forbids it for every setting | operator/repository-settings |
| 25 | Rules never in a script; operator changes, audit recommends, fire changes neither | E | AGENTS.md:67; docs/vulnerability-rules.md:244 | none |
| 26 | Never judge the entry rule by what the store lacked, never "safety net", its worth is speed | K | 0072:17 quotes the operator, the judging rule is nowhere | vulnerability-rules-and-leads |
| 27 | No analytics number, place, referrer or count in repo, report or site | K | found nowhere else | operator/site-look-and-analytics |
| 28 | Screenshots with outside requests blocked, so no test view counts | L | site/assets/js/track.js:25 (production host only, never under automation); docs/analytics.md:22-23 | none |
| 29 | Reader actions that may be counted, never typed text, one switch | E | 0076; docs/analytics.md; track.js header | none |
| 30 | Site: simple, one text family, colour for meaning, no unreachable page, free design | K | colour is 0079:13, identity is AGENTS.md; the rest nowhere | operator/site-look-and-analytics |
| 31 | Never shorten old entries, correct the wrong statement | E | 0066; prompts/cti-run.md:592 | none |
| 32 | The audit reads 30 old high and critical entries each time, quiet corrections | E | prompts/quality-audit.md:102 "the next 30 high and critical July to September entries" | none |
| 33 | The other legacy queue stays closed | E | 0026; also memory/operator/legacy-and-attack-surface.md (other group) | none |
| 34 | Defaults the operator may overrule | E | 0065:13, 0067:11, 0069:13, 0070:13 "the operator may overrule"; quality-audit.md:102 | none |
| 35 | What waits for an instance; no review asks before; `main` keeps its ruleset | E | docs/private-deployment.md:265-267; 0059:15 | none |
| 36 | No fire on 2026-12-08 and 12-09 because of the usage limit | L | One-off event | none |
| 37 | Fires, audits and sessions share the limit | E | docs/operating.md:136 "all sessions share one usage limit" | none (also in usage-limit note) |
| 38 | Applied on 2026-12-27: fire watch, publishing patch, CVE watch, removed weekly check | L | docs/operator-patches.md:14 "Items 9 to 12 are on `main`" | none |
| 39 | The ruleset stops deletion and force push only | E | 0059:15 | none |

## 5. operator-directive-2027-01-01-lead-rules.md

| # | Statement | V | Evidence | New place |
|---|---|---|---|---|
| 1 | The order, verbatim | E | 0089:5 | repeated in operator/operator-directive-2027-01-01-lead-rules as context |
| 2 | What was built | E | 0089 § Decision | none |
| 3 | Why: 86% of leads, 4% ended in an entry | E | 0089 § Context (630 of 733; 23 of 578) | one line as "Why" in vulnerability-rules-and-leads |
| 4 | Measure before changing a rule: replay and compare with store entries | K | found nowhere else; `vuln.py replay` prints no lead-to-entry yield | vulnerability-rules-and-leads |
| 5 | Judge a lead rule by how many leads end in an entry | K | found nowhere else | vulnerability-rules-and-leads |
| 6 | A missed product goes on the list, not a wider rule | E | 0089:56 "The answer is the list" | none (linked) |
| 7 | Rules only in config | E | AGENTS.md:67 | none |
| 8 | An `epss` rule also fires when the value crosses later, once; replay is an upper estimate | E | 0089 § Decision and :57; docs/vulnerability-rules.md:234 | none |
| 9 | "searches" was read as the fires' research, not confirmed | K | found nowhere else | operator/operator-directive-2027-01-01-lead-rules |
| 10 | Replay in a sandbox needs `SSL_CERT_FILE`, GitHub limit 60 an hour | K | found nowhere else | vulnerability-rules-and-leads |

## 6. usage-limit-shared-budget.md

| # | Statement | V | Evidence | New place |
|---|---|---|---|---|
| 1 | 2026-12-13 audit ended on the 5-hour limit | K | dated fact that the rules rest on | operator/usage-limit-shared-budget |
| 2 | Routines run on the operator's account; how a 5-hour block starts | K | found nowhere else | operator/usage-limit-shared-budget |
| 3 | A fire that hits the limit before Phase 6 leaves no run record | K | found nowhere else | operator/usage-limit-shared-budget |
| 4 | No heavy interactive work in a routine's window; start and end times | K | prompts/platform-review.md:58 covers platform reviews and start times only | operator/usage-limit-shared-budget |
| 5 | Stop before a block that reaches a window; review fires after 07:40Z | K | found nowhere else | operator/usage-limit-shared-budget |
| 6 | An audit well above $100 is a limit risk; the levers | K | found nowhere else | operator/usage-limit-shared-budget |

## 7. routine-model-assignment.md

| # | Statement | V | Evidence | New place |
|---|---|---|---|---|
| 1 | Fires on Sonnet, audit on Opus, read `model_id` | E | AGENTS.md § Custom sub-agents; 0018:13 | none |
| 2 | Dated history of the generation moves | L | History | none |
| 3 | Sub-agents pin `sonnet` at `xhigh`, no dated id, main `xhigh` | E | .claude/agents/cti-*.md:5-6; .claude/settings.json:32; 0018:13; docs/operating.md:362 | none |
| 4 | Audit moves to Opus 5.6, check the next record | L | Done: runs/2026-12-27/2026-12-27T1406Z-audit.md:7-8 `claude-opus-5-6` | none |
| 5 | No Opus 5.6 prompt text, only confirmed behaviour is fixed | K | only prompts/CHANGELOG.md holds it | operator/opus-5-6-prompting |
| 6 | First look in a 5.6 audit: reading more than needed | K | found nowhere else; the 2026-12-27 audit report records no such observation | operator/opus-5-6-prompting |
| 7 | Effort is unmeasured on 5.5 | L | docs/audits/2026-12-27-quality-audit.md:235 ran the baseline | none |
| 8 | Operator kept `xhigh`; audit measures, never changes effort | E | prompts/quality-audit.md:157 | none |
| 9 | The 5.5 prompting changes (turn ending, no review rounds, fetch not recall, real checks, refusals, no reasoning) | E | prompts/cti-run.md:43, 690, 817, 1000; agents/cti-research.md:30 | none |
| 10 | `cti-verification-alt` deleted, two-model gate retired | L | The file is gone | none |
| 11 | One verifier, two CLEAN in a row | E | AGENTS.md "There is one verifier definition"; 0025:13 | none |
| 12 | Older runs are judged by the old gate (`SINGLE_VERIFIER_FROM`) | E | site/build.py:7970 (enforced in code) | none |
| 13 | Deltas rule between verifier passes | E | prompts/cti-run.md:811; agents/cti-verification.md:73 | none |
| 14 | Never reintroduce an Opus pin or a second verifier | E | 0018:13; 0025:13 | none |
| 15 | Prompt style: literal scope, calibrated length, positive examples, named failures | K | found nowhere else | prompt-style |
| 16 | The verifier's bar is evidence, not severity | E | agents/cti-verification.md:21-24 | none (linked) |
| 17 | The site folds model ids to "Claude Sonnet 5.5" | E | site/test_build.py:2874-2876 | none |
| 18 | Self-identification: harness line first, two fallbacks | E | AGENTS.md § Custom sub-agents; CLAUDE.md:75 § Model identity | none |
| 19 | Uniform Sonnet across verifier passes is expected | E | 0025 (one verifier); CLAUDE.md § Model identity | none |
| 20 | Old records with uniform Opus on pinned sub-agents are artifacts (before 2026-07-09) | K | only prompts/CHANGELOG.md 3.15 holds it | operator/run-record-history |

## 8. scheduler-and-workflow-races.md

| # | Statement | V | Evidence | New place |
|---|---|---|---|---|
| 1 | Cadence is the operator's, a change is no finding | E | prompts/quality-audit.md:149; AGENTS.md:7 | none |
| 2 | A gap without run records is an availability signal | E | prompts/quality-audit.md:149 | none |
| 3 | The 62 h outage of 2026-07-07 | L | One-off event | none |
| 4 | Runaway runs are container-side, worst 53 h | L | One-off history | none |
| 5 | No watchdog, no time limit, 60 minutes inactivity, WARN past 24 h | E | 0019:13; AGENTS.md; tools/check_run.py:1167 | none |
| 6 | The re-check against an overtaking run matters | E | prompts/cti-run.md:42 (guard 9) | none |
| 7 | Sessions can share one working tree, a tool lists them | K | found nowhere else | concurrent-sessions-and-overtaken-runs |
| 8 | 2026-08-29: a peer's checkout discarded a staged deletion | K | found nowhere else | concurrent-sessions-and-overtaken-runs |
| 9 | Commit destructive work at once | K | found nowhere else | same |
| 10 | Look for staged deletions before restoring | K | found nowhere else | same |
| 11 | Agree on path ownership with the peer | K | found nowhere else | same |
| 12 | Conflict copies are noise | K | none in the tree today, may return | same |
| 13 | An overtaking fire's window swallows yours | E | 0035:13 "The window runs from the last sweep" | one line of context in the note |
| 14 | Check `origin/main` at every phase boundary | L | Replaced: caught at the publish step, prompts/cti-run.md:42 | none |
| 15 | Find duplicates by reading, not by index | K | the gate still misses some (tools/check_run.py:7354-7365) | concurrent-sessions-and-overtaken-runs |
| 16 | Conflicts on state files: `merge_state.py resolve` | E | AGENTS.md:111; tools/merge_state.py:38-43 | none |
| 17 | Check an entity the merge kept one block of | K | the tool prints a NOTE (tools/merge_state.py:503), what to do is nowhere | concurrent-sessions-and-overtaken-runs |
| 18 | Check tool changes against main by reading | K | found nowhere else | same |
| 19 | A duplicate survives as a record, later `at` | E | prompts/cti-run.md:42; tools/entry_record.py:233 | none |
| 20 | Re-read on main before appending; no second correction of one defect | K | found nowhere else | concurrent-sessions-and-overtaken-runs |
| 21 | A dropped entry's non-actionable fact goes to a correction-owed backlog row | K | found nowhere else | concurrent-sessions-and-overtaken-runs |
| 22 | The backlog is merged by row | E | tools/merge_state.py:42-43 | none |
| 23 | The same row can appear twice, diff the row sets | L | The merge now rebuilds rows by key (tools/merge_state.py `merge_backlog`) | none |
| 24 | compose-profile and auto-merge branch race | L | Fixed 2026-07-09 | none |
| 25 | Never push a second commit while the first merge runs | L | Fixed: tools/publish_run.py:482-491 holds the push; deploy-site.yml:55 builds current main | none |
| 26 | Stage extra files before `publish_run.py push` | E | tools/publish_run.py:29 "plus anything already staged" | none |
| 27 | `duration_seconds` is a floor in records before 2026-08-24 | K | only prompts/CHANGELOG.md 3.33 holds it | operator/run-record-history |
| 28 | A finding fixed only in its record did not ship; fix the mechanism | E | prompts/quality-audit.md:201; prompts/cti-run.md:860 | none |

## Old file -> new file(s) or dropped

| Old file | Result |
|---|---|
| operator-directive-2026-12-25-threat-model.md | memory/operator/operator-directive-2026-12-25-threat-model.md |
| operator-directive-2026-12-25-feed-and-vulnerabilities.md | dropped whole |
| operator-directive-2026-12-26-cve-history-and-advisories.md | one line in memory/vulnerability-rules-and-leads.md, otherwise dropped |
| operator-directive-2026-12-27-stream-scope-site.md | memory/operator/site-look-and-analytics.md, memory/operator/repository-settings.md, one line in memory/vulnerability-rules-and-leads.md |
| operator-directive-2027-01-01-lead-rules.md | memory/operator/operator-directive-2027-01-01-lead-rules.md, memory/vulnerability-rules-and-leads.md |
| usage-limit-shared-budget.md | memory/operator/usage-limit-shared-budget.md |
| routine-model-assignment.md | memory/operator/opus-5-6-prompting.md, memory/operator/run-record-history.md, memory/prompt-style.md |
| scheduler-and-workflow-races.md | memory/concurrent-sessions-and-overtaken-runs.md, memory/operator/run-record-history.md |

## Unsure

- 1.13: the old file does not say the operator ordered this rule. The note says only that it was noted with those orders.
- 4.24: 0059 and the security page may be enough. The note is small and can go if the session sees it as recorded.
- 4.28: a live-site check in a browser that hides its automation and moves a pointer could still count a view. The old rule spoke of blocked outside requests, which a local build does not need.
- 5.9: nobody confirmed the reading of "searches".
- 8.12: no conflict copy exists today.

## For the session (paths outside my files)

- prompts/platform-review.md:58 still cites `.claude/memory/usage-limit-shared-budget.md`. The new path is `memory/operator/usage-limit-shared-budget.md`.
- 0079:13 names `.claude/memory/design-system.md`. An accepted record is not rewritten, so a new record or a note in the cleanup record should say where the file went.
