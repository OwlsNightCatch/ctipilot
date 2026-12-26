# Set P: prompts, agent definitions, session rules (integration)

Read `work/platform-review-2026-12-26/spawn.PD.common.md` first. Your report file is `work/platform-review-2026-12-26/impl/P.md`.

**Your files:** everything under `prompts/` (including `prompts/CHANGELOG.md` and both banners), `.claude/agents/`, `CLAUDE.md`, `config/product-names.yaml` (one comment), `threat-model/README.md`. Not yours: `docs/` (set D writes it in parallel, including the decision records), `tools/`, `site/`.

## What to write

1. **Every prompt and agent-definition request** in the "Needed elsewhere" parts of `impl/S1.md`, `S2.md`, `T1.md`, `T2.md`, `T3.md`, `T4.md`, `T5.md` that names one of your files. The largest are: Phase 2 persists the drops with reasons and runs `check_run.py "$RUN_ID" --drops` (`T4.md` 1), the CVSS version key and EPSS out of the template (`T4.md` 3, 4, 6, 7), the Phase 7 notification step in both master prompts (`T5.md`), the audit's `final_verdict` and the latency wording of item 16 (`T5.md`), the `cve-record` and header-mark lines (`T2.md`), the threat model trace line (`T3.md`), the computed-advisory line (`T1.md`), the hook sentence at `prompts/cti-run.md:607` (`T5.md`).
2. **The four operator answers** from `contracts.md`:
   - C1 in Phase 4's source rules, in `.claude/agents/cti-research.md`, in `prompts/verification.md` and `.claude/agents/cti-verification.md` (a claim that cites the CVE record for anything but a fixed version or a workaround is a finding), in `prompts/check-run-fixes.md`, and in the hard rule of `CLAUDE.md` ("NEVER cite a homepage ..."), narrowed by exactly this exception.
   - C2 in PD-11 or Phase 2, one sentence, and the `drop-reasons` row of `prompts/check-run-fixes.md`.
   - C3 wherever the prompts say that only an `update` returns an entry to the feed: `prompts/cti-run.md`, `prompts/quality-audit.md` (the audit writes most corrections), `prompts/check-run-fixes.md`, and the changelog hard rule of `CLAUDE.md`.
   - C4 needs no prompt text.
3. **From the challenge report, prompt side:**
   - Audit item 7 (`prompts/quality-audit.md`): the check of shipped fixes covers fixes from every session (interactive sessions and reviews included), not only the audit's own.
   - A recommendation that three reports in a row repeat without a decision expires: the audit states present practice as the decision, with the reason, and stops repeating it (report § 5 and finding F12).
   - `prompts/platform-review.md` and `prompts/architecture-challenge.md`: before a lane proposes a change, it reads the reopen condition of the record that covers it, the prompt version each measured fire ran on, and the base rate of the thing it counts (report § 5, stop item 9, and the appendix of rejected findings shows why).
   - The audit's watch list (item 16 or where the audit keeps it): measure the labelled lines of 20 entries after five fires on v4.159 or later (finding F7, deferred), and decide the ten numbers the report lists as printed without a decision (report § 5, stop item 10).
4. **`CLAUDE.md` Key commands:** `check_run.py <run-id> --drops`, `publish_run.py … notified`, `run_summary.py --error-rate-since`, and whatever else the reports name. Keep each row as short as its neighbours. The run-record hard rule names the notification rows among the Phase 7 publish keys.
5. **Banner and changelog.** Both master prompts go from v4.162 to v4.163 in lockstep. One `prompts/CHANGELOG.md` entry for v4.163 with `### Why`, `### What changed`, `### What stays`, in the form of the entries above it. It names the text each change replaces, the measured effect from the implementers' reports (replay counts, before and after), the four operator answers with their date (2026-12-26, question dialog), what was tried and not shipped (the second news engine, `impl/T2.md`), and the decision records set D writes (leave their numbers as `NNNN` with the title, set D reports the numbers and the commander fills them in).
6. `python3 tools/compose_prompts.py --check`, `python3 tools/test_prompt_commands.py -v`, and `python3 tools/prompt_section.py cti-run --list` still work.

Report the net change in lines of `prompts/cti-run.md` and `prompts/quality-audit.md`.
