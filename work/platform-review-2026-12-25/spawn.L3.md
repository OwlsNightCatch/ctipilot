# Lane L3: retros and audits

Read `work/platform-review-2026-12-25/common.md` first. It carries the rules, working style and output contract that bind this lane. Your report file is `lanes/L3.md`.

**Goal.** Find what the pipeline's own retrospectives and audits keep saying that nobody fixed, and which fixes did not hold. Also give the commander a decision proposal for every open retro suggestion.

**Where to look.** `python3 tools/retro.py digest --since 2026-11-27 --prompt` and `python3 tools/retro.py digest --since 2026-11-27 --status deferred`. The last four reports in `docs/audits/`. Count the window's `type: correction` records per entry and per fire (grep the `updates:` blocks under `entries/`): corrections are the defects that got past the verifier.

**Questions.** Recurring themes. Suggestions rejected again and again. Carry-forwards no audit closed. Fixes that did not hold. What do the corrections have in common (defect class, source type, entry kind)? For each open retro suggestion: its run id and R-id, a one-line recommendation (adopt, defer with condition, reject with evidence). Put that table in the report and the top ten in the return.

**Ruled out.** Do not run `retro.py dispose`. The commander decides.
