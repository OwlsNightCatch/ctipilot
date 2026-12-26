# 0052. A computed run between two fires commits its state to main

- **Status:** accepted
- **Date:** 2026-12-26
- **Deciders:** operator (request of 2026-12-26: vendor sources, composed advisories, triage history), session_01L6RbRT2QeEauGKTr7kDpoJ (platform review, design)

## Context

With one fire a day a new lead is seen up to 24 hours after its record. The rules of the stream need no agent, so they can also run in between. The repository has one way to `main`: a feature branch that the merge workflow takes ([0003](0003-feature-branch-and-auto-merge.md)). `source-health.yml` is the one job that commits a state file directly.

## Decision

`python3 tools/vuln.py watch` reads on from where the last fire stopped, with the same rules, and writes what it found as open leads for the next fire. It has no run id, spawns no agent, judges nothing and publishes no finding. A workflow may run it and commit its state files to `main` with the token of the job. It stages only the paths that `watch --paths` prints. When its push is refused it starts again from the new `main` and never merges. A source that was not read changes nothing. The workflow is a patch for the operator to apply, and no fire depends on it. A fire that ran at the same time is merged by `tools/merge_state.py`: what either side decided waits no longer.

## Consequences

A lead stands on the site hours earlier, and a dropped flaw that is exploited now is noticed between fires. It sends no message. Each run that could read adds one row to `reads[]`, so it makes a commit and starts a site build, also without a lead. Tried on 2026-12-26 with the live sources: 13 seconds for two reads with a refused push between them, 40 seconds for four days of records with three products configured. With four or more fires a day it adds little.

## Alternatives rejected

- More fires: each costs a whole run of agents, and most would find nothing.
- The branch and the merge workflow for this job: a commit made with a job's token starts no other workflow, so the branch would wait for the next push.
- A pull request for each run: three a day that nobody reads.
- A message for each lead: a lead is not a finding, and [0014](0014-notify-only-for-critical-and-broken.md) limits messages to two cases.
- Merging in the job: a second read costs seconds and cannot go wrong.

## Reopen when

The ruleset of `main` refuses the job, its commits collide with fires more than once a week, or the platform runs at least hourly.

## Links

CHANGELOG 4.161 · `work/platform-review-2026-12-25/operator-cve-watch.patch.md` · `docs/operator-patches.md` · `tools/vuln_stream.py` (`watch`) · `work/platform-review-2026-12-25/wave6/D6.md` sections 1.6 and 6, `V7.md` · [0003](0003-feature-branch-and-auto-merge.md) · [0046](0046-fixed-rules-over-the-cve-list-give-every-fire-leads.md)
