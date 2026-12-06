# Fire cost review, v4.64 to v4.73 (closing note of the 2026-12 platform review)

Measured 2026-12-06 from each fire's `work/<run-id>/usage.json` (`tools/session_usage.py`, the prices solved in `2026-12-03-fire-cost-trend.md`) and, where known, the harness's billed `result` event. This note closes the token-use review of the operator's December goal: what a fire costs now, where the money goes, which levers were taken, and which were measured and kept because cutting them would cost quality.

## Trend

| Fire | Prompt | Published | Verifier passes | Estimated USD | Billed USD | Main calls (peak) |
|---|---|---|---|---|---|---|
| 2026-12-04 03:55Z | v4.64 | 3 new, 4 updated | 16 (6 iterations, 3 shards) | 33.90 | 34.58 | 168 (556K) |
| 2026-12-05 03:55Z | v4.66 | 3 new | 12 (4 iterations, up to 4 shards) | 34.77 | | 206 (303K, 2 compactions) |
| 2026-12-06 03:55Z | v4.67 | 0 new | 3 (3 iterations) | 12.55 | 13.37 | 51 (295K) |

A quiet window costs about 12 to 13 USD. A busy one costs about 34 USD, and the difference is almost all verification and the main agent's fix work between passes.

## Where a busy fire's money goes (2026-12-04)

| Agent group | USD | Share |
|---|---|---|
| Verifier passes (16) | 13.0 | 38% |
| Main agent | 9.9 | 29% |
| Research S1 to S4 | 11.1 | 33% |

Each full verifier pass over three or four shards costs about 2.4 to 2.6 USD. The post-fix passes cost about the same as the first pass, because their scope is nearly the whole ledger (iteration 2 of 12-04: 97 of 100 claims).

## Measured and kept

**The wide post-fix scope.** Over every post-fix pass of the November and December intel fires, the scope held 1,172 claims: 334 changed by a fix, 501 on the same surface as a fix or restating it (`remediated-entry`), 308 in a defect class an earlier pass found (`class-sweep`) and 29 seeded at random. The non-editorial findings were 21 on changed claims, 5 on `remediated-entry`, 5 on `class-sweep`, none on the random seed and 10 without a claim id. All ten findings on unchanged claims were real defects the first pass had missed (affected-version ranges wider than the tracker states, a date read from a revision field, a chained citation that ends on the wrong page), not damage done by a fix. That is about one real defect per 80 extra claims, at about 0.03 USD a claim, so about 2.5 USD per defect found. Narrowing post-fix passes to the changed claims would move those defects to the confirmation pass, which may miss them too. The brief's soundness rule outranks the saving, so the scope stays.

**Reading `cti-run.md` whole at the start.** The intel main reads the prompt in three reads (about 148K characters) and carries it through about 49 calls, about 3.2M cache-read tokens or about 0.32 USD at 0.10 USD per million. Reading Phases 4 to 7 only when the fire reaches them would save carrying them through the 15 to 20 calls before composition, about 0.10 to 0.15 USD a fire, against the risk of a fire acting on rules it has not read yet. Rejected.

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

## Where to read the numbers

- `work/<run-id>/usage.json` per fire, `python3 tools/retro.py digest --since <date>` for one cost line per fire.
- `work/<run-id>/scope.iter*.yaml` headers (`why:` counts) and `verification.iter*.findings.yaml` for the post-fix yield above.
