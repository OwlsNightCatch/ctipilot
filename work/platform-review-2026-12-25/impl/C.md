# Set C: gate and tool fixes

State: all items done, uncommitted in the working tree. All 35 `tools/test_*.py` suites and `site/test_build.py` pass.
`check_run.py --all`, HEAD's gate against the new one on the same tree: 36 pass, 0 warn, 0 fail, 30 acknowledged both times, exit 0.
New run-scope rules need `prompt_version` v4.157 or later (`REVIEW_2026_12_25_FROM = (4, 157)` in `check_run.py`). If the banner bump is another number, change that constant. The code comments and help texts also say v4.157.

## What shipped

| Item | Files and functions | Measured effect |
|---|---|---|
| 1. Advisory findings, left-out fires, yield | `fire_review.py`: `omitted`, `scope_yield`, `review`, `render` | 12-24 first pass prints 43 truth and 18 editorial (was 47 and 37), equal to its run record. Four fires without `remediation.iter1.txt` (12-10 to 12-13) are now named. Pass 3 and later, class sweep over claims read ok twice or more: 1,259 reads, 5 truth findings (0.4%). Changed claims in pass 2: 750 reads, 34 truth (4.5%). Findings without a claim id are not in the table. |
| 1. Cost per first-pass claim | `retro.py`: `first_pass_claims`, `cost_lines` | $0.20 to $0.40 a claim for the fires of 12-20 to 12-25 |
| 2a. `immediate_action` over 60 words or two sentences | `check_run.py`: `check_entry_shape_v417` | 12 blocks since 11-27, median 87 words, maximum 163. The two of 12-25 pass. |
| 2b. Detection line that opens with a negative | `check_run.py`: `check_labelled_lines` | 12 of 111 lines since 11-27, all true on reading |
| 2c, 2d. Drop reasons | `check_run.py`: `check_drop_reasons`, `_never_scoped_out` | 369 drops in December, 0 cite the map. No real drop cites a scope rule yet, so that part has no live precision. |
| 3. Missing responder kinds (L2 finding 1) | `findings_close.py`: `RESPONDER_KINDS`, `missing_kinds` | See below |
| 4. Repeated remediation notes | `run_record.py`: `repeated_notes` | Flags only 12-24 iteration 1 (80 of 84 notes) |
| 5. Summary from the section | `entry_record.py`: `section_summary`, `plain_prose`. `claim_ledger.py`: `_record_claim` | See below |
| 6. Repeats in scope files (L1 finding 8) | `claim_ledger.py`: `_dump` | 12-23: 247,647 to 213,600 bytes (13.7% less). 12-24: 299,345 to 251,748 (15.9%). 12-25: 177,838 to 153,913 (13.5%). |
| 7. Old deferrals | `retro.py`: `deferral` | 25 deferrals listed, 7 past 14 days |
| 8. Site build before the push | `publish_run.py`: `start_build`, `finish_build` | 105 s, runs beside the gate, no tokens |
| 9. Scope line in the state brief | `run_summary.py`: `scope_line` | Prints nothing with today's empty profile |
| 10. Version-tag lint | `test_prompt_commands.py` | On (`VERSION_TAG_LINT = True`). No tag left in the five files. |
| 11. Java4Shell row | `state/coverage_backlog.md` | One open row. The entry is unchanged. |
| F39B sheet | `claim_ledger.py`: `sheet_text`, `research_rows`, `--sheet` | See below |
| Addendum: prior drops by title words | `claim.py`: `prior_drops` | 12-25 fire: 2 of 25 claims print a prior drop, both on topic. Since 12-14: 64 of 391 claims (was 32), about 5 of about 40 new lines false or loose. The window stays 14 days, as `PRIOR_DROP_DAYS` already said. |
| Addendum: threat map state | `publish_run.py`: `FIXED_PATHS`. `check_run.py`: `check_threat_map_state` | A missing file is skipped by both. A file that does not load FAILs, a hand-edited layout WARNs. |

### Scope safeguard
A drop under `scope:<rule-id>` warns when the fire's findings mark the item critical, exploited or not, or exploited at high.
A findings row states no severity word, so CVSS 9.0 or more stands for critical and 7.0 or more for high. An exploited row without a score counts.
A critical that the findings score below 9.0, or an unscored and unexploited one, is not caught.

### F39B sheet: a borderline result
Test: does the sheet show at least 60% of the word triples of a source quote in the finding? Only first-pass truth findings of class modality or scope on a restating field count.

| Fires | Findings | Quote in the entry's block | Quote in a passage the field itself points to |
|---|---|---|---|
| 12-23, 12-24, 12-25 (the three asked for) | 37 | 21 (57%) | 20 (54%) |
| All 12 fires since 12-14 | 69 | 39 (57%) | 33 (48%) |

On the three fires the rate reaches one half. On the wider set the strict count falls just short. Modality is the strong part (20 of 33 strict), scope is weak (13 of 36).
The replay shows that the words were in view. It does not show that the composer would have acted on them.
Size: 52 to 82 KB on those three fires, about 13 to 20K tokens, so the largest is above the 10 to 17K the brief expected.
I did not tune the ranking after seeing the numbers. One change came between two runs: later sentences of a labelled line now count as part of that line, which added fields and findings.

### Responder kinds: precision
Past fires' page bodies are not kept, so I re-read 159 cited public pages into a scratch copy (8 failed) and deleted it afterwards.
Three fires (12-23 to 12-25): 56 will-publish items, none with a row of the four kinds, because the kinds are new. First matcher: 27 items warned, 21 with at least one real passage on my reading (78%).
After I removed general false patterns: 25 warned, 21 real (84%). That second number is measured on the pages I tuned on. On the replay fire: 1 warned, and it is real.
I did not measure how many passages the matcher misses. It is a warning, never a gap. Neither `findings_close.py` nor `findings_digest.py` validates claim kinds, so the four new kinds are accepted.

### Record summaries
`add`, `apply` and `amend` all derive the summary. Over 169 reader-facing records since 12-10 the derived text has a median of 39 words, the written one 48.
The ledger skips a record summary that stands word for word in its own section. On 12-23, 12-24 and 12-25 it removes 0 of 23 as written, because those were written by hand. If they had been derived it would remove 20 of 23. The saving therefore starts only when fires stop passing a summary.

## For the prompts
- `python3 tools/entry_record.py add <entry-id> update --run-id <run-id> --fields a,b --section-file F`: no `--summary-file` needed. The first sentence of the section becomes the summary, so it must state the change itself, not only that a page was revised. Internal records still need a summary.
- `entry_record.py amend <entry-id> --run-id <run-id>` with no other option takes the summary from the section again. `apply` derives it on a new record without a summary, and keeps a derived one in step with later edits. A hand-written one stays.
- `python3 tools/claim_ledger.py <run-id> --sheet`: run after the draft, before iteration 1. It writes nothing. Per entry: `- <field>: <text>  [1, 4]`, then `  [1] <host>: <source words>`.
- Scope files: an entry id stands only on the first of its consecutive claims, and a repeated passage reads `<url> :: same passage as claim <id>`.
- Drop line: `borderline-drop: <title> — scope:<rule-id>, <reason>`. Gate id: `drop-reasons`.
- `findings_close.py` prints `**Responder facts (warning):** N item(s) with no ...` and one line per item.
- `retro.py digest --since D --prompt --status deferred`: header `N of M deferred more than 14 days ago: decide each again (adopted, rejected, duplicate, or deferred with a new condition).` Sample line under a suggestion: `  deferred 23 day(s) ago: DECISION DUE`. A younger one reads `  deferred 12 day(s) ago`.
- `publish_run.py push`: success line `push: retrospective, full gate and site build pass`. A failing build or build warnings exit 4 and nothing is committed, `--accept-warnings` commits (see review round 1).
- `run_record.py verification ingest` prints `WARN:` when at least four and over a third of the notes are identical.
- State brief: `- organization scope: 2 active exclusion rule(s), 1 due for review (<id> by <date>), 1 expired (...), attack_surface configured`. Due means within 30 days. An attack surface past 180 days reads `configured, due for review`.

## Changes needed in other sets' files
1. `.claude/agents/cti-verification.md`, § Your scope: say that `entry` stands on the first claim of each entry only, and that `same passage as claim <id>` points at that claim's passage. Without this a verifier may take the shorter row for a gap.
2. `CLAUDE.md` command table and `docs/`: `--sheet`, the optional summary, the build step in `push`, the new `fire_review.py` table.
3. `tools/merge_state.py`: `state/threat_map.json` needs no entry. It has one writer, the weekly audit.

## Follow-up: the sheet trial replaces the hedge list

- `claim_ledger.py`: the hedge list is gone (`dropped_hedges`, its helpers, the print and `hedges.iter<N>.txt`), with its two tests. `unplaced.iter<N>.txt` stays.
- `fire_review.py`: `restating_rate`, `with_sheet`. It still reads `hedges.iter1.txt` where a past fire left one and says nothing where there is none.
- Per fire it prints `restating fields, first-pass truth defects: 16 of 84 claims (19.0%), other claims 6 of 87 claims (6.9%)`, with `, sheet trial` on a trial fire.
- For the window it prints the same, the count by field, and on trial fires one line: `Sheet trial: 5 fire(s), T of N claims (P%) against a bound of 10%, <verdict>`. The verdict is `N more fire(s) before the exit rule applies`, `above the bound: take the sheet out of the prompt` or `within the bound: keep the sheet`.
- The rate uses the baseline's rule: truth codes only, no advisory finding, a finding counted once on its first claim id. It gives L2's counts for title, headline, summary, actions and `immediate_action` (12-14 to 12-25). Labelled lines count their later sentences too, as on the sheet, so their rate is a little lower than L2's (Detection 14 of 86, L2 has 12 of 57).
- A trial fire is one whose run record says prompt v4.157 or later (the constant in `check_run.py`), or that has a `sheet.txt`. The version shows that the prompt ordered the sheet, not that the fire read it.
- Pooled over 12-14 to 12-25, without a sheet: 99 of 731 claims (13.5%), other claims 110 of 1,295 (8.5%).

**The 10% bound is weak (since replaced, see the second follow-up).** Without any sheet, 7 of the 11 fires with restating claims were already at or under 10%, and so were 2 of the 8 runs of five fires in a row: 12-17 to 12-21 (8.3%) and 12-18 to 12-22 (7.8%). A quiet week can keep the sheet by chance. The audit should read the rate beside the other claims' rate, which the same line prints, before it decides.

**`sheet.txt` cannot be regenerated from committed files.** It shows the draft before its fixes, which is never committed, and passages from cached pages, which are ignored. `scope.iter1*.yaml` and `findings.*.yaml` give a near copy with the fields after the fixes. The trial rate does not need the file, but without it an audit cannot see whether a fire read the sheet or what it showed. `.gitignore` is not in this set, so it is unchanged. The line to add beside the other lists: `!work/**/sheet.txt` (52 to 82 KB on a full fire).

Changes needed elsewhere: `prompts/quality-audit.md` item 16 and `CLAUDE.md` (command table, `fire_review.py`) still describe the hedge list.

## Second follow-up: the exit rule compares rates, the sheet is `sheet.md`

- `fire_review.py`: after five trial fires the sheet stays only if the restating fields' first-pass truth-defect rate is at or below the other claims' rate over the same fires. The line reads: `Sheet trial: 5 fire(s), restating fields 10 of 100 claims (10.0%), other claims 20 of 200 claims (10.0%) (baseline 13.5% against 8.5% before the sheet): at or below the other claims: keep the sheet`. The other verdicts are `above the other claims: take the sheet out of the prompt`, `N more fire(s) before the exit rule applies` and `no verdict, one side has no claims`.
- Replay on the 12 fires before the sheet: all 8 runs of five fires in a row come out as "take the sheet out", so a quiet week no longer keeps it by chance. The old 10% bound would have kept it in 2 of the 8.
- Trial fires are found by `sheet.md`, or by a run record of v4.157 or later. Git does not ignore `sheet.md`, so no `.gitignore` change is needed. This replaces the `!work/**/sheet.txt` line above.
- `claim_ledger.py --sheet` still prints and writes nothing, so the file name comes from the command in the prompt: `python3 tools/claim_ledger.py "$RUN_ID" --sheet > work/<run-id>/sheet.md`.
- `prompts/cti-run.md` Phase 5.7 and `prompts/quality-audit.md` item 16 already say the same.

## Third follow-up: generic drop reasons on unauthenticated criticals (L5 finding 2.1)

The phrases, the class limit and the counts of this section are superseded by review round 1 below.

`check_run.py`: `_generic_critical_drops`, `_unauthenticated_criticals`, inside `check_drop_reasons` (gate id `drop-reasons`, run scope, v4.157 or later). Test: `test_a_generic_reason_for_dropping_an_unauthenticated_critical_warns`.

It warns on a `borderline-drop:` line when all three hold:
1. The reason, up to "Reopen", carries a generic phrase: patch cycle, no exploitation, exploit, proof of concept, KEV listing or scanning, internal, not internet-facing.
2. The line names no precondition (a login, a non-default setting, local or adjacent access) and does not say that the store covers the finding.
3. A findings row scores the flaw 9.0 or more and describes it as reachable over the network without a login. `PR:L`, `PR:H`, `AV:L`, `AV:A` and `AV:P` rule it out.

An item an agent drops in its source ledger leaves no row. For these the check joins the scores of the EUVD window in `slice.S1.md` with the words after a CVE id in the findings files ("pre-auth", "unauthenticated"). That join is per drop line, not per CVE. The MongoDB line needs it: one of its two CVEs has the score, the other the "pre-auth".

**Replay, read-only, 15 fires from 12-11 to 12-25:** 232 `borderline-drop:` lines, 44 with a generic phrase, 12 flagged.

| Flagged | Lines | Judgement |
|---|---|---|
| NetScaler and Ivanti ITSM (12-11), Keycloak (12-18), ServiceNow (12-19) | 4 | Known wrong drops, published 1 or 2 days later |
| MongoDB Ops Manager (12-24) | 1 | L5's tenth case, no entry yet |
| PaperCut (12-12), Linux netfilter (12-15), Intercede MyID (12-18), Node.js (12-19, 12-23), Xen Orchestra and R1Soft (12-22) | 7 | No entry since, so not shown to be wrong. |

**Precision:** all 12 lines match the rule as asked. Only 5 of 12 (42%) are known wrong drops. For most of the other seven the fix is one clause, because the finding states a condition the line left out (Node.js only on 26.x, netfilter only with reachable IPv6) or another reason (Xen Orchestra: no known Swiss deployment).
I wrote the patterns while reading these same lines, so expect somewhat lower precision on new fires.

**The nine known wrong drops:** 4 of 9 are flagged in this window. The other five:
- FortiWeb was dropped on 12-10, before the window. The check flags it when run on that fire.
- Mirth (12-02) and Cacti (11-27) are also before the window and name a precondition (default password, guest account), so the check passes them by design.
- Trellix: its lines rest on "exploited flag on EUVD only" or an unreadable advisory, not on one of the phrases.
- Samba: the 12-12 line names a precondition. On 12-19 no score was published, so the 9.0 limit is not met.

Earlier drops of the flagged items also pass: Keycloak on 12-16 (the row said `PR:L`) and 12-17 (no CVE id in a line of several products), and ServiceNow on 12-18 (its reason has no listed phrase). So the check caught those two on their last drop, not their first.
Over all fires since 11-27: 384 lines, 102 with a generic phrase, 20 flagged. I did not judge the older eight one by one.

**Fix text for `prompts/check-run-fixes.md` (set E's file, not edited):**
> `drop-reasons`, "is dropped on '<phrase>', but the fire's own files describe <CVE> as reachable over the network without a login": re-read the finding. If a precondition stops the flaw here (a login, a non-default setting, no network path), name it in the drop line. If none does, put the item through the PD-11 gate again and publish it when it clears. Never reword the reason only to silence the warning.

`check_run.py --all` afterwards: 36 pass, 0 warn, 0 fail, 30 acknowledged.

## Review round 1 (R.md M3, M4, m1, m2, m5, m7, and the narrowed drop rule)

1. **Failed site build** (`publish_run.py`, `cmd_push`): now a warning. By default exit 4 and nothing committed, with the build's last 15 lines and `site build FAILED: python3 site/build.py exit N. The site stops updating until it builds`. With `--accept-warnings` the run is committed and `push: the site build failed (...) and the commit goes ahead (--accept-warnings): say so in the notes, ...` is printed. A re-run builds again (about two minutes).
2. **Hung build:** `BUILD_MAX = 420`. A build stopped at that limit is treated like any failed build. One limit stays: `await_merge` can wait another 420 s when an earlier push has not merged, so a hung build and a stuck merge together still pass the 600 s of the call. The run is committed locally by then.
3. **Scope reason:** only `scope:<rule-id>` without a space matches, and never after "out of".
4. **Two CVEs:** the message now reads `score CVE-2026-159120 at 9.2 (EUVD window) and call CVE-2026-155101 reachable without a login`.
5. **Clean first passes** (`fire_review.py`): a fire counts when a first verifier pass exists, with or without `remediation.iter1.txt`. The four fires of 12-10 to 12-13 are therefore reviewed now, not left out. They had findings, and without the file their truth findings print as `unclassed`. The trial baseline still comes from 12-14 to 12-25 (13.5% against 8.5%).
6. **Registry text on the sheet** (`claim_ledger.py`): registry summaries and relation notes are on it (8 lines and 2 KB more on 12-25). The trial rate still counts them under "other claims", so the baseline stays comparable.
7. **Drop-reasons warning, narrowed:**
   - Only the three phrase families count as generic: patch cycle, no exploitation (exploit, proof of concept, scanning), not in KEV.
   - "Internal", "not internet-facing" and a rare deployment count as a named failing part, so a line with one of them passes even if it also says "no exploitation".
   - The finding's type or title must describe control: code or command execution, deserialization, admin access, takeover, an authentication or authorization bypass, credential disclosure.
   - The matcher does not test the product class (edge, mail, identity, management). The findings do not state it in a form I can match cheaply.

**Replay, 12-11 to 12-25:** 232 lines, 44 with a generic phrase, **9 flagged** (was 12). Known wrong drops: NetScaler, Ivanti ITSM, Keycloak, ServiceNow and MongoDB, 5 of 9 (56%). The other four: PaperCut, Node.js 12-19, Xen Orchestra, R1Soft. Node.js is outside the prompt's product classes, so that one is noise under the final rule. Gone: Linux netfilter, Intercede MyID (SQL injection) and Node.js 12-23.
The class limit first lost Ivanti, whose row says only "deserialization of untrusted data", so I added that word. The patterns are fitted to these lines, and new fires will show the real precision.
Since 11-27: 384 lines, 15 flagged (was 20), FortiWeb of 12-10 among them.

`check_run.py --all`: 36 pass, 0 warn, 0 fail, 30 acknowledged. The 11 suites and `test_prompt_commands.py` pass.

## Review round 2 (R.md N1, N2, N3)

- **N2, preconditions** (`check_run.py`): phrases that deny one ("requires no authentication", "needs no login", "without a valid account", "no user interaction", "pre-authenticated") are cut from the line before it is searched. "Covered" counts only near "entry" or "already". "Internal" and "not internet-facing" count, except when the line or the finding's title names a domain controller, KDC, Kerberos, Active Directory, or a directory or LDAP server. The reviewer's four phrases and a Samba AD DC case are in the test.
- **Replay 12-11 to 12-25:** 9 of 232 lines flagged, the same nine as in round 1. Known wrong drops among them: NetScaler, Ivanti ITSM, Keycloak, ServiceNow and MongoDB (5 of 9, 56%). Since 11-27: 16 of 384 (was 15). The new one is the 12-10 Patch Tuesday bundle, which says "are covered" without "entry" or "already".
- **The real Samba line of 12-19 still passes:** that fire's findings had no score for CVE-2026-135113, and the check needs 9.0 or more. A scored one would warn now.
- **N3:** the typo is fixed.
- **N1** (`fire_review.py`, `first_pass_gap`): a fire counts only when every shard in `scope.iter1[.sK].yaml` left its closed `verification.iter1[.sK].md`. Otherwise it is listed as left out, for example `first pass unfinished: no verification.iter1.s2.md`. All 16 fires since 12-10 are complete.
- **Checks:** the 11 suites and `test_prompt_commands.py` pass. `check_run.py --all`: 36 pass, 0 warn, 0 fail, 30 acknowledged.
