# Lane I: operations and the shape of the system

Read `work/architecture-challenge-2026-12-26/spawn.common.md` first. Your report file is `work/architecture-challenge-2026-12-26/lanes/I.md`.

## Standard

Plain operational practice: single points of failure, growth limits, supply-chain security of a publishing pipeline (measure against the OpenSSF Scorecard checks or SLSA levels for the build and publish chain, read the source text), and cost per unit of output.

## Questions

1. Git as the database, a static site, two scheduled routines and one container for each fire: what does this shape make easy, what does it make impossible, and where is the first wall (site size, usage limits, run time, merge conflicts)?
2. The single points of failure, and what a reader sees on the day each fails.
3. What changes when an organization runs a private instance with a full profile: volume, cost, run time, sensitivity of what is stored? Run the filled fixture profile through the computed parts and measure.
4. The security of the pipeline itself: what a compromised source, a compromised dependency or a leaked token could change on the published site.
5. The cost of one fire and one audit in tokens and minutes, by phase. Which phase would you cut first, and what would be lost?

## Where to look

- `docs/architecture.md`, `docs/operating.md`, `docs/routines.md`, `docs/private-deployment.md`, `docs/operator-patches.md`, `docs/measurements/`, `.github/workflows/`, `.claude/settings.json`, `.claude/hooks/`, `config/fork-manifest.yaml`, `tools/fork_sync.py`, `tools/merge_state.py`, `tools/publish_run.py`.
- Decision records 0003, 0004, 0006, 0018, 0019, 0022, 0035, 0036, 0038, 0039, 0052.
- Cost: `python3 tools/fire_review.py --since 2026-11-26`, `python3 tools/session_usage.py --help`, the run-record telemetry, `.claude/memory/usage-limit-shared-budget.md`. Yesterday's review measured 38 USD for a fire and 202 USD for the last audit. Break it down by phase.
- Growth: repository size and file counts by month (`git count-objects -vH`, counts under `entries/`, `work/`, `runs/`), the site build time and output size (`python3 site/build.py`, restore any tracked file it changes), the size of `state/*.json` and of the prior-coverage index a fire reads. Project each to 12 and 36 months at today's rate and name the first limit that is hit.
- Merge conflicts and failed publishes: `git log --oneline --grep` for merge or conflict fixes, run records with `publish:` not ok, days with no fire (12-08 and 12-09 had none).

## Method hints

- Question 2: list each single point (the routine scheduler, the account's usage limit, GitHub Actions auto-merge, the site host, the search engine, the reader pool, the model alias, the one operator). For each: how it is detected, what the reader sees (does the site say the brief is stale?), and how long recovery took the last time it happened.
- Question 3: run the computed parts (`tools/vuln.py`, `tools/plan_sweep.py`, `tools/compose_prompts.py`, `tools/scope_rules.py`, `tools/threat_model.py`) with the filled fixture profile in `/tmp/ac-I/` and measure the size of what a fire would be told and how many leads and advisories it would get. Then read `docs/private-deployment.md` for what is stored and who can read it.
- Question 4: trace the three cases to the published site. Which checks stand between a fetched page and `main` (the gate, the verifier, the workflow, branch protection)? Which GitHub Actions are pinned by hash? What can the routine's token write? What does the staged-diff key check in `tools/publish_run.py` catch?
- Question 5: name the phase with the worst ratio of cost to what it changes in the published output.
