# Fix set E: prompts, agent definitions, memory (wave 1)

All 20 wave 1 items are applied. Nothing is committed. Originals are in `scratch/E/orig/`.

## Per item

| # | Finding | Shipped | Where |
|---|---|---|---|
| 1 | L6 F1 | A detection that says unexpected, unfamiliar or unusual names its baseline. The Triage line follows the same rule. The verifier checks both. | `cti-run.md` § The actionability contract, `cti-verification.md` check 16 |
| 2 | L6 F4 | `immediate_action` is two sentences and 60 words at most, with its fixed version or update name. The takeaway adds only what `actions[]` lacks. | `cti-run.md` § actionability contract and § `priority: critical`, verifier check 16 |
| 3 | L6 F7 | Routine incidents: summary of 50 words at most, no repeat in the body, takeaway to peer defenders. | `cti-run.md` incident floor |
| 4 | L6 F6 | An authority's general advice goes to the takeaway, never to `actions[]`. | `cti-run.md` § `actions[]` rule 2 |
| 5 | L6 F8 | The relevance check asks for the inclusion clause and tests it. No composer rule added. | `cti-verification.md` check 12 |
| 6 | L4 3.1 | One wording rule in § Updating step 4. The style bullet, the audit's correction bullet and `check-run-fixes.md` point to it. The verifier keeps its own short copy, because it never opens the prompts. | five files |
| 7 | L4 4, 10 | See Memory below. | `.claude/memory/` |
| 8 | L4 low-risk | Low-risk cuts only. The two advisory-list paragraphs are merged. The "Quality gates" checklist is gone, every line restated a rule above it. | `cti-run.md` |
| 9 | L4 | A new rule names the text it replaces. | `prompt-editing.md` |
| 10 | L4 | Bare version tags stripped from the six prompts and both definitions. Dated incident stories stay. | eight files |
| 11 | L4 | The audit's truth-pass text moved into a "Truth-pass brief" block that Phase 1 pastes into every batch's brief. | `cti-verification.md`, `quality-audit.md` |
| 12 | L4 | Duplicate checklist and Phase 5.7 text deleted. The `org-certs` block stays. | `verification.md` |
| 13 | L4 | Self-edit rule and style rule now agree. The `WebFetch` template asks for the bare CVE id. | `cti-run.md`, `cti-research.md` |
| 14 | 56 of 74 | Claim kinds `detection`, `exposure`, `post-compromise-check`, `interim-mitigation`. | `cti-research.md` § Return format |
| 15 | titles | A vulnerability title names the weakness class. | `cti-run.md`, `entry-template.md`, verifier |
| 16 | notes | `sourcing_note` is null on a multi-source entry unless sources disagree or an owner needs naming. | `cti-run.md` Phase 2 item 2 |
| 17 | records | The record summary is the section's first sentence. The template's `update` and `correction` examples follow it. | `cti-run.md` § Updating step 4, `entry-template.md` |
| 18 | suppliers | One sentence in PD-11(c), mirrored in the research and verifier relevance rules. | three files |
| 19 | retros | Deferrals older than 14 days are decided. Repeats are judged on defect counts since the last decision. | `quality-audit.md` Phase 3 item 14 |
| 20 | watch | Three metrics in one paragraph. | `quality-audit.md` Phase 3 item 16 |

## Memory

- `MEMORY.md`: every index line is 170 characters at most, and the intro states the cap. The two cleanup lines are one line that says "on hold". The audit-budget line now says "a spawn cap" without the number. The number stays in the topic file (F29 is an operator question).
- `decision-2026-12-04-unexploited-bundles.md` deleted. PD-11(b) carries the rule.
- `verification-lessons.md`: the cumulative class sweep section is deleted. The IOC-scanner section states what the gate flags today.
- `routine-model-assignment.md`: families in the headline, the generation is read from the newest run record.
- `source-fetch-blocks.md`: `extract` read one GitHub advisory page from this interactive container on 2026-12-25. The note says to try it first and keeps OSV as the fallback. Not tested from a routine container.
- The whole-file rewrite of `verification-lessons.md` is not done (medium risk).

## Bytes (`wc -c`, HEAD to now)

| File | Before | After | Change |
|---|---|---|---|
| prompts/cti-run.md | 175488 | 162611 | -12877 |
| prompts/quality-audit.md | 73662 | 75156 | +1494 |
| prompts/verification.md | 15436 | 6777 | -8659 |
| prompts/check-run-fixes.md | 17836 | 17776 | -60 |
| prompts/research-missions.md | 6889 | 6840 | -49 |
| prompts/entry-template.md | 18482 | 18435 | -47 |
| .claude/agents/cti-research.md | 66882 | 66975 | +93 |
| .claude/agents/cti-verification.md | 59879 | 57820 | -2059 |
| .claude/rules/prompt-editing.md | 1811 | 2016 | +205 |
| .claude/memory/MEMORY.md | 10702 | 5806 | -4896 |

The audit prompt grew because it took over the verifier's truth-pass text.

## Tests

- `python3 tools/test_prompt_commands.py`: 5/5 passed.
- `python3 tools/compose_prompts.py --check`: in sync for all four composed files.
- No fire has run on the new text. The effect on findings is not measured.

## Needed from other sets

1. **Set C, blocking.** § Updating step 4 calls `entry_record.py add` with `--section-file` and no summary. At the time of writing the tool still refuses that call ("give --summary or --summary-file"). The derivation must ship in the same commit as the prompts.
2. **Set C.** `apply` still asks for `--- summary`, and `amend` for `--summary-file`. If they derive the summary too, tell me and I cut the matching prompt text.
3. **Set C.** Any check on `claims:` kinds must accept the four names of item 14. `findings_close.py` and `findings_digest.py` validate none today.
4. **Set C.** The version-tag lint can go on for the prompts and both definitions. It must skip the two banners at line 3 of `cti-run.md` and `quality-audit.md`. `CLAUDE.md` still carries tags.
5. **Set C.** Audit item 14 calls `retro.py digest --status deferred` and relies on its mark for deferrals older than 14 days.
6. **README.md:259** calls `verification.md` "the full checklist". It now holds the sourcing rules and the `verification` values only.

Left alone: the audit's "20 spawns" text (F29, operator question), the medium-risk cuts (F31), the recipe catalogue (F34).

## Wave 2: where the text goes

- **Scope exclusions:** `cti-run.md` PD-11 calibration paragraph and Phase 2 item 8 (`borderline-drop: <title> — scope:<rule-id>`). `cti-research.md` § Your slice, the probe, and triage before drilling. `quality-audit.md` Phase 3, as a sample of the scope drops. `docs/operating.md`, one runbook paragraph.
- **Threat map:** `cti-run.md` PD-11, one paragraph (the map boosts, it never excludes), and Phase 0 step 3 (state brief) or step 10 (sweep plan). `cti-research.md` § Your slice. `quality-audit.md` Phase 3, one new item 17 (snapshot, misses, pins, outside check).
- **Restating sheet:** `cti-run.md` Phase 5.7, the paragraph "Two advisory lists print before the spawn", replacing the hedge list if the trial works. `quality-audit.md` Phase 3 item 16, the exit rule.

# Wave 2

All nine items are applied. The wave 1 "Needed" points 1, 2, 4, 5 and 6 are closed.

| # | What shipped | What it replaces |
|---|---|---|
| 1 | `cti-run.md` PD-11 § Scope marks, a pointer in Phase 2 item 8, three sentences in `cti-research.md` § Your slice. Audit Phase 3 item 18. | Nothing. New behaviour, idle while the profile has no rule. The research text points to the note in the slice instead of repeating the limits. |
| 2 | `cti-run.md` PD-11 § The threat map, PD-7 enforcement and case (d), Phase 0 step 10. `cti-research.md` § Recency item 1. S1 and S3 missions. Audit Phase 3 item 17 with the exit rule. | The S3 mission's "names the brief carries most". The rest is new. |
| 3 | `cti-run.md` Phase 5.7: the sheet is read once before the first scope. Exit rule in audit item 16. | The hedge half of "Two advisory lists print before the spawn". |
| 4 | `cti-verification.md` § Your scope, one sentence. | Nothing. |
| 5 | `cti-run.md` § Updating step 4, the batch format, fix sweep (8). | The typed summary for `apply` and `amend`, and "opens with one that stands alone". |
| 6 | S2 mission: Swiss high-profile events in the next seven days. The authority's advisory is the item, never the event alone. | Nothing. |
| 7 | Audit item 14 names `DECISION DUE`. | "marks as due". |
| 8 | `docs/operating.md`: scope rules, threat map, pre-publish checks, `fire_review.py` table. `docs/routines.md` § 1b. | Nothing. |
| 9 | `README.md:259` says "sourcing rules". | "full checklist". |

One addition beyond the list: Phase 6 tells the fire to give `publish_run.py push` `timeout: 600000`. The site build takes about 105 seconds, and the Bash default is 120.

## Not placed, or open

1. **The hedge list still prints.** It has no command of its own. `claim_ledger.py --role` prints it and writes `hedges.iter<N>.txt`. The prompt no longer mentions it, so a fire sees both until set C removes the print. `fire_review.py` reads that file too.
2. **Threat watch yield has no tool.** The exit rule of item 17 needs the watch headlines that became an entry or a record. `threat_map.py review` prints the off-map share only, so the audit counts the yield by hand from `slice.S3.md`.
3. **The sheet file is not committed.** The prompt writes `work/<run-id>/sheet.txt`, which `.gitignore` leaves out. Its exit rule needs only the findings, not the sheet.
4. The effect on fires is not measured.

## Bytes (HEAD to now, both waves)

| File | Before | After |
|---|---|---|
| prompts/cti-run.md | 175488 | 164781 |
| prompts/quality-audit.md | 73662 | 77258 |
| prompts/verification.md | 15436 | 6777 |
| prompts/check-run-fixes.md | 17836 | 17776 |
| prompts/research-missions.md | 6889 | 7101 |
| prompts/entry-template.md | 18482 | 18435 |
| .claude/agents/cti-research.md | 66882 | 67486 |
| .claude/agents/cti-verification.md | 59879 | 57997 |
| .claude/rules/prompt-editing.md | 1811 | 2016 |
| .claude/memory/MEMORY.md | 10702 | 5806 |
| docs/routines.md | 11904 | 12032 |
| docs/operating.md | 38721 | 41033 |
| README.md | 44137 | 44137 |

Tests: `test_prompt_commands.py` 6/6 with the version-tag lint on, `compose_prompts.py --check` in sync, `test_plan_sweep.py` 52/52.

## Follow-up after wave 2

These points supersede the wave 2 text above where they differ.

- Audit item 16 no longer names the hedge list. It reads the `Sheet trial:` line. The flat 10% is replaced: after at least five trial fires the sheet stays only if the restating fields' rate is at or below the other claims' rate over the same fires (baseline 13.5% against 8.5%).
- The sheet file is `work/<run-id>/sheet.md` in `cti-run.md` and `docs/operating.md`. It is committed with the run.
- `timeout: 600000` on `push` contradicts nothing. Phase 7 already sizes `live` as nine minutes inside one 10-minute call.
- `tools/fire_review.py` now judges the trial by the same rule (other claims' rate, five fires, `sheet.md`), so prompt and tool agree.

# Wave 3

- **L5 finding 2, wrong drops.** `cti-run.md` Phase 2 item 8: a drop of a flaw reachable without authentication over the network on an edge, mail, identity or management product names the precondition that stops the attack. Four phrases do not count. With none to name, the item passes under PD-11 (b). It replaces "no count to hit, none to cut to", which PD-11 already says. PD-11 (b) points to the item, because its last sentence alone reads like permission for the wrong drop.
- **Watch yield.** `cti-research.md` § Discovery trace: an S3 item found through the watch opens with `first seen at: Active-threat press watch`. Audit item 17 now takes the yield from `threat_map.py review`, not from a hand count. This closes open point 2 of wave 2.
- **Not changed, worth a look.** The research definition still tells S1 to drop "a CVE the regular patch cycle handles" in one ledger line, even at CVSS 9.8. An agent can so drop the same class of flaw before the composer sees it, and the new sentence and its gate check read only the composer's drop lines.
- Tests: `test_prompt_commands.py` 6/6, `compose_prompts.py --check` in sync.

# Last wave

- **Research drops.** `cti-research.md` § Your slice: an unauthenticated, network-reachable flaw on an edge, mail, identity or management product is returned as an item with its precondition facts. It replaces the 2026-12-04 example, which listed remote-management and identity products as correct drops and so taught the opposite. The S1 mission said "a one-line drop" without the exception, so it names the exception now.
- **Fix entries.** `check-run-fixes.md` has five new rows: negative Detection opener (`labelled-lines`), `immediate_action` length (`entry-shape`), and three for `drop-reasons` (generic phrase with the commander's text, scope rule, threat map). No row for the responder-kind warning: `findings_close.py` prints it with its own fix, and this file covers `check_run.py` only.
- **Expected cost.** S1 returns more items of this class, so its return and the triage grow. Not measured.
- Tests: `test_prompt_commands.py` 6/6, `compose_prompts.py --check` in sync, `test_plan_sweep.py` 52/52.

## Final bytes (HEAD to now)

| File | Before | After |
|---|---|---|
| prompts/cti-run.md | 175488 | 165403 |
| prompts/quality-audit.md | 73662 | 77242 |
| prompts/verification.md | 15436 | 6777 |
| prompts/check-run-fixes.md | 17836 | 19345 |
| prompts/research-missions.md | 6889 | 7204 |
| prompts/entry-template.md | 18482 | 18435 |
| .claude/agents/cti-research.md | 66882 | 67979 |
| .claude/agents/cti-verification.md | 59879 | 57997 |
| .claude/rules/prompt-editing.md | 1811 | 2016 |
| .claude/memory/MEMORY.md | 10702 | 5806 |
| docs/routines.md | 11904 | 12032 |
| docs/operating.md | 38721 | 41078 |
| README.md | 44137 | 44137 |
| .claude/memory/verification-lessons.md | 28918 | 28071 |
| .claude/memory/routine-model-assignment.md | 4146 | 4077 |
| .claude/memory/source-fetch-blocks.md | 14152 | 14228 |

This table supersedes the earlier ones. `decision-2026-12-04-unexploited-bundles.md` is deleted.

# Review round 1

- **R M1.** `cti-run.md` Phase 2 item 8 covers flaws that give an unauthenticated network attacker control. No automatic pass: without a precondition the composer names the part of PD-11 (b)'s own-mechanics test that fails, or publishes. `cti-research.md`, the S1 mission and the `drop-reasons` fix row say the same. Verifier check 12 named only "another out-of-band response" where (b) names the own mechanics, so it now names them too. High CVSS alone stays F7.
- **R M2.** `cti-run.md` PD-11 § The threat map: a match is an argument, never an admission. The item still clears (a) to (d) on its own facts.
- **R M3, prompt side.** `cti-run.md` Phase 6 and `docs/operating.md`: a failed site build is handled like a WARN, with `--accept-warnings` when the cause is outside the fire's files. `publish_run.py` still returned exit 1 for a failed build when this was written, so set C's change must ship with it.
- **R m6.** The staging list names `state/threat_map.json`.
- **For set C.** `_GENERIC_DROP_RE` in `check_run.py` counts "internal" and "not internet-facing" as generic. Under the new rule "not internet-facing" can be the failing part of (b)'s test for a mail or management product, so a correct drop line would still warn. For the identity core it stays no reason.
- Tests: `test_prompt_commands.py` 6/6, `compose_prompts.py --check` in sync, `test_plan_sweep.py` 52/52.

# Review round 2

- `cti-run.md` Phase 6 step 1 says when a fire goes straight to `push --accept-warnings` after a failed site build: a traceback its own files did not cause, or a second timeout. Never for a gate FAIL. A traceback caused by the fire's own entry is still fixed first, because the site would stop updating.
- `publish_run.py` now returns exit 4 for a failed build and commits with the flag, so the round 1 dependency on set C is closed.
- `test_prompt_commands.py` 6/6.
