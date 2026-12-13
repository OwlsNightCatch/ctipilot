# Fire cost review, v4.64 to v4.73 (closing note of the 2026-12 platform review)

Measured 2026-12-06 from each fire's `work/<run-id>/usage.json` (`tools/session_usage.py`, the prices solved in `2026-12-03-fire-cost-trend.md`) and, where known, the harness's billed `result` event. This note closes the token-use review of the operator's December goal: what a fire costs now, where the money goes, which levers were taken, and which were measured and kept because cutting them would cost quality.

## Trend

| Fire | Prompt | Published | Verifier passes | Estimated USD | Billed USD | Main calls (peak) |
|---|---|---|---|---|---|---|
| 2026-12-04 03:55Z | v4.64 | 3 new, 4 updated | 16 (6 iterations, 3 shards) | 33.90 | 34.58 | 168 (556K) |
| 2026-12-05 03:55Z | v4.66 | 3 new, 4 updated | 12 (4 iterations, up to 4 shards) | 34.77 | | 206 (303K, 2 compactions) |
| 2026-12-06 03:55Z | v4.67 | 0 new, 2 updated | 3 (3 iterations) | 12.55 | 13.37 | 51 (295K) |
| 2026-12-07 03:55Z | v4.88 | 2 new, 1 updated | 5 (3 iterations, 2 shards) | 14.60 | | 93 (302K, 1 compaction) |
| 2026-12-10 03:55Z | v4.120 | 10 new, 10 updated | 25 (7 iterations, 4 shards) | 68.73 | | 393 (303K, 4 compactions) |
| 2026-12-11 03:55Z | v4.120 | 4 new, 13 updated | 29 (8 iterations, 4 shards) | 73.57 | | 356 (303K, 4 compactions) |
| 2026-12-12 03:56Z | v4.120 | 9 new, 5 updated | 32 (8 iterations, 4 shards) | 62.83 | | 298 (304K, 3 compactions) |
| 2026-12-13 03:56Z | v4.120 | 1 new, 4 updated | 9 (5 iterations, 2 shards) | 23.06 | | 133 (290K, 1 compaction) |

A quiet window costs about 12 to 13 USD. A busy one costs about 34 USD, and the difference is almost all verification and the main agent's fix work between passes. The 12-07 fire (v4.88) published two small entries and one update for 14.60 USD: 4.55 for the main agent, 5.96 for research and about 4.1 for five verifier passes, the largest share of which went to re-reading one 59K-character page. Two first drafts over the word bound cost two trim rounds before the first pass, and the findings came mostly from one scope a draft widened beyond its page and one clause joined to a campaign its page does not name.

The one research outlier is S1 on 12-05: 6.99 USD over 195 calls, against 3.37 USD on 12-04, a fire with the same output (3 new, 4 updated). It compacted twice mid-sweep, read its 58K-character slice six times across its three context generations (about 4.7M of its 33.0M cache reads) and rebuilt its ledger by scanning its own transcript (one 29K-character result carried through 71 calls). v4.67 has research agents append a progress line per record as they go, so a compaction resumes from disk instead of from the transcript. The 12-06 S1 did not compact and cost 2.11 USD.

## The busy fires of 2026-12-10 to 12-12 (v4.122)

The first three fires after the 12-07 to 12-09 pause cost 63 to 74 USD each. The verifier loop took 34 to 44 USD of that and the main agent's fix work between passes 13 to 17 USD. Their claim ledgers held 204 to 280 claims, against 56 on 12-07, and nearly every pass split them into four shards. Each shard costs about 1.2 to 2.1 USD whatever its role, so a post-fix pass whose scope is nearly the whole fire costs about what the first pass did. Three causes kept the loop at seven or eight iterations:

- **Overloaded shards.** A cap of four put 50 to 71 claims in each shard. Over every first pass from 12-02 to 12-13, shards of 40 claims or fewer missed 15 defects a later pass found against 91 they found themselves (about 14%). Shards over 45 claims missed 59 against 106 (about 36%). The misses surfaced one pass at a time. v4.122 raises the cap to eight, which keeps a 280-claim fire at about 40 claims a shard.
- **Findings on the run record's notes.** On 12-12 iteration 3 every entry read clean and the only counted findings were two F4 on notes that retold a source. F4 blocks the early exit, so four more passes followed. Eleven of the thirteen counted run-record findings from 12-04 to 12-13 were notes retelling an entry or a source. v4.122 counts only entry findings toward rules 3 to 5, has `ingest` print the rule, limits a post-fix pass to the note lines the fixes changed, and asks the notes to record decisions rather than retell facts. Replayed over the four fires, the new rule changes one decision, the 12-12 iteration 3, from a post-fix pass to the early exit.
- **Restated version tables.** On 12-11 the Xerox Fiery and the IIS entries restated per-model and per-build tables in `cves[]`, the Exposure line, the actions and the summary. They drew 26 of the 50 non-ok verdicts after the first pass, each fix leaving another surface out of step. v4.122 keeps a table of more than four rows on its page and has the restating fields name the update by its identity.

Measured and kept: the class sweep. On the 12-11 post-fix passes 19 of its 596 claim reads came back non-ok (3%), against 8 of 324 for the remediated surfaces (2.5%) and 1 of 93 for the random sample (1%). It finds real defects where the fire has proven weak, so it stays.

Measured on 2026-12-13 over the post-fix passes of the 12-10, 12-11 and 12-12 fires, counted findings (not advisory, not low confidence) per scope reason:

| Reason | Reads | Counted | Rate |
|---|---|---|---|
| changed | 453 | 37 | 8.2% |
| class sweep | 1,657 | 29 | 1.8% |
| remediated surface | 1,224 | 17 | 1.4% |
| random sample | 335 | 1 | 0.3% |

Split by how many earlier passes of the fire had read the claim ok, the random sample found 1 counted defect in 62 reads of claims read ok once and none in 273 reads of claims read ok twice or more. v4.134 leaves those out of the sample. The class sweep still found 14 counted defects in 1,287 reads of claims read ok twice or more, and the remediated surfaces 4 in 750, so both stay whole. Dropped hedges (class `modality`) are the class most often found after the first pass: 7 counted on first passes against 25 on later ones, across the 12-10 to 12-13 intel fires. A mechanical check for them was tried and dropped, because it caught 2 of the 20 such findings on restating fields (the same fires and the 12-13 audit): the hedge sits in the advisory more often than in the entry's own body.

## Before and after, per agent

The cleanest baseline is the 2026-12-02 16:11Z fire on v4.40, the last fire measured before the call-economy work (v4.43 onward). Its numbers come from the session transcript (`2026-12-02-context-anatomy.md`), the later ones from each fire's `usage.json`. Cache reads are the measured quantity that tracks cost most closely, because every call re-reads its agent's context. The 12-03 figure is the billed one (its `usage.json` estimate reads 39.2M).

| Fire | Prompt | New / updated | All calls | Sonnet cache reads | Reads per new or updated entry |
|---|---|---|---|---|---|
| 2026-12-02 16:11Z | v4.40 | 1 / 2 | 562 | 115.8M | 38.6M |
| 2026-12-03 03:56Z | v4.61 | 0 / 3 | 284 | 40.8M | 13.6M |
| 2026-12-04 03:55Z | v4.64 | 3 / 4 | 709 | 128.2M | 18.3M |
| 2026-12-05 03:55Z | v4.66 | 3 / 4 | 836 | 123.3M | 17.6M |
| 2026-12-06 03:55Z | v4.67 | 0 / 2 | 314 | 41.6M | 20.8M |
| 2026-12-07 03:55Z | v4.88 | 2 / 1 | 362 | 44.3M | 14.8M |

A fire with the baseline's workload or a little less now reads about 41M tokens instead of 116M, about 64% less. A busy fire publishing more than twice the baseline's output reads about what the baseline did. At the 12-04 ratio of billed dollars to cache reads, the baseline fire cost about 31 USD, against 12 to 13 USD billed for the comparable fires of 12-03 and 12-06.

Per agent, baseline against the two quiet fires of 12-03 and 12-06 and the light 12-07 fire (two small new entries, one update):

| Agent group | 16:11Z calls / reads | 12-03 calls / reads | 12-06 calls / reads | 12-07 calls / reads |
|---|---|---|---|---|
| Main | 101 / 34.6M | 61 / 13.8M | 51 / 10.8M | 93 / 16.2M |
| Research S1 to S4 | 328 / 57.5M | 171 / 20.0M | 195 / 24.5M | 167 / 19.5M |
| Verifier passes | 133 / 23.6M over 137 claim verdicts | 52 / 5.5M over 50 | 68 / 6.4M over 50 | 102 / 8.5M over 124 |

Verifier reads per claim verdict fell from 172K at the baseline to 51K and 66K on the busy fires of 12-04 and 12-05, where sharding and page-grouped scopes pay most. On quiet fires a pass's fixed start (its definition, the brief, the scope) dominates and a claim costs 111K to 128K. The quality bar did not move to get there: the double-CLEAN gate, the wide post-fix scope and the reasoning effort are the same as at the baseline.

## The weekly audit, before and after

The first audit on the reworked machinery (2026-12-06 14:06Z, v4.81, Opus main agent) against the last audit before it (2026-11-29, billed figures from each routine's `result` event):

| Audit | Billed USD | Opus main USD / cache reads | Sonnet sub-agents USD / cache reads | Haiku USD | Seconds | Spawns | Closing loop |
|---|---|---|---|---|---|---|---|
| 2026-11-29 | 175.13 | 49.01 / 176.6M | 125.03 / 781M | 1.09 | 13,514 | 17 (3 research, 14 verifier) | 8 iterations, about 0.5M tokens a pass |
| 2026-12-06 | 112.13 | 40.94 / 105.9M | 70.46 / 314M | 0.74 | 11,275 | 17 (3 research, 5 truth, 9 closing) | 5 iterations, 2 shards, last a fix-check |

36% cheaper for the same spawn count, 23 entries corrected or improved and two missed developments found. Where it moved, from the audit's `usage.json` (estimate 106.83 USD):

- **Closing loop, 28.36 USD over nine passes.** Five iterations against eight: the passes read the fire's cached bodies (v4.39), split in two shards by entry (v4.48), work from page-grouped scopes with the close tool (v4.53), and the last one was a 0.44 USD fix-check over five claims (v4.60) instead of another full pass. The second post-fix pass cost 9.01 USD, and four of its eight truth findings were counts the main agent had typed into its own report (retro R1).
- **Truth passes 23.36 USD and re-sweeps 15.93 USD.** The G slices list only items no fire of the window triaged (v4.64): 89 probe records were new, where a dry run before that fix handed the G agents 425 to 663 already-triaged items.
- **Sonnet compaction (v4.66).** Every sub-agent but the fix-check compacted once or twice and peaked between 297K and 304K. A 2026-11-29 verifier pass ran to about 0.5M.
- **Opus main, 39.18 USD estimated.** 536 calls against 422, at 191K tokens a call against 419K: compaction near 300K (four times) and the two-part prompt read (v4.45).

The costliest remaining agent is the main agent, 37% of the estimate. Its largest component is its own output carried through later calls (about 59.6M of its 102.4M cache reads: report text, record summaries, edits), then inspection output from `sed` and `grep` (13.6M) and the two prompts (five reads, 197K characters, 7.7M). Each truth or re-sweep agent re-read its slice or its two largest entries after compacting (G1 read `slice.S1.md` three times, TB the nginx2root and Java4Shell entries twice each). The progress files of v4.67 kept that to a re-read, never a lost decision.

The 2026-12-13 audit (v4.120 at its start, from `usage.json`, no billed figure: the session ran into its five-hour limit after it had published) cost more again:

| Audit | Estimate USD | Opus main USD / calls / cache reads | Truth passes USD | Re-sweeps USD | Closing loop USD | Spawns | Closing loop |
|---|---|---|---|---|---|---|---|
| 2026-12-06 | 106.83 | 39.18 / 536 / 102.4M | 23.36 (five) | 15.93 | 28.36 (nine passes) | 17 | 5 iterations, 2 shards, last a fix-check |
| 2026-12-13 | 152.93 | 62.33 / 895 / 170.4M | 32.20 (six) | 14.79 | 43.61 (ten passes) | 19 | 4 iterations (4, 3, 2 and 1 shards), stopped by the spawn cap, 2 residuals |

- **Main agent, plus 23 USD.** It shipped the v4.121 tooling inside the audit (fix-sweep items, `kev-tag` citing the catalogue feed, hub posts, the KEV ransomware rows) and tagged 21 entries store-wide. Its context mix: `sed` 143 calls (17.0M token reads), `grep` 174 (11.0M), the prompts five reads (6.4M), `python3` 88 (4.1M). Inspection output, not the prompts, is the largest part, as on 12-06.
- **Closing loop, plus 15 USD.** The audit changed 255 claims across its entries, and each post-fix pass swept more than the first pass read (293, 303 and 304 claims), because the date, count and scope classes tag most claims. Every class still finds defects at 1.2 to 7.8 per 100 swept claims against 0.5 for the random sample (December, all fires), so the sweep stays. v4.122's `--spawn-budget` keeps the pass count inside the cap, and the `kev-tag-cited` WARN catches the uncited KEV tags behind five of the third pass's nine findings.
- **Truth passes, 5.4 USD each as on 12-06.** Each ledger closes with its `pages:` block, and 77 of 1,832 claims sit under no page (4%, against 137 of 347 in the 12-06 TA rebuild). Two passes, TB and TE, wrote their rows by script: every claim they did not flag defaulted to `ok` with a word-overlap match or one page note pasted on up to 40 rows (240 of TB's 311 rows). v4.123 makes the close refuse such rows.

## Where a busy fire's money goes (2026-12-04)

| Agent group | USD | Share |
|---|---|---|
| Verifier passes (16) | 13.0 | 38% |
| Main agent | 9.9 | 29% |
| Research S1 to S4 | 11.1 | 33% |

Each full verifier pass over three or four shards costs about 2.4 to 2.6 USD. The post-fix passes cost about the same as the first pass, because their scope is nearly the whole ledger (iteration 2 of 12-04: 97 of 100 claims).

## Measured and kept

**The wide post-fix scope.** Over every post-fix pass of the November and December intel fires, the scope held 1,172 claims: 334 changed by a fix, 501 on the same surface as a fix or restating it (`remediated-entry`), 308 in a defect class an earlier pass found (`class-sweep`) and 29 seeded at random. The non-editorial findings were 21 on changed claims, 5 on `remediated-entry`, 5 on `class-sweep`, none on the random seed and 10 without a claim id. All ten findings on unchanged claims were real defects the first pass had missed (affected-version ranges wider than the tracker states, a date read from a revision field, a chained citation that ends on the wrong page), not damage done by a fix. That is about one real defect per 80 extra claims, at about 0.03 USD a claim, so about 2.5 USD per defect found. Narrowing post-fix passes to the changed claims would move those defects to the confirmation pass, which may miss them too. The brief's soundness rule outranks the saving, so the scope stays.

Four narrower rules were replayed over the same 17 post-fix passes (scope files, ledger snapshots and verdict rows of the 2026-12-02 to 12-06 intel fires), counting every non-ok verdict the actual pass returned:

| Rule | Claims in scope | Non-ok verdicts kept |
|---|---|---|
| As shipped (classes of every earlier pass, whole touched surface, 25% seed) | 1,158 | 47 of 47 |
| Classes of the previous pass only | 1,089 | 46 |
| That, plus only the claims next to a fix on its surface | 875 | 43 |
| That, plus a class swept only in the entries where it was found | 710 | 37 |
| No class sweep at all | 574 | 32 |

The first row matches the shipped scope (1,172 claims, 47 non-ok). The cheapest rule that keeps everything is the shipped one. The previous-pass rule saves 6% overall and halves the late pass of 12-04 (94 claims to 42), but the verdict it loses is a real date defect on Microsoft's update-guide page. Rejected on the same ground.

**Reading `cti-run.md` whole at the start.** The intel main reads the prompt in three reads (about 148K characters) and carries it through about 49 calls, about 3.2M cache-read tokens or about 0.32 USD at 0.10 USD per million. Reading Phases 4 to 7 only when the fire reaches them would save carrying them through the 15 to 20 calls before composition, about 0.10 to 0.15 USD a fire, against the risk of a fire acting on rules it has not read yet. Rejected.

**Historical rationale in the agent definitions.** Each research or verifier call re-reads its definition (a prefix of about 27K tokens). The sentences that only record history (a past fire's call counts, a dated example) come to about 1,700 of 56,600 characters in `cti-research.md` and 1,300 of 46,800 in `cti-verification.md`, about 400 tokens each. Not worth a prompt edit.

**`CLAUDE.md` in the main agent's prefix.** About 42K characters, about 10.6K tokens, read on every main call: about 0.05 USD a fire for the Sonnet main. Sub-agents start without it since v4.43. Not worth trimming.

**Thinking.** About half of every agent's output is thinking. The operator decided the reasoning effort stays as it is (`.claude/memory/operator-directive-2026-12-03-effort.md`).

## Levers taken in this review

- Research call economy: the mechanical feed probe and slices (v4.35 onward), triage memory across fires (v4.64), lookup tools instead of whole-file reads, the claim ledger between agents, and a six-call bound for a lead below the critical/high bar that reaches neither a primary nor a second source (v4.70).
- Covered-story marks on probe items (v4.69, tightened in v4.71 and v4.73) and on the press sweep and `news-search --run` (v4.72), so an agent stops spending a lookup per story the brief already carries. On 12-06 S3 spent most of its calls proving covered stories and S4 read about 11,000 characters of follow-ups on a published incident.
- Re-dated news leads flagged before an agent researches an old article Google shows as new (v4.69).
- Verifier economy: cached bodies for every pass (v4.39), sharding by entry (v4.48), page-grouped scopes and the close tool (v4.53), the fix-check pass after an early exit (v4.60), the revision-note passage that catches a moved boundary in the first pass instead of a later one (v4.69).
- Main agent: compaction near 400K for the Sonnet intel main (v4.66), the close-out folded into `publish_run.py` (v4.44), and generated rather than typed run-record facts.

## What decides cost from here

On a busy day the cost follows the number of verifier iterations, and that follows the number of defects the first draft carries. The first passes of the 14 December intel fires up to 12-06 filed 131 findings that were not marked low confidence (99 truth, 32 editorial). Busy fires carry 11 to 20 truth findings in their first pass (12-02 03:55Z, 12-04, 12-05), and quiet ones carry 0 to 5.

| Code | Findings | What it is |
|---|---|---|
| F3 claim not supported | 40 | the entry says more than the cited page: a dropped condition ("for exposed instances"), a scope wider than the page, exploitation or attribution carried by a citation whose page does not state it |
| F11 editorial | 32 | composition narration, sourcing-note rationale, a status without an as-of date, em dashes |
| F4 hallucinated fact | 16 | a date, count or role the page does not carry |
| F8 needs more research | 13 | a second record the entry should have read |
| F9 surface contradiction | 9 | two pages or two fields disagree and the entry resolves it silently |
| others | 21 | F14, F18, F10, F7, F5, F13, F16 |

By class: scope 18, date 9, exploitation 9, attribution 6, modality 6, count 5, fix 4, version 4.

The mechanical shapes among these are already gated. Composition narration has been a WARN since v4.68 (widened in v4.71 and v4.73), em dashes and sourcing-note length since v4.17, and source dates against the page's publication date since v4.35. Every first-pass narration finding of 12-04 to 12-06 predates the v4.68 check or matches a shape v4.73 added. What remains is semantic: a claim stronger than its page. No regex can judge whether "must rotate" drops the page's "for exposed instances". That is the cold reader's job, and the first pass is where it pays. A gate check that flags an exploitation claim whose cited pages carry no in-the-wild vocabulary was replayed over the 88 such clauses of the entries of 2026-11-20 to 12-06: it found no real defect and four false ones (an Italian and a Norwegian page, "blocking attacks", a negated clause), so it was not added. The composition rules that bound it (claim the page's modality, cite each clause to the page that carries it, name a disagreement instead of resolving it) are already in `cti-run.md` Phase 4 § Compose from the claim table. The next audit should check whether the busy-fire truth count falls once v4.68 to v4.73 have run for a week, and should not tighten the verifier scope to get there.

## Gate candidates measured on 2026-12-06 evening (v4.85)

A review of the verifier checklist against the gate proposed moving four recurring finding shapes into `check_run.py`. Each was replayed over the November and December entries before deciding, with page checks limited to the bodies this container had cached (the 2026-12-02 and 12-06 fires).

| Candidate | Replay | Decision |
|---|---|---|
| `cves[].cvss` on a cited page | 141 scores, 60 found on a readable cited page, 0 missing, 81 behind an unreadable page | added to `field-tokens` (v4.85) |
| a changeable status ("not yet", "still unpatched", "no fix yet") with no date in its sentence | 51 status sentences, 6 undated, 1 a real status claim (the rest use "unpatched" as an adjective) | not added |
| an exploited CVE whose cited page states no known exploitation | 20 exploited entries with cached pages, 1 such page, and that entry already names the vendor's statement | not added |
| a count ("38 flaws", "21 vulnerabilities") that no cited page prints | 8 checkable counts, 6 found, both misses correct counts of an advisory's CVE table | not added |

The rejected three stay the verifier's: each is a judgment about what the page means, which the replay shows a pattern cannot make without flagging correct text.

## Where to read the numbers

- `work/<run-id>/usage.json` per fire, `python3 tools/retro.py digest --since <date>` for one cost line per fire.
- `work/<run-id>/scope.iter*.yaml` headers (`why:` counts) and `verification.iter*.findings.yaml` for the post-fix yield above.
