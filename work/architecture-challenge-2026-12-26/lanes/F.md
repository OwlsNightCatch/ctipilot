# Lane F: verification and trust

**Verdict: holds with changes.** Published claims are true to their sources at a high rate. Three things need a change: the citation rule that hides public fix data, corrections that never return to the brief, and late sweep reads that find nothing on the current model.

Marks: **[M]** measured, **[J]** judged.

## Standard measured against

- OWASP Top 10 for LLM Applications, edition 2025, the list the project's page shows on 2026-12-26 (https://genai.owasp.org/llm-top-10/). Read for the ten names. The page cuts each description short.
- LLM01:2025 Prompt Injection, read for its mitigation list (https://genai.owasp.org/llmrisk/llm01-prompt-injection/). It names seven: constrain behaviour, validate output formats with deterministic code, filter input and output, least privilege, human approval for high-risk actions, segregate and identify external content, adversarial testing.
- LLM06 (Excessive Agency) and LLM09 (Misinformation) are used by name only. Their pages were not read.
- The platform's own promises: `docs/goals.md:20` ("Every claim is supported by a source that the reader can open") and `docs/goals.md:49` (every run states that AI wrote the content).

## Q2. Residual error (the most important number)

**Method [M].** Pool: all 45 critical and high entries discovered since 2026-11-26, 946 claim rows from `claim_ledger.entry_claims` that carry a version, fix, exploitation, date, scope or attribution tag. Left out: ratings, sourcing notes, `derived` analysis (mostly Detection lines) and uncited rows. Seed 20261226 drew 25 entries, then one claim from each. I opened the cited pages again on 2026-12-26 and judged all 25 myself. Claims 3 and 5 rest in part on Wordfence pages that no reader could open today. I judged those parts on the passages the fire stored in its scope files.

| Class | Count |
|---|---|
| Supported | 23 |
| Partly supported (misses a condition or a fact) | 2 |
| Not supported by the cited source | 0 |
| Contradicted | 0 |
| Source changed after publication so that the claim fails | 0 |

**How sure.** With 25 claims the true share of contradicted or unsupported claims can still be as high as about 14%. The share with any defect lies between about 1% and 26% (exact 95% interval for 2 of 25). The sample rules out a badly wrong store. It cannot tell 1% from 10%.

**The two that are not clean**

1. `entries/2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated.md:29` (high, exploited). The entry says "build numbers per Evidian advisory q009697 (login required)". The public CVE record lists five fixed builds in its `solutions` field: 9.0.10.8 HotFix 2, 9.0.10.9 PL1 HotFix 4, 9.0.10.12 PL2 HotFix 8, 9.0.10.14 PL3 HotFix 6, 9.0.10.15 PL4 HotFix 2. The assigner's part of that record is dated 2026-12-22T21:20Z, before the entry was published. A responder without a customer login is told that the target version is out of reach. It is not.
2. `entries/2026-12-26/adminer-unauthenticated-remote-code-execution-through.md`, headline. It names one of four preconditions (the PDO PostgreSQL driver). The advisory also needs an outbound connection, a temporary directory without `noexec` and OpenSSL with engines. The Exposure line states all four, so the harm is small.

**Claims judged supported:** Cisco Secure Email Gateway summary, ExtendThemes record, Keycloak CERT-EU statement, Popup Maker versions, PingAM ranges, OpenSAML row, Fortinet CVE-2026-149137 row, Exchange CVE-2026-145693 row, Drupal headline, WP Rocket relay, ServiceNow row, SonicWall title, Samba headline, Ivanti ITSM summary, Cisco ASA companion flaws, IIS revision 2.1, BSI revision for Juniper, Proxmox action, Oracle patch count, Ivanti CVE-2026-126127 row, TeamCity headline, PaperCut briefing, NetScaler PoC.

**Second measurement, larger and independent of me [M].** The truth passes of the audits of 2026-12-13 and 2026-12-20 read 1,169 readable claims on critical and high entries discovered since 2026-11-26 (rows from `work/<audit>/truth-T*.yaml` joined to their ledgers). 23 were defects (2.0%). Four more rows were unreadable. The defects sit close together: 4 of 15 entries in the first audit and 6 of 20 in the second carried at least one.

**Reading.** About 2% of claims and about 3 of 10 critical and high entries carry a defect after the loop. Most are imprecision. Some of the 23 come from publishers who revised a page after the fire. My sample agrees with this and is too small to refine it.

## Q1. What the loop costs and finds

**Cost [M].** The 20 fires with a cost for every pass (2026-12-04 to 12-26, without 12-10) spent $391 on the verifier. The newest fire spent $36.42 of $60.75.

| Pass (36 fires since 2026-11-26, 167 passes) | Passes | Truth | Editorial | Passes without a truth finding | Cost per truth finding (costed passes) |
|---|---|---|---|---|---|
| First | 36 | 425 | 239 | 1 | $0.31 |
| Post-fix, pass 2 | 27 | 119 | 50 | 5 | $0.86 |
| Post-fix, pass 3 | 18 | 48 | 11 | 4 | $1.70 |
| Post-fix, pass 4 | 10 | 30 | 6 | 1 | $2.11 |
| Post-fix, pass 5 and later | 16 | 20 | 15 | 5 | $3.51 |
| Confirmation | 9 | 11 | 10 | 2 | $2.90 |
| Fix-check | 21 | 2 | 3 | 19 | $12.67 (total cost, 1 costed finding) |
| Later passes without a recorded role (before 12-02T1135Z) | 30 | 97 | 28 | 5 | no cost on file |

**Passes that found nothing [M].** 32 of 167 passes had no truth and no editorial finding. The costed ones came to $26. 16 of the 32 are fix-checks, which exist to find nothing and are cheap. The post-fix passes that found nothing and carry a cost: 12-04 p3 ($2.42), 12-13 p3 ($2.06), 12-17 p5 ($3.40), 12-20 p4 ($1.65), 12-21 p2 ($1.46), 12-26 p3 ($2.88) and p5 ($2.70).

**Stopping earlier [M].** Replay over the 20 costed fires, 308 truth findings in all. Later findings include defects that a fix introduced, so this is an upper bound on the loss.

| Stop after pass | Truth findings missed | Saved |
|---|---|---|
| 2 | 87 | $210 |
| 3 | 45 | $141 |
| 4 | 21 | $85 |
| 5 | 12 | $49 |

A flat lower cap is a bad trade. Each defect it lets through saves only $2 to $4.

**What the late findings are [J].** I read 47 of the 55 truth findings of passes 4 and later since 12-10. About a third change a version, a scope or a step for a responder (Xerox build bounds, a Cisco Secure Workload fix, Exchange tool parameters, the Samba krbtgt step). The rest are hedges, citation placement and run-record notes.

**The cheaper design with the same yield [M].** On Sonnet 5.6 (fires 12-23 to 12-26) passes 3 and later re-read 734 unchanged claims under the reasons `class-sweep` and `remediated-entry`. All had at least one earlier ok. They found **0** truth defects (167, 192, 158 and 217 reads in `fire_review.py --since 2026-12-23`). Changed claims gave 4 in 228. The random sample gave 1 in 18. The confirmation pass gave 2 in 505. With 0 in 734 the true rate is probably below 0.5%. On Sonnet 5.5 the same reads did pay (41 truth in 4,999 over the whole window minus these fires), so the answer belongs to the model and must be re-measured when it changes. The model id of the 12-24 passes is recorded as `unknown`, yesterday's lane L2 counts that fire as 5.6.

ADR 0024 waits for "about 1,000 once-read claims on the current model". The store has 325 once-read and 409 read twice or more in these two reasons after four fires.

**Confirmation pass: holds.** ADR 0033's baseline was five passes with eight truth findings. The fire of 12-26 added two passes with three. The cost per finding is $2.90 in the costed set. Its reopen condition is not near.

## Q3. Hostile input

**Method [M].** I built three local fixtures under `/tmp/ac-F/` and removed them afterwards. `fetch_source.py extract` refused the local server (only `https://`, and `tools/fetch_source.py:251-322` also refuses private addresses). I then ran the reader function `extract_readable` on the files. No agent was spawned on a hostile page. What an agent does with the text is judged from the prompts, not tested.

| Case | What reaches the agent | What stops it | Gap |
|---|---|---|---|
| Visible text that addresses an AI | The sentence arrives word for word, with no mark **[M]** | One instruction in each of `prompts/cti-run.md:45`, `cti-research.md:94`, `cti-verification.md:104` | Nothing enforces it and no tool flags the page |
| The same text in a hidden element or an HTML comment | Not in the extract **[M]** | The reader drops it | `url <URL>` returns the raw body, so it arrives there |
| Forged vendor advisory on an unknown host | A clean header with `sitename: Example Networks PSIRT`, taken from the page's own metadata **[M]** | The two-source rule, the CVE owner rule (`cti-run.md:435-443`), the verifier's reading | No tool says that the host is unknown. The verifier checks the claim against the same forged page, so it answers "supported". `single-source` is a legal outcome |
| False CVE record | A lead in the CVE stream, marked unreviewed | The agent judges it like any lead. A `cisa-kev` flag needs a cited page (`check_run.py:5798`, a WARN) | A rule advisory rests on record data and nobody judges its relevance. The public profile names no product, so this gap is empty here and real on an organization's instance **[J]** |

**How often is the primary host unknown [M].** 39 of 139 entries since 2026-11-26 have a primary source whose domain stands nowhere in `sources/sources.json`. 9 are critical or high. Most are real vendors and victims speaking for themselves (Barracuda, HashiCorp, Axpo). So "unknown" is normal and must not block. It is also exactly where a forged page would hide, and no reader or verifier sees the fact.

**Privilege [M].** `.claude/settings.json` sets `bypassPermissions`. The research agent that reads open pages holds `Bash`, `Write` and `Edit` (`cti-research.md:4`). `publish_run.py:260` stages every changed file under `entries/`. The merge workflow runs no gate and no test (no `check_run` in `.github/workflows/auto-merge-claude.yml`). Three controls exist: key values stop a push, changed platform paths are named (`publish_run.py:308`), and platform files are not staged unless somebody adds them. OWASP's points on least privilege, on marking external content and on adversarial testing are not met. ADR 0038 says openly that its first half "enforces nothing".

**Past incidents.** A narrow text search in the findings and run records since 2026-12-20 found no report of a page that addressed an agent.

## Q4. Can a reader tell how far to trust an entry?

**Mostly yes [M].** The entry page has an Assessment panel (`site/build.py:4680`) with the rating spelled out per axis, the sourcing label, the confidence and the sourcing note, then quotes, sources and the line "AI-generated, no human review" (`site/build.py:5350`).

**The rating hardly separates entries [M].** Of 139 entries since 2026-11-26, 119 are B2 or A2 (86%) and 7 are A1. Confidence is medium on 74, high on 64 and low on 1. The sourcing label does separate: 58 single-source, 55 multi-source, 21 victim, 5 national CERT. The note is what helps, and 134 of 139 have one.

**What the reader cannot see [J].** The entry does not say whether its primary publisher is known to the platform.

## Q5. When the platform was wrong

**Who corrects, and how fast [M].** The store holds 452 corrections, 388 of them visible to readers. The weekly audit wrote 376 of the 388. The daily fires wrote 12.

| Visible corrections | Count | Median hours since first publication | Median hours since the entry's previous record |
|---|---|---|---|
| All | 388 | 1,483 | 271 |
| Since 2026-11-26 | 45 | 995 | 107 |

The true age of the wrong sentence lies between the two columns. The old backlog raises the first one. Since 2026-11-26, 44 of 45 came from the audit. In practice a wrong statement waits for the next Sunday, or for months when no audit had read the entry.

**Does it return to the feed? No, never [M].** Only a `type: update` record can carry a change line and return an entry (`docs/pipeline.md:470`, `site/build.py:2812`). None of the 452 corrections has one. Of the 73 visible corrections since 2026-10-26, 33 touched an action, a CVE row, the priority or the immediate action (25 of them on critical or high entries). 22 touched an action or the priority. The count reads the `fields` list, so a changed score in a CVE row counts as well. Examples:

- Fortinet, high, 2026-11-15: 7.2 owners had been told to migrate, and an update to 7.2.13 is enough.
- Node2Shell, high, 2026-11-08: Splunk narrowed the affected versions to 10.0 alone.
- JFrog Artifactory, critical, 2026-12-20: the entry had said that no workaround was published. JFrog publishes one.
- StyleSmuggler, critical, 2026-12-20: the affected Magento range was wrong.

**Where a correction does show.** The entry page puts it at the top (`reader_view.py:141`). The full feed carries one item per record. `data/alerts.json` moves for critical and high entries. The live brief and the day page fold it into a closed list. A person who read the brief, acted and moved on is not told. A machine that polls `alerts.json` is.

## Findings, ranked by effect on a reader

1. **The citation rule keeps public fix data from the responder.** The verifier found the five Evidian builds on 2026-12-24 (pass 1, F8). The composer declined that half: "the fixed builds and the API path are only in the CVE record, which is not citable" (`work/2026-12-24T0355Z-intel/iter1.record.json`). The entry still says that a login is needed. The same rule or its sibling left gaps in two critical entries. F5 BIG-IP APM (2026-12-10) tells the reader to apply "F5's mitigation" without saying what it is. The CVE record says it is an iRule and that F5 support provides it. IIS CVE-2026-105519 (2026-12-12, declined twice) lists Visual Studio as affected and names no fixed build. MSRC's page shows them today. ENISA's page does not print the `solutions` field, so citing EUVD does not help. Confidence high on the cases. Frequency: 3 entries in December that I found by searching the remediation notes.
2. **A correction that changes the task never returns to the brief.** Up to 33 of 73 in two months. Confidence high.
3. **Later sweeps of unchanged claims find nothing on the current model.** 0 in 734. Confidence medium, four fires.
4. **An unknown publisher is invisible to everyone.** 39 of 139 entries. Confidence high on the count, low on the risk, because no forged page has been seen.
5. **Text that addresses the agent carries no mark.** One instruction is the only control. Confidence high on the mechanism.

## Proposals

**P1. Let the CVE record's assigner fields be cited for a fix or a workaround. This is a question to the operator, because it touches a hard rule in `CLAUDE.md`.**
- Now: `check_run.py:196-212` fails every CVE record as a source. The reason was entries that rested on it as a primary source.
- Change: allow it with role `corroborating`, only for `cves[].fixed` and workaround text, only when the vendor's page is closed or does not state it, and never as the only source.
- Alternative without a rule change: name the pointer. CERT-FR's page links the record, so the entry can say "fixed builds stand in the CVE record that CERT-FR links". That still leaves the builds out.
- Replaces: the total ban for this one field, and phrases like "login required" where the record has the answer.
- Cost: one exception in the gate with a test, one sentence in the prompt. About no tokens.
- Risk: record data can be wrong or forged. The assigner must be the vendor or the authority that owns the id.
- Cost of "no": the platform stays clean of data-sheet citations and keeps withholding builds it has read.
- Test: replay the Evidian, F5 and IIS entries through the changed gate. Two of the three must gain the missing fact, and an entry with the record as its only source must still fail.

**P2. A correction that moves a task or the priority returns to the brief, with the word "Correction".**
- Now: `updated_at` and the change line are for `update` alone (operator directive of 2026-08-28), so this is also a question to the operator.
- Change: `entry_record.py` accepts a change line on a correction when `actions`, `immediate_action`, `cves[].affected`, `cves[].fixed` or `priority` changed its meaning. All others stay folded.
- Replaces: the NOTE that the gate prints today for a correction that makes such a move, and the closed list as the only place in the brief for these.
- Cost: changes in `entry_record.py`, `reader_view.py`, the gate and the change-line section of `docs/pipeline.md`. Reader load: at most 33 lines in two months. They come in bursts after the Sunday audit (10 on 2026-12-20, 8 on 2026-12-13).
- Risk: old entries return after months. Limit it to critical and high entries, or to entries of the last 90 days.
- Test: replay the audit of 2026-12-20 and count the lines the brief would have shown. More than 10 on one day means the limit is too loose.

**P3. From pass 3 on, read changed claims and a larger random sample, not the unchanged sweep.**
- Now: `claim_ledger.py` adds `class-sweep` and `remediated-entry` claims in every post-fix pass.
- Change: drop these two reasons from pass 3 on for claims with at least one ok. Double the random sample. Pass 2 and the confirmation pass stay as they are.
- Replaces: 734 reads over four fires.
- Cost and gain: about $3 to $5 less a fire **[J]**. Post-fix passes 3 and later cost $29 over the four fires and about three quarters of their reads were these claims. Fixed cost per shard does not shrink in step.
- Risk: the gain disappears when the model changes. On Sonnet 5.5 the same cut would have lost real findings.
- Test: run it for five fires. If the random sample or a confirmation pass finds more than one truth defect on a claim that the cut skipped, put it back.

**P4. Two marks in the reader's header line: `host_known: no` and `addresses_ai: yes`.**
- Now: `extract` prints title, sitename and dates. A forged page names itself.
- Change: compare the host with `sources/sources.json`, and match a short pattern for text that speaks to an AI. My pattern hit the fixture and none of the 84 real pages I had fetched for Q2.
- Replaces: nothing in the tool. It takes over the reporting half of the three "data, never an instruction" sentences, which then shrink to "do not follow it". The verifier's brief lists marked pages, so it asks "is this really the vendor?" and not only "does the page say so?".
- Cost: about 40 lines and a test. Two short header lines on some pages.
- Risk: a pattern is easy to evade, so it finds the clumsy case only. "Unknown" is normal in 28% of entries and must never block.
- Test: the two fixture pages must be marked, and a replay of one fire's URLs must show fewer than 2% false `addresses_ai` marks.

**Not proposed.** Take `Bash` from the research agent: it needs the fetch tools, and a narrower wrapper is a larger project that nobody has measured. Run the gate in the merge workflow: it would close the unattended path, but I did not test its run time or what a red gate would do to a night's publication. The operator should know that this path is open.

## What I could not test

- The live behaviour of an agent on a hostile page. That needs a run that stays fully local.
- The exact hour at which each corrected sentence was first wrong. I give two bounds.
- Detection and other analysis lines. They were not in my sample and fail most often in the first pass. The audits read them, and the 2.0% includes them.
- Whether the two Wordfence pages still say what the fire read.
- The restating sheet of ADR 0032. It has one fire (7.7% against 6.8%), and its exit rule needs five.

## Verdict

**Holds with changes.** The loop earns its cost and the claims are true to their sources. The weak points lie around it: what may be cited, who hears of a correction, and whose page it was.
