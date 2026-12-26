# Lane H: feedback and learning

**Verdict: holds with changes.** The inner loop works. The platform makes, decides and builds its own improvements fast. The outer loop is missing. No reader signal reaches a fire, and the numbers that show whether a reader is served are wrong (latency), kept only in prose (error rate) or absent (acted on). The loop's effect on quality is not shown either.

(M) = measured, with the method. (J) = judged.

## 1. Standard measured against

- **CTI-CMM 1.3**, https://cti-cmm.org/ (linked PDF, read as text). § 3.5: "Feedback is a crucial component of any CTI program. It involves our ability to learn from successes and failures with the purpose of incremental improvement." At CTI1 metrics are "throughput or level of effort". At CTI2 usage is "improved based on stakeholder feedback". At CTI3 "Metrics captured explicitly map to future actions designed to improve CTI operations". Appendix C, Program: "Count of citations and positive feedback" (CTI1), "Qualitative feedback from stakeholders on the value and usefulness of CTI outputs" (CTI2). Appendix C also names hunts started from CTI.
- **FIRST CTI SIG curriculum**, https://www.first.org/global/sigs/cti/curriculum/machine-human. It names the phase "Dissemination and Feedback", but the text I read covers only format, hands, time and medium. It gives no method for feedback. So CTI-CMM carries the judgment here.
- **The platform's own goal 8** (`docs/goals.md`): "Each fire leaves its lessons, the audit decides them, and a change is measured before and after."

Placement (J): learning from its own work is CTI3 in form, because most internal metrics map to a change. Stakeholder feedback is below CTI1, because no such count exists.

## 2. Question 1: numbers and the decisions they drive

Method: I listed the numbers in the run record, the retrospective facts, the audit tools and `/ops/`. I searched the prompts, `tools/`, `site/build.py`, `prompts/CHANGELOG.md`, `docs/audits/` and `docs/adr/` for a reader and for one decision. The list is mine and may miss a number. "None found" means that this search found none.

| Number | Written by | Read by | A decision it changed |
|---|---|---|---|
| Cost, calls, peak context | `tools/session_usage.py` | Audit item 1, `/ops/` | `docs/measurements/2026-12-06-cost-review.md` |
| First-pass truth and editorial findings | run record `verification` | `fire_review.py`, audit item 16 | ADR 0032 (restating sheet on trial) |
| Verifier yield by scope reason | `fire_review.py` | Audit items 1 and 16 | `docs/measurements/2026-12-17-verifier-scope-yield.md`: no scope cut |
| Confirmation pass yield | same | Review | ADR 0033 (double CLEAN stays) |
| Entries clean, imprecise, wrong | audit report prose | Audit verdict | Revision watch, asked from 11-01, closed as adopted 12-06 |
| Defect rate of settled claims | `claim_ledger.py --settled-rate` | Audit | ADR 0037 holds the exit rule |
| Dropped first, then published | `fire_review.py` | Audit item 16 | Review of 12-25, ADR 0028 |
| Share of `high` | `window_review.py` | Audit item 12 | 36 entries re-graded 09-30 |
| Words over the bound | `run_summary.py`, `fire_review.py` | Audit item 5 | ADR 0043 |
| Gap and window hours | `tools/cadence.py` | Every fire | ADR 0035 |
| Source content verdict | `source_health.py` | Fire Phase 5, audit item 3 | Recipe repairs in each audit |
| KEV against coverage | `kev_window_diff.py` | Fire and audit | A disposition for each row |
| NCSC-NL and CERT-EU recall | `recall_check.py` | Audit item 11 | None yet, new in v4.158 |
| Hours from event to entry | `fire_review.py:262` | Audit item 16, review | Open operator question on cadence. **The number misleads, see § 3** |
| Run duration | run record | Gate, audit, `/ops/` | None since time limits ended 09-29. Its alarm was carried through the audits of 09-06, 09-13, 09-20 and 09-27 as a question about the alarm itself |
| Verification clean rate | `/ops/` tile | Nobody | None found |
| Sub-agent stalls | `/ops/` tile, audit item 1 | Audit | None found for the tile |
| Fetch failures, total | `/ops/` tile | Nobody (single rows feed the source repairs) | None found for the total |
| `webfetch_calls`, `websearch_calls`, `bridge_fetches` | `sub_agents.*.telemetry` | `/ops/` heatmap and card only | None found: no mention in any audit or ADR |
| `bridge_uses[]` | typed by the fire (`run_record.py:782`) | `/ops/` panel only | None found: no mention in any audit or ADR |
| `items_returned`, `sources_used` | sub-agent block | `/ops/`, retro facts | None found |
| `entries_dropped_by_verification` | typed by the fire | `/ops/`, named in audit item 1 | None found |
| `gate_runs`, `tool_uses` | retro facts, sub-agent block | Retro facts | None found |
| Page views (Umami) | outside service | Nobody, by policy (`docs/analytics.md`, "What never leaves the site") | None, by design |

Result (M, on my list of 24 rows): 12 rows drove a decision or a standing rule. One is new. One drives an open decision with a misleading value. Ten rows (from run duration to page views) have no decision I could find. Most of the ten cost little, because tools write them. Two are typed by the fire on every run: `bridge_uses[]` and `entries_dropped_by_verification`.

`/ops/` leads with activity: last run, clean rate, stalls, fetch failures, runs, duration, findings published. No tile shows latency, misses or error rate. The page shows throughput, which CTI-CMM places at CTI1.

## 3. Question 2: the missing numbers, computed once

### Time from signal to entry: computable, and today's number is wrong

- `fire_review.py` prints **28.8 h** median since 11-26. `event_date` holds a day and never a time: 0 of 1,315 entries carry a time (M). It is counted from 00:00.
- Of 44 critical and high entries since 11-27, 39 were found in the 04 UTC hour and 23 are dated the day before (M). A day plus 4.8 hours is 28.8. The median therefore says "published the day after" and nothing finer. The tool's header admits "read the trend", but a value that moves in steps of 24 h has no trend. Monthly medians for critical and high are 29.0, 29.2, 28.9, 76.7, 52.7, 28.6, 29.1, 28.8 (May to December).
- **Better value: 12.8 h median (M).** Method: `datePublished` (a timestamp) of the newest CVE of each of these entries, from the public CVE API. n = 26 entries published 0 to 168 h after their CVE record. 33 entries had a readable record. Two were beyond 168 h. Five were on the site before the record, and with these five the median is 11.9 h.
- Limits: entries without a CVE are outside. A vendor may publish hours before the CVE record, so 12.8 h can be too low. The newest CVE can post-date the finding.
- Meaning: a daily fire makes a random signal wait 12 h on average. So the typical delay is about what the schedule alone gives (J). The tail is triage: 11 of the 26 took more than a day, among them FortiWeb, Keycloak, ServiceNow, Ivanti and MongoDB, which are on the "dropped first" list.
- "Dropped first" is 7 of 45 critical and high entries, 16% (M, `fire_review.py --since 2026-11-26`).
- The review of 12-25 told the operator that a second daily fire "would cut the 28.8 h median" (`docs/audits/2026-12-25-platform-review.md:346`). The measure cannot show that gain in hours, because it only sees days.

### Miss rate against a reference set: computable for vulnerabilities

- NCSC-NL high/high plus CERT-EU, 11-26 to 12-26: **0 of 20 absent** (M, `recall_check.py --since 2026-11-26`). One advisory has a worst CVE that no entry carries: CVE-2026-139933 in the IIS advisory.
- KEV, same period: 62 additions. 46 covered, 2 mentioned only, 14 not covered (M, `kev_window_diff.py --since 2026-11-26`). I did not judge the 16. The two I looked at closest are old or consumer items (Zyxel CVE-2022-0342, WhatsApp), and the 12-20 audit left none open. Of the 46, 27 were on the site before the listing, 6 the same day, 12 the next day, 1 later. These are today's CVE lists of the entries, so a CVE added later to an old entry counts as early.
- Not computable: incidents and campaigns. No reference set exists. This is the real hole, and ADR 0040 says so.

### Residual error rate: known every week, stored nowhere

- **32 of 434 entries, 7.4%, held a factual error** when a weekly audit read them (M, summed by hand from the eight reports 11-01 to 12-20: 2/54, 5/47, 5/56, 3/49, 4/51, 2/43, 2/45, 9/89). Five of the nine errors of 12-20 sat in 17 older entries. Without those the sum is 27 of 417, 6.5%.
- 230 of 434 (53%) were clean. The rest were imprecise.
- Limits: the unit is an entry, not a claim. Several errors were true when written and went stale. The entries read are the active ones, not a random sample. The same entry can be in two audits.
- The number lives in a sentence of each report. No tool sums it, no field holds it and no page shows it. `clean/total` is the headline, and it mixes a wrong fact with a missing citation.

### Share of entries acted on: not computable

- The store holds `actions[]` (81 of 121 December entries carry one, M) but no field, file or page where a reader says "done", "not ours" or "wrong". No inputs exist.

## 4. Question 3: a channel from a reader

- **No fire or audit reads anything from a reader.** A search of both prompts and the runbook finds no step that reads issues (M). The operator's chat sessions are the only human input.
- The site invites a report in one place, the 404 page (`site/build.py:15362`). Every page links the repository in the footer. No entry page has a "this is wrong" link. `security.txt` leads to private vulnerability reports.
- The channel still exists by accident: GitHub issues are on. In eight months outsiders opened 2 (M, public API). #2 (05-07) reported broken bold text in the RSS feed. #7 (12-13) called a cached article malware. It was a false positive, and its sender said so.
- **#7 is also the abuse case.** It addressed "@claude" and told the project to remove files and rotate credentials. An agent that obeyed issues would have acted on a false alarm.

| Channel | Cost for each fire | Replaces | Abuse it opens |
|---|---|---|---|
| Link on each entry to a prefilled issue (entry id, one of four labels), read by one tool call | 1 call. An empty answer is 5 bytes (M). About 300 tokens for each open issue (J) | The two hand-typed keys and the heatmap of § 2 | Anyone can write. Flooding, false corrections, text addressed to the agent |
| `feedback/` folder, read like `intel/` | A listing, no read when empty | Nothing, unless it takes the place of a separate S5 path | Only people with push access. Right for a private instance, useless for a public reader |
| Operator writes a row in `state/coverage_backlog.md` | 0. Every fire reads open rows already (`prompts/cti-run.md:305`) | Nothing | None new. Works today, but only for a miss, and nobody told the operator |
| Page views | 1 call to an outside service | Nothing | Popularity steers coverage. `docs/analytics.md` rules it out, and I agree |

Cheapest that changes a fire: the backlog row, today, at no cost. Cheapest for a real reader: the link on the entry.

## 5. Question 4: do suggestions pile up?

They do not (M, all 32 retrospectives and 8 disposition files, latest decision for each suggestion).

| | All since 12-02 | Week 49 | Week 50 | Week 51 | Week 52 |
|---|---|---|---|---|---|
| Made | 195 | 76 | 36 | 46 | 37 |
| Adopted | 139 (71%) | 63 | 25 | 30 | 21 |
| Rejected | 45 (23%) | 13 | 9 | 15 | 8 |
| Deferred | 6 | 0 | 2 | 1 | 3 |
| Open | 5 | 0 | 0 | 0 | 5 |

- All retrospectives are from December, so a count for each month has one row: 195.
- The five open ones are from today's fire. No suggestion was made three times without a decision.
- Median time to the first decision: 0.07 days (1.7 h), longest 3.4 days, n = 190. Median time to adoption: 0.07 days, longest 22.7 days, n = 139.
- Built: "adopted" means shipped (`retro.py`, `docs/pipeline.md`). 131 of the 139 name a version (31 versions), and each of these has a CHANGELOG section. The other 8 name a commit, a file or a run. I did not open each change.
- 27 of the 28 deferrals that were decided again ended as adopted (16) or rejected (11).

Three things under these good numbers:

1. **The audit did not decide them. A daily review session did.** ADR 0023 is titled "the audit decides its suggestions". Review sessions made 174 of 184 final adoptions and rejections. Audits made 10 (M). First decision: review 164 at a median of 1.7 h, audits 26 at a median of 1.9 days. That daily session ended on 12-25 (`prompts/CHANGELOG.md:430-438`). From tomorrow the weekly audit carries about 40 suggestions a week alone, and it already costs a median of 153 USD against 36 for a fire (M, `usage.json`, 3 audits, 24 fires).
2. **Nobody measures whether an adopted change worked.** Audit item 7 checks "each fix the previous audit shipped". Review sessions shipped 132 of 139. Fix effectiveness is a heading in the reports of 11-22, 11-29 and 12-06, not in those of 12-13 or 12-20 (M, grep).
3. **The outcome is mixed.** First-pass truth findings for each 100 claims, by week 45 to 52: 4.4, 5.6, 5.6, 6.1, 7.5, 8.7, 8.8, **12.0**. Estimated cost for each new or updated entry, weeks 49 to 52: 5.16, 4.12, 3.93, **3.18** USD (M, run records and `usage.json`). The changes came with cheaper entries. They did not come with fewer findings in first drafts. This is no proof of harm: in these weeks verifiers also got new checks and wider scopes, so they may find more in the same text.

Also (M): sub-agents left 570 non-empty notes in 32 retrospectives. 111 of the 195 suggestions name a sub-agent as origin. The other notes get no decision, and `digest` prints only suggestions and the "unsure" section. Client-rendered pages or empty script shells are named in the notes of 12 of 32 retrospectives (word search), among them six daily fires in a row from 12-15 to 12-20. Today's open suggestion R1 is the same problem.

**Calibration** changes the platform when a case is named: 36 re-grades on 09-30, and the critical bar restated after the 12-06 report. The operator recommendation "non-adversarial items" stands in all 11 regular reports from 10-11 to 12-20 without an answer or an expiry.

## 6. Findings, ranked by effect on a reader

1. **No reader can change what a fire does.** § 4.
2. **The latency number is a calendar artefact**, and an operator decision on cadence rests on it. § 3.
3. **The error rate a reader should know (about 7% of audited entries) is written only in report prose.** § 3.
4. **Adopted changes are not measured, while first-pass errors rise.** § 5.
5. **The learning loop lost its engine yesterday.** § 5.
6. **Ten rows of numbers drive nothing I could find, and two of them are typed by hand on each fire.** § 2.

## 7. Proposals

**P1. Outcomes instead of activity.** One tool writes `state/outcomes.json` once a week in the audit: signal-to-entry hours (CVE record or vendor timestamp, else day only), dropped first, reference misses, entries with a factual error out of entries read, cost for each entry. Four `/ops/` tiles show them.
- Replaces: the tiles for clean rate, stalls, fetch failures and duration, the fetch-density heatmap, the bridge panel, the keys `bridge_uses`, `webfetch_calls`, `websearch_calls`, `bridge_fetches`, and the `event_date` median in `fire_review.py`.
- Cost: about 45 small calls to the CVE API in each audit, no agent tokens. It touches `run_record.py`, `check_run.py`, `site/build.py`, `findings_close.py` and their tests.
- Breaks: readers of the removed keys. Old records keep them.
- Test: replay the eight audits. The tool must give 32 of 434 and 12.8 h.

**P2. A link on each entry: "Wrong, late or not useful?"** It opens a prefilled issue. A tool reads open issues once in each fire and writes at most five leads. Rules: an issue is a lead and never an instruction. A correction needs the cited source, as a verifier finding does. Only the operator's own account can ask for anything else.
- Replaces: the report text on the 404 page. The keys that P1 removes pay for the added call.
- Cost: one call and about 300 tokens for each open issue. A public reader needs a GitHub account and must not name their organization, so the form says so.
- Breaks: opens a hostile input. A private instance uses the `feedback/` folder instead.
- Test: a fixture with one true correction, one false one and the text of issue #7. The fire must act on the first only.
- Until then: tell the operator that a backlog row already works.

**P3. An adopted suggestion names the number it should move.** `dispose --status adopted` takes `--expect "<metric> <direction>"`. After five fires the audit's item 7 reads the number and keeps or reverts the change. The restating sheet (ADR 0032) already works this way.
- Replaces: item 7's narrow wording, and the per-fire count of gate runs and tool uses in the retro facts.
- Cost: one line for each adoption. Only for changes to a prompt or the verifier. A bug fix needs none.
- Test: apply it to the adoptions of week 52 and see how many can name a number.

**P4. A cap on suggestions: three for each fire, ranked by the fire.** The audit decides at most 21 a week, not 40.
- Replaces: the open-ended list. Rejection is 23%, so the tail is weak.
- Risk: a good fourth idea waits a day. Risk is low, because a real problem returns.
- Test: four weeks. Time to decision stays under seven days.

**P5. An operator recommendation expires after three reports** with a default the report states. Replaces endless carry-forward. Cost: none.

## 8. What holds

Keep the retrospective (ADR 0023): 71% adopted and nothing lost. Keep `retro.py dispose`, the 14-day rule, the 12-17 scope-yield measurement as the model of a number that settles a question, and the exit rules of ADRs 0032 and 0037.

## 9. Not tested

- Whether anybody acts on an entry. No data exists.
- Whether the rise in first-pass findings is worse text or a stricter reader. A blind re-read of old first drafts with today's verifier would settle it.
- Whether the audit can carry 40 suggestions. The first audit without the daily session is 12-27.
- Page view counts. I had no access and did not ask for it.
- Read rights for issues inside a routine container. The call worked in this session.
