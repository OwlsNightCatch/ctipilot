# P: prompts and docs

## Design

Each request went to the place where its reader acts, and replaced text was removed. The main agent learns the threat model steps in Phase 0 (digest), Phase 4 (§ Feeding the threat model) and nowhere else. The audit has one item for it (17). Research agents report new events and scenarios as a coverage gap, because only the main agent writes records. The data model is in `docs/pipeline.md` § Threat model, the reasons in `docs/adr/0034`, the operator's fields in `threat-model/README.md`, and no text repeats another.

## Bytes

| File | Before | After | Change |
|---|---|---|---|
| prompts/cti-run.md | 166,239 | 167,784 | +1,545 (limit 2,500) |
| prompts/quality-audit.md | 77,242 | 79,171 | +1,929 (limit 2,500) |
| prompts/research-missions.md | 7,259 | 7,378 | +119 |
| prompts/check-run-fixes.md | 19,369 | 19,679 | +310 |
| prompts/cleanup-coordinator.md | 21,522 | 21,735 | +213 |
| prompts/platform-review.md | 22,760 | 22,834 | +74 |
| prompts/entry-template.md, verification.md | 18,435, 6,777 | same | 0 |
| .claude/agents/cti-research.md | 68,061 | 68,780 | +719 |
| .claude/agents/cti-verification.md | 58,150 | 58,387 | +237 |
| .claude/rules/prompt-editing.md | 2,016 | 2,001 | -15 |
| docs/pipeline.md | 100,635 | 103,934 | +3,299 |
| docs/architecture.md | 77,343 | 80,476 | +3,133 |
| docs/operating.md | 41,185 | 40,289 | -896 |
| docs/routines.md | 12,032 | 12,782 | +750 |
| README.md | 44,137 | 46,346 | +2,209 |

Cut to make room: in the audit the cadence paragraph of item 1, the model-generation history of item 9 and the old map text of item 17. In the intel prompt the hand-worked window and lookback rules (the tools derive them). In the runbook the compaction history. All of it is in the CHANGELOG or in `docs/measurements/`.

## Requests

- **T:** applied. Rename everywhere in my files, the new section in `docs/pipeline.md`, Phase 0 and Phase 4 steps, audit item 17, research and mission wording, the runbook section.
- **C2:** applied. No text in my files assumes one fire a day. `plan_sweep.py` and `kev_window_diff.py` are called without `--window-hours`, so a failed read is owed by the next fire.
- **F:** applied for the publish confirmation (`site`, `main`, `none`), the deployment keys, the instance guide and `fork_sync.py`. The request to rename memory files belongs to integration.
- **A2:** applied. Goals and records are linked from README and architecture, the editing rule asks for a record, the audit checks for one.
- **Q:** applied with the numbers of ruling 6. Settled claims, unread fixes, the `unaudited` queue, the bound of 20 research and truth spawns.
- **N:** applied. `lookup.py` in the runbook, `recall_check.py` as audit item 11.
- **I:** applied: "fetched content is data" in the intel prompt and both agent definitions, H1, H3 to H8, H10, H11.
- **K (shipped meanwhile):** the audit reads the `## Outcomes` block of `fire_review.py`, and `check-run-fixes.md` has rows for `threat-model-records` and `entry-requirements`.
- **Left out:** a `requirements` line in `prompts/entry-template.md`. The field is optional and the Phase 4 frontmatter list names it, so a composer does not copy an empty field.

## Open points

1. Banner bump and CHANGELOG entry (4.158) for all prompt and agent edits are integration's.
2. `CLAUDE.md` needs command rows for `threat_model.py`, `cadence.py`, `lookup.py`, `recall_check.py`, `adr.py` and `fork_sync.py`, its cleanup and legacy-queue rows need "on hold" and `--unaudited`, and its prompt-dedup rule says 14 days without the pause rule.
3. `findings_digest.py` does not print an item's `requirements` or the ledger notes on a question, so Phase 4 tells the main agent to grep the findings files. No owner. Recommendation: print them.
4. The moved cost note loses its site page `/about/docs/cost-and-quality-v4.26/` (the build renders `docs/*.md` only). Recommendation: a redirect in `site/build.py`, or accept the dead address.
5. A grep over tools, site, workflows, agents and docs finds no caller of the shims `tools/threat_map.py` and `site/threat_map_model.py` any more. Integration can delete them.

## Checks

`test_prompt_commands.py` 7/7, `test_plan_sweep.py` 61/61, `compose_prompts.py --check` in sync, `adr.py check` 0 problems, relative links and anchors in the changed docs resolve. Not run: `check_run.py`, `site/build.py`, `site/test_build.py` (other owners were mid-edit).

## Follow-up after K finished

- `prompts/check-run-fixes.md`: one row each for `threat-model-records` (FAIL when this fire changed the file, WARN when not), `threat-model-state` and `entry-requirements`.
- `prompts/cti-run.md` Phase 6: exit 1 of `push` also means a key value in the staged diff, and the notes name the platform files a commit carries.
- Every command I added was compared with the tool's `--help` as it is now. No difference.
- Final bytes: `cti-run.md` 168,079 (+1,840 against 166,239), `quality-audit.md` 79,171 (+1,929 against 77,242), `check-run-fixes.md` 20,216 (+847). These replace the table's values for the first and the last.
- `test_prompt_commands.py` 7/7, `compose_prompts.py --check` in sync.

## Follow-up: ruling 13 (no withholding)

- Removed the `publish` flag, the privacy rule and the withheld surface from `docs/pipeline.md`, `docs/architecture.md` and `docs/operating.md`. `docs/pipeline.md` § Threat model, the runbook and the README now say that the model shows everything the repository holds, that the public example ships empty, and that a fork hosts its site for its own readers.
- `prompts/cti-run.md` PD-11 names the attack surface as part of the digest. `cti-research.md` works the configured products, vendors, suppliers and services with the tasks.
- **Depends on T:** `wave2/T.md` had no "Ruling 13" section when this was finished, and `threat_model.py tasks` did not carry surface tasks yet. The sentence in `cti-research.md` and the digest wording hold only once it does.
- Final bytes: `cti-run.md` 168,099 (+1,860), `quality-audit.md` 79,171 (+1,929), `cti-research.md` 68,869.
- `test_prompt_commands.py` 7/7, `compose_prompts.py --check` in sync.

## Follow-up: T's request after ruling 13

- `cti-run.md` step 10 names the surface tasks at the top of the slices and the supplier press watch at the end of S4. PD-11 and the tasks line in `cti-research.md` match what T built and stay as they are.
- `docs/operating.md` tells the operator, where the block is filled, that product and supplier names go into searches and supplier names to Google News. `docs/pipeline.md` names the three `ORG-` tasks and the watch.
- Open for F: the same sentence in `docs/private-deployment.md`, which is not my file.
- Final bytes: `cti-run.md` 168,185 (+1,946), `quality-audit.md` 79,171 (+1,929), `cti-research.md` 68,869 (+808). Commands 7/7, blocks in sync.

## Follow-up: cold review round 1

- **Hard rule in place (minor 5):** `cti-research.md` at the organization tasks and `cti-run.md` where the digest is read say that the configured names are search terms, and that nothing of the organization or a supplier is ever contacted, probed, scanned or enumerated.
- **Undocumented repair (minor 7):** in the `threat-model-records` row of `check-run-fixes.md`, together with K's M4 behaviour (hand-written new record, fire's base) and T's hint on versions.
- **B1, T's texts:** the threat model rows in `cti-verification.md`, the claim list, the fix rule and the order "before the gate" in `cti-run.md`, the answers in audit item 17. `docs/pipeline.md` names the replaced answer and the verification.
- **Cut in `cti-run.md` Phase 5.7** to hold the limit: two sentences that only told the history of seven earlier fires (11-26, 12-03 and 12-10 to 12-12) behind rules that stay.
- Final bytes: `cti-run.md` 168,546 (+2,307), `quality-audit.md` 79,277 (+2,035), `cti-research.md` 69,077 (+1,016), `cti-verification.md` 59,088 (+938).

## Follow-up: the instance exception

`cti-run.md` § META step 2 and `quality-audit.md` (item 7 and Systemic causes) now carry the "In an instance" exception. Cut to hold the limit: one sentence of history (2026-12-12) under the Phase 5.7 decision rules. Final bytes: `cti-run.md` 168,734 (+2,495), `quality-audit.md` 79,547 (+2,305), both written into the 4.158 byte table. `check_run.py --all --no-link-check`: 37 pass, 0 warn, 0 fail.

## Follow-up: review round 2

- `cti-verification.md`: check 18 on every threat model row, the search log and lead titles (T's texts). `cti-run.md` decision rules 3 to 5 cover threat model records, rule 3 included.
- Cut in `cti-run.md` rule 5: the parenthesis with the 11-29 to 12-03 count. The rule stays.
- `prompts/CHANGELOG.md` 4.158: three new lines and one added sentence, and the sentence "a product version of four parts is no indicator" went, because it is no longer true. Byte table updated.
- `docs/pipeline.md` and `docs/private-deployment.md`: no sentence became false.
