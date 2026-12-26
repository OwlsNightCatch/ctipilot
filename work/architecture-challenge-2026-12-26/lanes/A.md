# Lane A: direction and requirements

**Verdict: holds with changes.** The requirement machinery is built and works in a trial, but it is empty. What steers a fire today is fixed prompt text, a source list that ignores the profile, and an inclusion gate. No reader can see which question an entry answers.

"Measured" means a number from the store or a trial. "Judged" means my reading.

## 1. Standard measured against

| Source, read 2026-12-26 | What it asks for |
|---|---|
| FIRST CTI SIG curriculum, [Priority Intelligence Requirement](https://www.first.org/global/sigs/cti/curriculum/pir) | PIRs are few and well scoped to key decision points ("Less is more"). They are not static: when the environment changes, they and everything they support are re-evaluated. They are not solely the function of the intelligence section. They exist to give decision-quality information instead of "reporting the news" |
| [CTI-CMM](https://cti-cmm.org/) version 1.3 (PDF linked there), sections 3.1, 3.4.1, 3.5, 6.11 and the metrics appendix | Intelligence requirements are the "key gaps in knowledge" the cycle answers. CTI2: program strategy and priorities are documented and aligned with critical assets. Feedback loops align output with needs. Metrics: "Percentage of CTI data sources mapped to stakeholder requirements" and "Return on investment tracking across sources, mapped to PIRs answered" |

Limits. The FIRST curriculum index lists no separate page on collection management, so I judge collection management against the CTI-CMM metrics only. I read the CTI-CMM by section and keyword, not cover to cover.

## 2. Answers

### Q1. Are there explicit requirements with a priority and an owner?

**In form yes, in fact no.** The threat model has a full record type for them. The store holds none.

Measured, record counts on 2026-12-26 (`threat-model/`, `python3 tools/threat_model.py digest` prints "No requirement, event or scenario is active"):

| Record | Count | Priority | Owner | Review date | Link to entries | Checkable afterwards |
|---|---|---|---|---|---|---|
| PIR | 0 | field exists | no `owner` field. A file without `origin: agent` is the operator's | `review_by`, optional | entry `requirements[]` | partly, see F5 |
| RFI | 0 | field exists | `requester`, a role | `ltiov` | `answers[]` | yes, `answer` with an outcome |
| Scenario | 0 | field exists | as PIR | `review_by`, optional | `evidence[]` | yes, `review` |
| Event | 1 (`EVT-2027-wef-davos`) | medium | `origin: agent` | 2027-01-29 | `evidence[]`, empty | yes, `review` |

The requirements that work today stand in four other places:

| Place | What it holds | Priority | Owner | Review date |
|---|---|---|---|---|
| `prompts/research-missions.md` | the standing questions of the four agents | none | none. Agents may edit it (`prompts/cti-run.md:963`) | none |
| `policy_watch` in the profile | six standing topics | none | operator | none |
| PD-11, `prompts/cti-run.md` | four admission tests | none among them | operator (hard invariant) | none |
| `organization` in the profile | sector, region, free text | none | operator | none |

**A contradiction (measured by reading):** ADR 0034 says that agents never write requirements. The questions the agents really work are in `research-missions.md`, which agent sessions changed five times from 2026-12-19 to 2026-12-26 (`git log -- prompts/research-missions.md`: v4.146, v4.151, v4.157, v4.158, v4.161).

### Q2. Does the threat model steer collection?

**Barely. The arrows run from the store to the model, and little comes back.**

*Threat model tasks, fires since 2026-12-01.* The task mechanism shipped on 2026-12-25 (v4.158). One fire has run with it, and it printed 0 tasks. The chain question, search, candidate, entry therefore has **no live sample**.

*Headline watch.* This is the only channel from the model into a slice with live data. Measured with `threat_model.watch_yield` over the intel fires since 2026-12-01:

| Step | Number |
|---|---|
| Fires with a watch | 17 (one failed on HTTP 503) |
| Name searches, distinct names | 170, 26 |
| Headlines shown to S3 | 172 |
| Findings items that open with the watch | 5 (2 borderline) |
| Entry records | 1, an update on the Akira takedown |
| Items another route had found first | 5 |

This overlaps the baseline in ADR 0034 (180 headlines, 5 findings, 1 record over 17 fires). It is not an independent confirmation. ARTEX and Akira gave all 5 items. The other 24 names gave none.

*What found the items instead.* Measured over all S1 to S4 findings of the 31 intel fires since 2026-12-01. I classified the start of each `discovery_trace` by keyword and matched items to entries by a shared source URL. The classes are approximate.

| Route | Items | Led to an entry or update |
|---|---|---|
| Source listings and feeds | 470 | 179 |
| KEV and EUVD | 76 | 59 |
| Press sweep | 59 | 26 |
| Revision watch | 46 | 36 |
| Open search | 42 | 7 |
| Backlog | 17 | 12 |
| Threat watch | 5 | 1 |
| **Total** | **715** | **320** |

The threat model started 0.7% of the items and 0.3% of the results.

*The reverse direction, measured:*
- 0 of 1,315 entries carry `requirements`. 0 entries stand as evidence in a record.
- All 26 watched names were in the store before a fire first watched them. That follows from the design: the names come from the entries.
- The landscape is rebuilt from the entries on every call.
- The one record that looks forward is the Davos event. A fire wrote it before any entry about it. The question that prompted it stands in the S2 mission text, which names the WEF, not in the model.

*Prediction.* `threat_model.py hit-rate`: the top rows carried 44 of 64 (69%) critical, high and home-incident entries, and 40 of 69 (58%) of all others. The 11 points between them are the model's value. ADR 0034 itself says that part of it comes by construction from the home-incident rows.

### Q3. Can a reader see which requirement an entry answers?

**No.** The path is complete in code: `requirements[]` in the frontmatter, "Answers" on the entry page (`site/build.py:4924`), the list on the threat model page, the JSON export. It is empty for every entry.

The reason for admission is also lost. `work/<run-id>/triage.json` gives each published item a disposition, a priority and an update target, but no reason and no PD-11 test. Dropped items do get a reason. So neither a reader nor the audit can ask "why is this here" of a published entry.

Why it matters (measured): 56 of the 121 entries found since 2026-12-01 carry neither the region `switzerland` nor the sector `public-sector`. 18 of the 56 are critical or high. In 17 of the 56 the body names Switzerland or a public body in any form (keyword search). Most will be right, because a flaw in a common product concerns everyone. The entry does not say so.

### Q4. What changes if the profile changes tomorrow?

Trial: `tools/fixtures/filled-profile.yaml` (a bank, region `dach`) against the shipped profile, in two scratch copies of the repository. Composed with `compose_prompts.py --write`, planned with `plan_sweep.py --no-probe`. No feed or search was read.

| Text a fire reads | Lines | New or changed lines |
|---|---|---|
| `prompts/cti-run.md` | 967 | 43 |
| `.claude/agents/cti-research.md` | 401 | 44 |
| `.claude/agents/cti-verification.md` | 284 | 11 |
| `prompts/verification.md` | 83 | 1 |
| `prompts/research-missions.md`, `quality-audit.md`, `computed-advisory.md` | 349 | 0 |
| Slice S1 / S2 / S3 / S4 | 262 | 5 / 0 / 0 / 6 |

About 5% of the prompt lines change (99 of 2,084). They are the right lines: identity, watchlists, scope rules, policy watch, and three standing duties for products, suppliers and services. A third copy with the README's example PIR, RFI and scenario put 3 more questions into S1 and S3. **The mechanism works.**

What stays the same although the organization differs:
- **The sources.** The S2 slice is identical record for record. The bank still gets `ncsc-ch-focus`, `bacs-press`, `ag-ch-medienmitteilungen` and `bs-ch-medienmitteilungen`. None of the 376 active or candidate source records has a region or sector field. I found no step in `docs/customization.md` that tells an organization to choose sources.
- **The missions.** The S2 mission names "in Switzerland the WEF each January" for every organization.
- **Past drops.** Nothing reads them again when the profile changes (F3).

Time to show: the instructions change with the next fire. Fires run daily at 03:55Z, so within about 24 hours, longer after a missed fire (none ran on 12-08 and 12-09). The source list changes only when somebody edits it.

## 3. Findings, ranked by effect on a reader

**F1. Fires guess what the organization runs, against the platform's own rule.** ADR 0030 says that a product that is not listed is unknown, never excluded. Measured: of 379 `borderline-drop:` lines since 2026-12-01, 81 name a CVE. In 10 of these 81 (read by hand after a keyword filter that gave 16) the reason includes that no Swiss or constituency use is known. With an empty attack surface nobody can know that. Two of the ten were published later:
- ServiceNow CVE-2026-138442, dropped 2026-12-18 with "no Swiss self-hosted exposure shown". The audit published it on 2026-12-20 as `high`, exploited. About 60 hours lost.
- Movable Type CVE-2026-144980, dropped 2026-12-23, published 2026-12-24.

These drops named other reasons too, so the guess is a contributing cause, not the proven one. The pattern outlived the v4.157 drop rule: on 2026-12-26 imperia CMS was dropped with "niche product, no Swiss use". Yesterday's review names ServiceNow in its wrong-drop pattern but puts it down to missing exploitation, KEV or proof of concept. The guessed estate is the part it does not name.

**F2. No stated question stands behind a published entry.** See Q3. A hunter cannot filter by question, and the audit cannot tell which question went unanswered for a month. Example: six policy topics are swept every fire, and the store has gained 0 `policy` entries in December and 2 in November. No tool reports that.

**F3. Some reopen conditions can never fire.** 47 of 379 drop lines reopen on a Swiss or constituency deployment, customer or use (keyword match), 12 of them with a CVE. No tool looks for that. Scanning is forbidden, rightly. A dropped CVE returns only on exploitation, a public exploit or the critical rule (`docs/vulnerability-layer.md`, table "New fact"). A changed profile is not in that table.

**F4. The profile does not reach the source list.** See Q4. This does not hurt the shipped profile, whose sources fit it. It hurts every other organization, and "Adaptable" is goal 7.

**F5. "Asked" means printed, not searched.** `asked_tasks` (`tools/threat_model.py:174`) reads the task keys from `probe.json`, which the planner writes before any agent starts. If an agent skips the question, a weekly question waits a week. The agent's note `<id>: nothing found, searched <what>` is free text. The gate checks only that a named requirement exists (`check_entry_requirements`, `tools/check_run.py:647`). No live case yet, because no question exists.

**F6. The home region matches one exact tag.** For `home_region: dach` an entry tagged only `switzerland` does not count as home (`site/threat_landscape.py:320` and `:420`). Measured: 47 of the 53 Swiss incidents are invisible to a `dach` organization. It sees 28 home incidents where 75 carry one of the two tags. The fixture itself uses `dach`. No effect on the shipped profile.

**What holds:**
- The profile as single place of organization values, composed into the prompts (ADR 0005). The trial changed what it should.
- "A match admits nothing" (ADR 0034). With 58% of ordinary entries matching a top row, admission by match would be noise.
- Operator-only requirements. FIRST says the intelligence section alone must not set them.
- Dates decide, not fires (ADR 0034, 0035).

## 4. Proposals

**P1. Turn the mission questions into at most six owned PIRs.**
- *Is:* questions in `research-missions.md` and `policy_watch`, without priority, owner or review date.
- *Alternative:* the agent drafts five or six PIR files from them. The operator edits and accepts them. The slices already print due questions.
- *Replaces:* the question sentences of `research-missions.md` (its working-method sentences stay) and the `policy_watch` list. The WEF sentence goes, because the event record now does that work.
- *Pilot, measured:* I sorted the 121 December entries into five draft questions by metadata only. Edge, identity and web flaws 44, supply chain 20, home incidents 18, extortion 4, state actors 2. 41 matched none, 10 of them `high`. So the label separates entries, and it shows what is published without a question.
- *Cost:* one operator session of about an hour (judged). Prompt text about neutral. A migration of `policy_watch` in the composer, its tests and the instances.
- *Could break:* a PIR that is too broad labels everything. A PIR could be misread as a filter. PD-11 must stay unchanged.
- *Test:* two agents label the 121 entries independently against the draft. Keep it if they agree on 80% and no PIR takes more than half.

**P2. Record the admission reason of each published item.**
- *Is:* `triage.json` gives a reason for drops only.
- *Alternative:* each `publish` row gets `test: a|b|c|d` and, where one fits, the PIR id. The id goes into the entry's `requirements`.
- *Replaces:* the free-text clause that PD-11 asks for on every borderline include.
- *Cost:* a few tokens an item, one check in the gate.
- *Could break:* agents may fill it by habit. The audit samples ten a week.
- *Test:* one fire, then a cold reader assigns the test from the entry alone. Compare.

**P3. Forbid the guessed estate as a drop reason.**
- *Is:* "no Swiss use known" stands in drop lines and in reopen conditions.
- *Alternative:* for a product, only a `scope:<rule-id>` may say "not in use here". The gate warns on the phrase in a CVE drop line. A reopen condition must be a fact that a tool or a public source can show.
- *Replaces:* the reopen form "on a Swiss deployment". An incident without a Swiss victim is a different case and stays a valid drop.
- *Cost:* one pattern in `check_run.py`, one sentence in PD-11 in place of an existing one.
- *Could break:* more niche products may pass. The mechanics rule of Phase 2 item 8 still applies to them.
- *Test:* replay the ten drops without the phrase and count how many still have a sufficient reason.

**P4. Give the headline watch's name slots to the questions.**
- *Is:* ten names from the store a fire, 1 entry record in 17 fires.
- *Alternative:* keep the ranked names, which gave all 5 items. Give the five rising and rotating places to the `search_terms` of PIRs and RFIs, which today only search the store.
- *Replaces:* those five name searches.
- *Cost:* neutral in calls. It needs P1 first.
- *Could break:* a rising name may be seen later. The source feeds found 5 items on watched names first.
- *Test:* yield over 14 fires against 5 items and 1 record. The exit rule of ADR 0034 stays.

**P5. For instances: give sources a region, and let `dach` contain its countries.**
- *Is:* no region field on 376 records, and an exact tag match for the home region.
- *Alternative:* a `regions` value on the records in category `ch-eu`. The planner puts records outside the home region into the rotation, never out of the list. One map of region to member regions serves every home-region test.
- *Replaces:* the category `ch-eu` as stand-in for "home", and the exact match.
- *Cost:* one tagging pass and about a day of work with tests (judged).
- *Could break:* the order of the shipped S2 slice. It must stay identical for `switzerland`.
- *Test:* repeat my trial. The bank's S2 slice must differ, the shipped one must not.

**Order:** P3 first (cheap, touches misses). Then P2 and P1 together. P4 after P1. P5 only when a second organization is real.

## 5. Question to the operator

The threat model has 2,525 lines of code and 1,086 lines of tests for one record. It is one day old and you asked for it, so its emptiness proves nothing yet. **Will you write or approve three to six PIRs?** If yes, P1 fills it at little cost. If no, the platform is a sector-wide watch with a gate. Then the PIR and RFI part is unused weight, and P2 with the four PD-11 tests is the honest form. The events and the profile duties are useful either way.

## 6. What I could not test

- Whether agents answer a printed question well. No live fire has had one.
- Effects of v4.157 to v4.162. One fire has run on v4.160, none on v4.161 or v4.162.
- Probed slices under the filled profile. I ran without feeds, so press and supplier searches are read from code, not measured.
- Whether the 56 entries without a home or sector tag are relevant. I counted tags and words, not value.
- The counts by keyword (routes, reopen conditions, body mentions) carry some error. Only the 16 estate-drop hits were read by hand.
