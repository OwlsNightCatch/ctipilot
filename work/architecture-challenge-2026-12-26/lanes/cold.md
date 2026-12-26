# Lane cold: the defence of the present design

Date 2026-12-26. Read-only. Each section has: **Reason** (why the rule exists), **Left out** (what the finding does not say), **Breaks** (what the proposal costs), **Ruling**.
"Rerun" marks a count or trial I made myself. All other numbers come from the lane named.

**Result:** Of 24 findings, 17 survive (16 of them narrowed) and 7 do not. First list: 11 survive, 6 do not. Second batch: 6 survive narrowed, R24 does not. R17 is the only one that survives whole.

**Age of the rules.** One fire ran on v4.157 or later (12-26, on v4.160). The fire of 12-25 ran on v4.153. No fire has run on v4.161 or v4.162 (rerun, `prompt_version` in the run records).

## R1. Triage drops what a later fire publishes

- **Reason.** Record 0017, by the operator: "a brief that the team has to triage again has failed". PD-11 says "doubt about *relevance to this constituency* resolves toward drop". Record 0028 rejected "publish whenever no precondition is known", because it widened the gate.
- **Left out.**
  - The base rate: 32 of 379 dropped CVEs later got an entry (record 0050). About 92% of the drops stood.
  - The seven items that both readers would publish have no entry today (lane C). They are not shown to be misses. The readers had no coverage brief.
  - All cases but one predate v4.157. Lane C says that record 0028 now covers most of the 8 own-mechanics cases among its 16.
  - The "53% of delay hours" are 6 items.
- **Breaks.**
  - (b) contradicts itself. Its test asks new readers to match the fire on 26 of 30, but the finding says that the fire is wrong. It would write the disputed bar into the gate.
  - Lane C's "not when" line for (c) names "no public-body customer". PD-11 (c) counts a supplier "even when no customer is named yet", since v4.157, because four fires had dropped such a case. The line would bring the Abacus miss back.
  - The list in (a) has 25 classes, from CMS and ERP to laboratory systems. Nearly every product falls in one, so it is no yardstick.
- **Ruling: survives narrowed.**
  - Keep from (a): for a flaw with reported exploitation, "no known use here" is not the deciding reason. Record 0030 already says that an unlisted product is "unknown, never excluded". My word search of December finds about five such drop lines, so the volume is small. The operator should confirm it, because it limits the doubt sentence above.
  - Keep from (c): run the existing check in Phase 2 as well. Record 0028 names the late check as the weakness.
  - Drop (b) and the class list.

## R2. Published fix information is withheld, wrong or misplaced

- **Reason.** `tools/check_run.py:196-212`: "21 entries citing one of these in `sources[]`, four of them with `role: primary`", and rising. The ban on CVE record pages is a hard rule in `CLAUDE.md`.
- **Left out.**
  - Only one of the three cases needs the ban lifted. MSRC and CERT-FR print the .NET builds (lanes F, K), so IIS is an omission. For F5 APM the record only says that support provides an iRule.
  - The Evidian entry already sends the reader to the workaround "published in the CVE record" (`:71`, `:93`). Only the builds are missing.
  - The wrong page is small in number: 28 of 1,645 CVEs stand in more than one entry (rerun), 6 show another product's fix.
  - The dropped record fields matter only in an instance. The public profile names no product.
- **Breaks.** The citation exception reopens the door that was closed after 21 cases, for one entry in a month.
- **Ruling: survives narrowed.**
  - The CVE page lists Fix and Affected per entry. This defect is live today: CVE-2026-109618 has 12 entries and Xerox is the newest (rerun).
  - `fetch_source.py cve-record` prints `solutions` and `workarounds`. It has no code for them today (rerun). The entry may then say that the builds stand in the record the CERT links.
  - The computed layer keeps the two fields. Record 0045 gives as a reason that no such field exists, and lane E shows that it does.
  - The citation exception goes to the operator as a question, not as a proposal.

## R3. Most drops cannot come back, and some are invisible

- **Reason.** Record 0050 keeps returns to new facts that a tool can read. It rejected a longer window for drop lines, because "every fire would read weeks of text to find a rare return".
- **Left out.**
  - The id rule has shipped. v4.161 puts CVE ids first, one line for each product (`prompts/cti-run.md:100`). No fire has run on it.
  - "Returns only on exploitation" is true for the backfill alone. New drops store their facts and also return on a public exploit or the score rule (`tools/vuln_history.py:119-127`).
  - 298 lines without an id are mostly campaigns and incidents, which have none. Lane C finds 65 that speak of flaws and is sure of about a dozen.
  - The hole at `:121` is narrow. It needs KEV or CISA to say "exploited" on the day of the drop. Movable Type was dropped on a vendor's report with "not on KEV", so its later KEV listing brings it back today.
- **Breaks.** Lane C's types `vendor-detail` and `victim-named` have no source that a tool reads. A typed word would look like a trigger and never fire.
- **Ruling: does not survive as a proposal. Wait and measure.** After five fires the audit counts flaw drops without an id. Record 0050 already reopens when "a flaw that a fire dropped is exploited and did not return".

## R4. The verifier's late passes buy nothing

- **Reason.** Record 0024: "The decision on further cuts waits for about 1,000 once-read claims on the current model". The measurement of 12-17 refused the cut because it "does not meet the same-quality bar".
- **Left out.**
  - Most of the 734 reads come from the 12-23 fire, which ran on v4.151. The v4.152 changelog names the same 443 reads. They were the evidence for a cut that has shipped: unchanged claims read ok twice leave the sweeps.
  - Rerun from 12-24 on: passes 3 and later re-read 291 such claims in three fires. 199 were read once. 92 are fields that v4.152 keeps on purpose.
  - Zero in 325 once-read claims allows a true rate of 0.9%. The same reasons in pass 2 on the same model gave 4 in 495 (0.8%). The two cannot be told apart.
  - The saving is overstated. Post-fix passes 3 and later cost 15.76 USD over the last three fires. Unchanged claims were 62% of their reads. That is at most 3.25 USD a fire, before the larger sample.
  - The second cut (claims read twice) is the v4.152 cut again. Lane I counted from 12-14, so most of its fires ran before it.
- **Breaks.** The review of 12-25 deferred this same cut with the 1,000 condition. Nothing new meets it.
- **Ruling: does not survive. Wait and measure.** "The loop holds" is a confirmation of records 0025 and 0033 and belongs in the list of what holds.

## R5. The labelled lines mix the source's word with the platform's advice

- **Reason.** Record 0008: "each labelled line is one more place that can say more than its source", and a line without support is "left out, never invented". Record 0043 bounds the words.
- **Left out.**
  - The named cause is one day old. The sentence on inference "after the citation" arrived with v4.159 on 12-25 (rerun, `git log -S`). The five printed examples date from 11-20 to 12-23, so that rule did not produce them.
  - One reader marked the sentences. The lane says so.
  - Two of the examples cite a page that does not hold the advice. That is already a defect (F3 or F4). It needs a catch, not a marker.
  - A mechanical check on hedge words failed twice: 1 of 67 (12-17) and 2 of 20 (12-13).
- **Breaks.** A second marker beside the fixed labels, in the lines the operator wants shortest.
- **Ruling: survives narrowed.** The gap is too wide for one rater's error (37% against 1%), and the lines are what a responder acts on. Mark 20 entries written under v4.159 or later first. If over 10% still cannot be told apart, try "Derived:" with the lane's own two-reader test. Drop the check on likelihood words.

## R6. The trust labels do not discriminate

- **Reason.** Record 0010, by the operator: "A reader or an agent always knows how far to trust an item". The code "rates the reporting, not the severity". `verification` carries the carve-outs of record 0002, a hard invariant.
- **Left out.**
  - "Corrected entries had the same ratings" is no evidence. 72% of corrections were the entry misreading its page (lane D). The rating judges the source, so it should not move.
  - The proposed value hardly separates more: 1.93 bits against 1.73 (lane D).
  - `sourcing_note` already says who looked, and the lane says that part holds.
- **Breaks.** The replacement removes two fields that the gate, the exports and the site use. A hard FAIL could push composers up to credibility 1, an inflation the audit of 08-02 had to correct.
- **Ruling: survives narrowed.** The contradiction is real: 85 of 108 (rerun, same count). `.claude/memory/classification-policy.md` already says that a restated report is `single-source`. Add a WARN for `multi-source` with credibility 2, on new entries only, with the fix "relabel or name the second observer". Define `confidence` in `docs/pipeline.md:214`. No new basis value.

## R7. A critical finding is pushed to nobody who must act

- **Reason.** Record 0014, by the operator: a run notifies for two things only, and doubt means no notification. On corrections the operator said on 08-28 that one "is not an update to the finding or story".
- **Left out.**
  - "Corrections never return to the brief" is too strong. A correction that moved a task or the priority stands in the closed list under the feed (`docs/pipeline.md:1467`), at the top of the entry page and in the feeds.
  - 22 of the 73 moved a task or the priority, 17 of them on critical or high entries (rerun). 9 of the 22 fell on one Sunday.
  - "Whether the pushes were sent is unknown, not disproved" (lane G). No case is on record where a missing push delayed anybody.
- **Breaks.** A change line on corrections reverses an operator directive with no harmed reader on file. A webhook adds a secret and a failure point to instances that do not exist yet.
- **Ruling: survives narrowed.** Keep three cheap parts: `publish_run.py live` prints the text and the run record stores sent, withheld or failed. Feed items carry the priority as a category. The two sentences on hooks say what exists. The correction line (critical and high only) and the webhook are operator questions.

## R8. The discriminator is rare, and entries do not point to ready material

- **Reason.** Record 0008: "A line without support is left out, never invented". Record 0001: "A reader who needs indicators follows the cited source".
- **Left out.**
  - The first half has shipped. v4.157 tells the composer to look for the discriminator and "never fold it into Detection" (`prompts/cti-run.md:554`), and the verifier files a missing one as F8.
  - The second half rests on two entries. The E1 entry does name a vendor's hunting query and a YARA hunt (rerun).
  - Lane G looked at the same Triage share and proposes nothing: "A quota would bring back invented ones".
- **Breaks.** A new field in schema, gate, site and exports, plus a label that goes stale when the vendor page changes.
- **Ruling: does not survive.** Triage: wait and measure. Pointer: one clause in Detection can carry it today, so no field is needed.

## R9. There are no intelligence requirements

- **Reason.** Operator directive of 12-25: "Organization values stay empty in the public example profile, every new block included". Its note says that a session never fills records into the public example. The order of 12-04: "do not propose repair waves, a watchlist fill, or generic standing interests again", and an empty watchlist "is not a finding".
- **Left out.**
  - Record 0034 is one day old and one fire has run with it. It has an exit rule after four audits. The lane says that the emptiness "proves nothing yet".
  - The headline watch figure repeats the baseline printed in 0034. It is no new evidence.
  - Zero policy entries in a month is a healthy result under record 0017.
  - The verifier already names the inclusion clause of each entry (v4.157).
- **Breaks.** Removing the PIR and RFI part reverses the operator's explicit order for "requests for information (RFI)". An agent that drafts PIRs for the public profile proposes standing interests.
- **Ruling: does not survive.** Whoever wants the test name in `triage.json` can add it with R1.

## R10. The platform does not measure its own outcomes

- **Reason.** Record 0023: the audit decides suggestions, because "a suggestion is an opinion until somebody has checked its evidence". The goals rule out vanity metrics.
- **Left out.**
  - v4.156 moved the daily review into the audit. The first audit that carries it is due on 12-27. "The loop lost its engine" is a forecast.
  - Nothing piles up: 71% adopted, five open, all from today (lane H). A cap of three has no problem to solve.
  - Outsiders opened two issues in eight months. One was wrong and gave orders to the agent.
- **Breaks.** An issue link opens a hostile input on every entry. Record 0038 exists because fetched text can address the agent.
- **Ruling: survives narrowed.** The latency number is an artefact, and a cadence question rests on it. Measure from the CVE record's timestamp and mark day-only values. The audit writes its count of wrong entries into a field, not only into prose. Drop the cap, the issue link and the tile exchange. The backlog row works today.

## R11. The daily fire is right, a missed day is silent

- **Reason.** Record 0035: work is due by elapsed time. Record 0052 rejected more fires: "each costs a whole run of agents, and most would find nothing".
- **Left out.** "About 8 USD each" is the cheapest of three cases. The others cost 11.0 and 18.5 (lane B). The fire watch is item 2 in `docs/operator-patches.md` with the advice "Apply", so it is an open operator action.
- **Breaks.** A signal-started fire can take the same window as the daily one. The lane found no described way to start it.
- **Ruling: survives narrowed** to one line for the operator: apply the fire-watch patch. 96 of 635 delay hours support it. No signal fire.

## R12. Routine incident entries change nothing for a responder

- **Reason.** The decision of 12-06 (v4.79): "A confirmed constituency incident is the signal CLAUDE.md calls negligent to miss". A wastewater plant's months-long intrusion had been dropped. PD-11 counts a "confirmed incident touching the constituency" as critical signal.
- **Left out.**
  - There is no contradiction to resolve. `prompts/cti-run.md:615` names its own case and says "kept at this floor, not dropped". A specific rule overrides a general one.
  - The evidence is five incidents and one judge.
  - "22 of 23 have no action" proves nothing. "Empty is the normal case" is a hard rule.
  - v4.157 and v4.159 have just cut these entries to a 50-word summary and 100 words of analysis.
- **Breaks.** A line needs the same sources and the same check as an entry. It would have no id, no changelog and no registry key, against records 0011 and 0016. When a vector becomes known, there is no entry to update.
- **Ruling: does not survive.** At most, add "except under the incident floor" to `:100`.

## R13. The trust boundary of a fire is an instruction

- **Reason.** Record 0038 states the limit openly and rejected this proposal: "Block commits that touch tools or prompts: fires may change them legitimately, so a notice was preferred". Record 0025: "a missing record is worse than a residual that is written down".
- **Left out.**
  - No page has addressed an agent in any run record (lane F). The reopen condition of 0038 is not met. Issue #7 was never read by a fire.
  - "11 of 83 runs changed a tool" shows legitimate use. It supports the record's reason.
  - Every fire runs the gate before its push. No ungated bad merge is on file.
- **Breaks.** I tried the merge gate in scratch (rerun). I ran the parent's `tools/` and `site/` over two released trees, `check_run.py --all --no-link-check`. v4.159 and v4.161 both pass their own gate and both **fail** the old one (a new prompt command, a new config key). Lane I's test says that all must pass. Limit: two platform releases and no intel fire. A red gate at the merge also rebuilds the orphan branch of 2026-05-09, the reason for record 0003.
- **Ruling: survives narrowed.**
  - Correct `docs/operating.md:45` and `docs/operator-patches.md:23`. The API returns only `deletion` and `non_fast_forward` (rerun). Record 0003 says it right.
  - The two header marks are cheap and block nothing. Keep them as a small option.
  - Whether `main` gets a real rule is an operator question. No merge gate and no stop at the push.

## R14. Defects that bite only a private instance

- **Reason.** Record 0007: "A TLP key is ignored", "One simple rule, and no agent judges a marking". Record 0041: no visibility switch. Record 0045: a false "affected" "costs a check".
- **Left out.**
  - One item is filed wrongly. The invalid STIX export is public and live. Two rows in `state/cves_seen.json` hold an entry id as a URL (rerun, lines 13559 and 13566).
  - None of the 41 false BIG-IP rows is in an advisory (lane E). Only one estate was tried.
  - No instance exists. Lane A itself puts the source regions off until "a second organization is real".
- **Breaks.** MISP distribution 0 decides who receives an event. That is a filter by effect, so it needs the operator's word.
- **Ruling: survives narrowed.** Now: the URL check with the two rows, and the engine fixes for open ranges and platform names. These are bug fixes without a record. Later, with the first instance: source regions, the `dach` tag, the sharing label.

## R15. Exploited flaws at `notable`

- **Reason.** `prompts/cti-run.md` gives `high` three conditions and "Doubt resolves to `notable`". The operator set the critical line in record 0027. In September 36 entries were re-graded.
- **Left out.** Lane C says that "the platform's order is defensible". The mission value of SSVC is unknown here, so 6 of 10 depends on a guess. Two of the four cases are not pre-auth over the network (a Linux local root and iOS with user interaction). One is an old KEV row.
- **Breaks.** Raising exploited flaws by rule inflates `high`, which leads the brief.
- **Ruling: does not survive as a finding.** It has no proposal of its own, and the rewrite it leans on falls with R1 (b).

## R16. The site outgrows its host in about a year

- **Reason.** Record 0011: permanent keys with "entity pages". Record 0022 commits `work/`, by the operator.
- **Left out.** One slope from two builds, and the wall is 11 to 16 months away. The repeated markup before `<main>` is 98 MB on 6,868 pages (lane I). Trimming it breaks no address and was not costed.
- **Breaks.** 3,235 addresses that STIX, search and other sites link to.
- **Ruling: survives narrowed.** The build prints the site size and warns at 700 MiB. No page is removed now. The size of `work/` is no finding.

## R17. Outside code beside the publish chain

- **Reason.** Record 0039: "Any release of 14 packages would have reached the next fire untested". It pinned the container and missed the workflow. For the analytics script no reason against self-hosting is on record.
- **Left out.** The analytics hosts have failed silently before: `site/build.py:1836-1846` tells how a wrong beacon host lost every page view unnoticed.
- **Breaks.** A self-hosted copy can go stale the same way, so it needs the counted-view test that lane I names.
- **Ruling: survives.** The pin is one line in a workflow patch, which only the operator applies. Script: self-host or switch off, the operator chooses.

## Across the board

1. **Rejected alternatives came back without new evidence:** R13 (hold tool changes, record 0038), R4 (the sweep cut, deferred on 12-25), R9 (standing interests, operator order of 12-04).
2. **Old behaviour was charged to new rules:** R3, R4, R5 and R8 measure fires from before the version that changed the rule.
3. **"No action" was read as "no value"** in R12, although an empty list is the rule.
4. **The lanes rarely gave the base rate:** 92% of drops stood, 28 of 1,645 CVEs have two entries, two issues came in eight months.
5. **Single raters carry R5, R12 and R15.** Only the replay in R1 had two readers, and they agreed with the fire at kappa 0.27 and 0.53.

## Second batch

### R18. Guidance and tasks do not reach a STIX consumer
- **Reason.** Not on record as a decision. `site/stix_model.py:200` says that the extension carries what has no native STIX field. Guidance text has one, `description`.
- **Left out.** MISP keeps the guidance already (`site/misp_model.py:175`). Only the tasks are missing there.
- **Breaks.** Removing the keys breaks the published `stix/extension-schema.json`. The text of old reports would also change under an unchanged `modified`, against the project's own note "any change bumps modified" (`.claude/memory/stix-export-layer.md:47`).
- **Ruling: survives narrowed.** Add the text to `description` and the tasks to MISP. Keep the keys. Decide first how `modified` moves for old reports.

### R19. Home incident press rests on one search engine
- **Reason.** Not on record for one engine. v4.122 added the third try after 12-10 (`tools/fetch_source.py:5008`).
- **Left out.** I found no such failure in the run records since 12-11. No story is on record as lost on 12-10. That fire did note that WebSearch "cannot see same-day Swiss local press".
- **Breaks.** The trial engine showed 3 of 7 finds, so it cannot replace WebSearch. Its terms and its date filter are unchecked (lane B).
- **Ruling: survives narrowed.** Build it as an addition for the case that all tries fail, after the terms are read. WebSearch stays.

### R20. CVSS without its version, EPSS without its date
- **Reason.** v4.59: the CVSS field held five shapes, and a consumer that sorts got free text. So it holds the score alone. v4.9 fixed the unit of EPSS.
- **Left out.** No entry discovered after 11-26 carries an EPSS value (rerun). The field is already dead.
- **Breaks.** The proposed form gives wrong scores. `content_model.cvss_score("4.0/9.3")` returns `4.0` (run). The site, `data/cves.json` and the STIX bundle all read through it.
- **Ruling: survives narrowed.** The version gets its own key beside the score. EPSS leaves the template.

### R21. An adopted change is never checked against a number
- **Reason.** Audit item 7 checks "each fix the previous audit shipped" (`prompts/quality-audit.md:155`). It was written when audits shipped the fixes.
- **Left out.** Record 0032 already runs such a trial, with an exit rule after five fires. It rejected a fixed target "because the general defect rate moves with the model and the day". The rise from 4.4 to 12.0 has that same flaw.
- **Breaks.** The changelog has 30 sections dated 12-07 and 22 dated 12-13. With about one fire a day, a metric after five fires cannot be tied to one of them.
- **Ruling: survives narrowed.** Item 7 covers fixes from every session. A number is named only for a prompt or verifier change that has a comparison inside the same fires, as in 0032. No automatic revert.

### R22. Tasks carry no time, and on a phone they start a screen down
- **Reason.** `actions[]` test 3 sets the time for all tasks: "this shift or this week". For the order of the page no reason is on record. v4.159 says "the facts and 'Do now' first".
- **Left out.** "Today" would be the `critical` priority under a new name (lane G, P5). The same lane says that a `high` task due today would then stand under "This week".
- **Breaks.** The grouping states a deadline that no source and no composer gave. A wrong "This week" on an exploited flaw is worse than no date.
- **Ruling: survives narrowed.** The phone order survives. The two time groups do not.

### R23. An operator recommendation is carried forward without end
- **Reason.** Editorial policy waits for the operator (`.claude/memory/auto-publish-routine-fixes.md:15`).
- **Left out.** It is one case. Others were closed: the `critical` bar and the over-length entries, both in the report of 12-13. The stopgap (kind `policy`) has worked since 10-11.
- **Breaks.** A default that changes policy would turn silence into consent.
- **Ruling: survives narrowed.** Expire after three reports, but the default is always the present practice. Record 0023 supports an end date: without its 14-day rule "18 of 25 deferrals had become stale".

### R24. Steps done twice
- **Reason.** Record 0046 made the stream an addition to vendors and news, on the operator's words: "to not only rely on vendors and news".
- **Left out.** The pairs differ. On 12-26 the EUVD window listed 16 critical flaws, RSA Authentication Manager and OPNsense among them, and the stream gave 0 leads (rerun). `kev_window_diff.py` also finds entries that wrongly say "not in KEV", store-wide. The platform review runs "on demand" (`prompts/platform-review.md:5`), so audit item 16 is the only regular review.
- **Breaks.** The stream has run in one fire, with no KEV addition in the window. A `source-unread` stream would leave no KEV check. A weekly health sweep would end the same-run repair order (`prompts/cti-run.md:708`).
- **Ruling: does not survive.** Wait and measure the KEV pair. For source health the opposite cut is right: the weekly workflow repeats a sweep that the fire runs once the last is 20 hours old.
