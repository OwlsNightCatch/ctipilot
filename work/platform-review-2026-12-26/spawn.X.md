# Set X: the texts of round 3 (prompts, docs, records, README)

Read `work/platform-review-2026-12-26/spawn.PD.common.md` first (rules and output contract). Then `work/platform-review-2026-12-26/contracts.md` (all of it, C3a is new), and the "Needed elsewhere" parts of `impl/T2b.md`, `impl/T4b.md`, `impl/S1b.md`, `impl/P.md` and `impl/D.md`. Your report file is `work/platform-review-2026-12-26/impl/X.md`.

**Your files:** `prompts/`, `.claude/agents/`, `CLAUDE.md`, `docs/` (not `docs/audits/`), the root `README.md`, and one comment in `site/content_model.py` (above `CHANGE_KINDS`). Not yours: `tools/` (an implementer builds C3a there now), the rest of `site/`.

Sets P and D wrote release v4.163 two hours ago (`impl/P.md`, `impl/D.md`). You close what the later implementers asked for and what the operator decided since. The banner stays v4.163 and the CHANGELOG entry v4.163 is extended, not doubled.

## Items

1. **C3a, the age limit.** Wherever C3 is written: the changelog hard rule of `CLAUDE.md`, `prompts/cti-run.md`, `prompts/quality-audit.md` (also monthly calibration and the review of old entries: re-rating an entry older than 30 days does not return it), `prompts/check-run-fixes.md`, `docs/pipeline.md` § Entry lifecycle and § The change line, decision record 0060 (it was written today and is not yet committed, so correct it in place: decision, consequences, alternatives rejected "no limit" with the replay numbers), and the CHANGELOG entry.
2. **The number.** "22 of 73 corrections" counts from 2026-10-26, not from October 1. Correct it wherever P and D wrote "since October" or "since 2026-10-01" (`grep -rn "22 of 73\|of 73" prompts docs`). The replay numbers are in `contracts.md` C3a and `impl/T4b.md`. The implementer of C3a reports the count with the limit in `impl/T4c.md` when it finishes. If that file is not there when you reach this item, write the sentence without that count.
3. **`impl/T2b.md`, "Needed elsewhere" 2 to 5** (the `extract` wording at `prompts/cti-run.md:516` and `.claude/agents/cti-verification.md:102`, record 0055's consequences, the CHANGELOG line). Item 1 there is already built.
4. **`impl/T4b.md`, "Needed elsewhere" 3, 4, 5, 7** (the `single-source-flag` row, "never `internal`" for a correction that changes a task or the priority of a critical or high entry unless only the wording changed, the calibration note, the comment in `site/content_model.py`). Items 1 and 2 there are built or covered by item 3 above. Item 6 is being built.
5. **`impl/S1b.md`, "Needed elsewhere" 1 to 6** (three lines of the root `README.md` about the analytics host and the CSP, two additions in `docs/pipeline.md`, the count in record 0062). Check each against the code before you write it.
6. **Agreement.** Read the CHANGELOG entry v4.163 and records 0054 to 0064 once against `impl/T4b.md`, `impl/S1b.md` and `impl/T2b.md`, and correct what they state differently from what was built (P and D wrote from contracts and unfinished code). List each correction.
7. `python3 tools/compose_prompts.py --check`, `python3 tools/test_prompt_commands.py`, `python3 tools/adr.py index`, `python3 tools/adr.py check`.

Report the net change in lines of `prompts/cti-run.md` against `main` (`git diff --stat origin/main -- prompts/cti-run.md`).
