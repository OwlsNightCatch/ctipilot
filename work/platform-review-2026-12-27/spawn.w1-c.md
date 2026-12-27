# Lane w1-c: a fix logged as applied is shown with the sentence that stands now (item 1.4)

Read `work/platform-review-2026-12-27/spawn.common.md` first.

**Goal and why.** On the fire of 2026-12-26 a verifier finding (the Rocket case) was logged as `applied` although the old text still stood. The fix log holds no sentence, so nobody could see it. Build three things. (1) `delta_lines` in `tools/claim_ledger.py` prints the current sentence beside each logged fix in the verifier's scope. (2) The same lines are printed to the main agent before the next verifier spawn. (3) A fix logged `applied` whose old text still stands in the entry is flagged. Put the flag in `tools/claim_ledger.py`, not in `tools/check_run.py` (another lane edits that file now).

Then decide retro suggestion `2026-12-24#R3` as adopted: `python3 tools/retro.py dispose --help` shows the form. `--by platform-review-2026-12-27`, `--ref v4.164`, a note of one sentence. Another lane edits `tools/retro.py` at this moment: only run it, do not edit it. If the run fails because that file is mid-edit, retry once later and otherwise report the exact command for the commander.

**Where to look.** `work/platform-review-2026-12-27/review/pipeline.md` § "T3. A fix logged as applied that was not (Rocket)" (lines 56 to 66). `work/2026-12-26T0355Z-intel/` for the case. `python3 tools/prompt_section.py cti-run --list`, then the Phase 5.7 section, for where the fire reads the scope.

**Scope.** `tools/claim_ledger.py`, its test file under `tools/`, and at most the Phase 5.7 body text of `prompts/cti-run.md` and `prompts/verification.md` and `.claude/agents/cti-verification.md` if one sentence must tell the agents what the new lines mean (body only, no banner, never inside an `ORG-PROFILE` block). Keep any prompt addition to the fewest words and name the text it replaces.

**Done when.** The 12-26 Rocket case is a test: the logged fix prints with the sentence that still stood, and the flag fires. A replay of the scope writer over December's fires shows how many `applied` fixes it would have flagged (the base rate).

**Skills.** `engineering:testing-strategy` before you write tests. `engineering:debug` on a failing test.

**Output.** `lanes/w1-c.md`, return as the common brief says.
