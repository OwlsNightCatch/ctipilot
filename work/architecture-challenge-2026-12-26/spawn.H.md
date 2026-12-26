# Lane H: feedback and learning

Read `work/architecture-challenge-2026-12-26/spawn.common.md` first. Your report file is `work/architecture-challenge-2026-12-26/lanes/H.md`.

## Standard

The feedback phase of the intelligence cycle as FIRST's CTI SIG curriculum and the CTI-CMM (cti-cmm.org) describe it, and the plain rule that a number which drives no decision is cost. Read the source texts.

## Questions

1. Which numbers does the platform keep about itself, and which decision does each number drive? A number that drives no decision is cost.
2. The missing numbers: time from signal to entry, miss rate against a reference set, residual error rate, share of entries acted on. Which could be computed from the store today?
3. Is there any channel from a reader back to the pipeline? What is the cheapest one that would change a fire's behavior?
4. Do the retrospectives and the audit change the platform, or do they pile up? Count the suggestions made, decided and built.

## Where to look

- Numbers: the run-record telemetry keys (`python3 tools/run_record.py keys --help`, `docs/pipeline.md` § on run records), `docs/measurements/`, `docs/analytics.md`, `tools/fire_review.py`, `tools/window_review.py`, `tools/run_summary.py`, `tools/retro.py`, `tools/session_usage.py`, `tools/suite_profile.py`, `tools/recall_check.py`, the site's own pages about runs.
- Retrospectives: `retros/`, `python3 tools/retro.py digest --since 2026-10-01 --prompt`, `python3 tools/retro.py --help` (dispositions). Audit reports under `docs/audits/`. `prompts/CHANGELOG.md` for what was built. Decision records 0021, 0023, 0037.
- Calibration: grep `calibration` in `prompts/quality-audit.md` and the audit reports.
- Reader channel: grep the site for any feedback link, issue link or form. `config/branding.yaml`.

## Method hints

- Question 1: make the table: number, where it is written (`path:line`), who reads it (a tool, a prompt, the audit, nobody), and the decision it changed at least once (cite the CHANGELOG entry, audit report or decision record). Count the numbers with no reader and no decision.
- Question 2: for each missing number, say whether today's store holds the inputs, name the fields, and if it can be computed, compute it once and give the value.
- Question 4: count suggestions per month since the retrospectives started: made, disposed (accepted, rejected, deferred), and built (a CHANGELOG entry or commit that names it). Give the median days from suggestion to disposition and to build. Name suggestions made three or more times without a decision.
- Question 3: list candidate channels (a GitHub issue template, a `feedback/` drop folder the fire reads like `intel/`, a per-entry link). For each: cost per fire, what it replaces, and the abuse it opens (anyone can write it, so it is hostile input).
