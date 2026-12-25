# Set C2: cadence independence and automatic gap fill

Read `work/platform-review-2026-12-25/wave2/common.md`.

## Goal

The operator may change the routine's cadence at any time without touching the repo: one fire a day, four a day, or a pause of days. Every fire must then still be complete and not wasteful. A gap is filled by the next fire with no manual step.

The principle to enforce: **everything is keyed to elapsed time since the last successful read of that thing, never to a fire count, a calendar day or an assumed 24 hours.**

## What to do

1. **Find every cadence assumption.** Search the prompts, agent definitions, tools and docs for fixed windows and counts: hours and days literals (24, 48, 72, "daily", "today", "this week", "per fire", "last N fires", "every N fires"), per-fire budgets, lookback caps, feed depth limits, `--days`, `--window-hours`, `--if-older-than`, rotation, the 48 h "already triaged" filter, the 14 day coverage index, the revision watch, the KEV diff, the headline watch (names "new this week", rotation), source health age, candidate promotion, exit rules that count fires or audits, the retro and `fire_review.py` baselines, the site's default 24 h window. Classify each: correct by design (say why), wrong when fires run more often (wasteful or duplicated work), wrong after a gap (misses content), cosmetic.
2. **Prove it on the record.** No fire ran on 2026-12-08 and 12-09. Read the run record and `work/` files of the next fire: what window did it take, did every source read reach back over the gap, what did it miss that a later fire or audit caught. Then replay `tools/plan_sweep.py` in a scratch copy for a 6 hour, a 24 hour and a 96 hour window at the same `--now`, and compare what each plans: sources probed, lookbacks, headline searches, revision watch reads. Never write under a past fire's `work/` directory.
3. **Fix what is wrong** in your files, tests first: `tools/run_record.py` (window derivation), `tools/revision_watch.py`, `tools/kev_window_diff.py`, `tools/fetch_source.py` (`news-search`, feed depth, lookbacks), `tools/source_health.py`, `tools/run_summary.py` (rotation, digests), `tools/build_prior_coverage.py`, `tools/coverage_lookup.py`, `tools/state_edit.py`, and their tests. The shape to aim for:
   - The window comes from the last published run. A feed that does not reach back over the window is detected (its oldest item is younger than the window start) and the tool falls back to the source's sitemap, listing or a dated search for the missing span, and says so in the slice. A span no reader can recover is listed for the research agent, never silently dropped.
   - Work that costs per read and whose subject changes slowly (revision watch, source health, headline rotation) is rate-limited by elapsed time since its last read, so four fires a day do not cost four times as much.
   - A long gap does not blow up one fire: a stated ceiling with the older span handed to the next audit's coverage re-sweep, if the evidence shows a need for one. Give the measured numbers before you add any ceiling.
4. `tools/plan_sweep.py` belongs to set T, the prompts to P, `check_run.py`, `publish_run.py`, `fire_review.py`, `retro.py` to K. Write those changes as requests, with the exact function and behaviour.

## Report also

A table of every assumption found with its class and what you did. The gap replay's numbers. What a second and a fourth daily fire would cost in tool calls and pages against today, before and after your changes. One paragraph the runbook can carry: what the operator does to change the cadence (the expected answer is: only the routine's schedule).
