# Lane L2: verifier loop

Read `work/platform-review-2026-12-25/common.md` first. It carries the rules, working style and output contract that bind this lane. Your report file is `lanes/L2.md`.

**Goal.** Judge whether the verification loop earns its cost and why the composer still makes the defects it catches. The commander decides which composer-side or verifier-side fixes to ship.

**Where to look.** `python3 tools/fire_review.py --since 2026-11-27` and `python3 tools/run_summary.py --unconfirmed-since 2026-11-27`. Per fire: `work/<run-id>/verification.iter*.findings.yaml`, `notes.iter*.md`, `remediation.iter*.txt`. Rules: `prompts/cti-run.md` Phase 4 and Phase 5.7 (read by section with `python3 tools/prompt_section.py cti-run --list`), `prompts/verification.md`, `.claude/agents/cti-verification.md`, `docs/measurements/2026-12-17-verifier-scope-yield.md`.

**Questions.** First-pass defect classes and their trend. Iterations per fire. The yield of the pre-spawn advisory lists. Findings declined because the gate demanded the opposite. For the two or three largest defect classes: the root cause in the composer's instructions or tools, with examples, and a fix that prevents the defect before the verifier sees it. Is the double-CLEAN gate worth its cost per fire? How often did the confirmation pass or a later iteration find a real truth defect, as opposed to editorial ones? Would a cheaper design (for example the confirmation pass over truth claims only) lose anything measured?

**Ruled out.** The verifier loop itself is a hard invariant. It may get cheaper or sharper, never weaker.
