# Lane w3-e: the vulnerability stream, set E prompts

Built on v4.165 for v4.166, against § 6, § 7 and § 9 of `contracts.md`, amendments 1 to 1a and the code as sets A to D built it. No banner, no CHANGELOG.

## Files

- New: `prompts/rule-admitted.md` (47 lines).
- Changed: `prompts/cti-run.md`, `quality-audit.md`, `research-missions.md`, `computed-advisory.md`, `check-run-fixes.md`, `verification.md`, `architecture-challenge.md`, `entry-template.md`, `.claude/agents/cti-research.md`, `.claude/agents/cti-verification.md`. `prompts/platform-review.md` needed nothing.

## Size in bytes (first return)

| File | Before | After |
|---|---|---|
| `prompts/cti-run.md` | 177,336 | 179,492 |
| `prompts/quality-audit.md` | 81,048 | 82,396 |
| `.claude/agents/cti-research.md` | 71,434 | 72,657 |
| `.claude/agents/cti-verification.md` | 62,528 | 62,851 |
| `prompts/rule-admitted.md` | none | 3,788 |

## Tests

Keys blanked: `test_prompt_commands.py` 8/8, `test_plan_sweep.py` 64/64, `test_findings_close.py` 13/13, `test_check_run.py` 107/107, `compose_prompts.py --check` in sync.

Before the edits I wrote a scratch check, since deleted. It failed on the old tree and passes now. It holds: no prompt says that the tool sets a priority, the old name "CVE stream leads" is gone, S1 has no stream work, no prompt claims that the stream finds everything, the block printed in `rule-admitted.md` passes `content_model.rule_admission_problems`, and `test_prompt_commands` also passes with `prompts/rule-admitted.md` in its list. Not done: a trial fire that reads these prompts.

## For the CHANGELOG: what each new text replaces

| New text | Replaces |
|---|---|
| `cti-run.md` PD-11, two exceptions to the gate | "One exception to the gate" (computed advisories only) |
| Phase 0 step 8, the vulnerability stream with due findings and leads, D17 and D19, the marks are not complete | "Then the CVE stream", one list of leads |
| Phase 1, section S8 (and S9), brief item 6, S1 row | S1's stream leads and its EUVD window |
| Phase 2, "Due findings and computed advisories are no candidates", `mismatch` recorded at once | "Computed advisories are no candidates" |
| Phase 4, pointer to `rule-admitted.md` | Nothing. The entry rule is new |
| Phase 5, `stream-close` settles due findings and writes rows, exit 2 | The exit 1 sentence that knew leads only |
| Phase 5.7 and 6, `state/cves/`, `rule_admission` never dropped for relevance | The same sentences without them |
| `computed-advisory.md` item 3, the agent sets the priority | "Priority is the file's `priority`" |
| `cti-research.md`, S8 and S9 with due findings, leads and ledger | The bullet "CVE stream leads (S1 …)", moved |
| `cti-verification.md`, `verification.md`, both blocks, priority judged (F16) | "the priority the row sets (F16)" is no finding |
| `quality-audit.md` item 19 and the G1 row | "CVE stream", and the EUVD window that G1 read in S1's slice |
| `research-missions.md` S1, S8 owns its CVEs, EUVD in no slice | "(KEV, EUVD)" |
| `check-run-fixes.md`, three `rule-admissions` rows and the broken-tool row | Nothing. The check is new |
| `architecture-challenge.md`, a row of facts, no page and no prose | "The platform does not become a copy of a CVE database" |

## Deviations from the contract

1. **`<covered|wait|mismatch>` in angle brackets**, not bare. Bare, the command test cuts the command at the first `|` and reports a missing note.
2. **The rule of D17 and D19** stands in `cti-run.md` Phase 0 and in `rule-admitted.md`, in two or three sentences each, not one.
3. **`mismatch` is recorded in Phase 2**, because the tool turns it into a lead that has to be judged in the same fire.
4. **The verifier's row list is `due[]` and `due_carried[]`**, as set D's gate reads it. An id without a row costs an entry its F7 exemption only, since the priority is always judged now.
5. **The audit composes no due finding.** The block needs the id in the same run's `cve-stream.json`, and an audit has none. It looks for a page for a finding that waits, puts it into `state/coverage_backlog.md` with the due id, and a fire composes it.
6. **The audit's replacement for the EUVD window:** `vuln.py check`, the sources' last reads, and `vuln.py status <CVE>` for each CVE that G1 or a window entry brought. This finds a flaw without a row or without the rule it should have met.
7. **S8's ledger** rows for `enisa-euvd` and `github-advisory` say `transport: probe`, the form that set D's `findings_close.py` checks against the stream's reads.
8. KEV-window rows that a lead or a due finding carries go to S8, not S1. Both were S1's before.

## What others need to change

- **Commander, `tools/test_prompt_commands.py`:** add `"prompts/rule-admitted.md"` to `SOURCES`. No set owns that file. Until then the commands of the new prompt are not tested.
- **Commander, `CLAUDE.md`** § Key commands: write `due <run-id> <due-id> <covered\|wait\|mismatch> "<note>"`. The form of § 9 without the angle brackets is cut at the first `\|`, so the test would see a call without its note.
- **Commander, to decide:** item 19 lets the audit correct `config/well-known-products.yaml` after a `mismatch`, as § 9 says. The header of that file says that the operator edits it, and `CLAUDE.md` § Self-evolution does not list `config/`. One of the three should say so.

## Skills

`engineering:documentation` used.

**Confidence:** high on commands, block and wording against the code. Medium on how an agent works S8 and S9, which only a fire shows.

## Follow-up: the version

Banner v4.166 in the four files that carry one. `prompts/rule-admitted.md` has none, like `computed-advisory.md`. The CHANGELOG entry 4.166 is written. Three late text changes: `cti-run.md` and the G1 row of `quality-audit.md` say that GitHub is read by the watch only, and `cti-research.md` says that a source "not reachable from this place" gets `attempted: false`. The sizes are bytes (`wc -m` counts bytes here), as in 4.165: `cti-run.md` 179,584, `quality-audit.md` 82,637.
After the cold review the sizes changed again, the CHANGELOG has the current ones.
