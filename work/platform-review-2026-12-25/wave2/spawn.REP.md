# Report addendum for wave 2 (mechanical writing task)

Repo root `/home/user/ctipilot`. Append one section `## Wave 2 (v4.158)` to the end of `docs/audits/2026-12-25-platform-review.md`. Change nothing above it and no other file. English, plain short sentences, no em dashes, no semicolons, no model names. At most 110 lines. Every number comes from the files named here: if a number is not in them, leave it out.

Read first: the existing report (its style and its "Operator actions" section), then `work/platform-review-2026-12-25/ledger.md` from the heading "# Wave 2" to the end, `wave2/rulings.md`, and the reports under `work/platform-review-2026-12-25/wave2/` (`T.md`, `C2.md`, `F.md`, `A2.md`, `Q.md`, `N.md`, `D2.md`, `I.md`, `P.md`, `K.md`, `S.md`, `INT.md`, `B1.md`, `R1.md`, `R2.md`, `R3.md`).

Subsections, in this order:
1. **What the operator ordered** (one short paragraph: the seven answers, the fork order, the threat model order, the decision records order, the order that the threat model shows everything).
2. **What shipped**, one or two lines each: the threat model (five parts, records under `threat-model/`, requirements, events, scenarios, agent and operator origin, answers, how it directs collection and never admits or excludes an item), cadence independence (`tools/cadence.py`, what it measured), the fork model (`config/fork-manifest.yaml`, `tools/fork_sync.py`, deployment keys), goals and decision records (`docs/goals.md`, `docs/adr/` 0001 to 0041, `tools/adr.py`), the audit scope change, lookup and recall check, pinned dependencies, the `CLAUDE.md` trim (sizes before and after, rules kept), the settings line.
3. **Corrections to the wave 1 report**: the audit numbers as set Q corrected them (queue size, what the skip saves, what the queue costs, the net), stated as corrections.
4. **What the cold reviews found and what was done** (blockers and majors of R1 and R2, each with its fix in one line, then R3's verdict).
5. **Measured, and what is not yet proven** (threat model hit rate and why the gain is not yet an independent result, the fork test on scratch repositories and against the public address, what nobody looked at in a browser).
6. **Open points for the next review** (from the ledger: lines saying deferred, open, not fixed, reopen).
7. **Operator actions** as a numbered list: apply `work/platform-review-2026-12-25/operator-workflow.patch.md`, apply `work/platform-review-2026-12-25/operator-fire-watch.patch.md`, the reader key, the decisions lane I left to the operator (read `wave2/I.md`), and the notice that a filled attack surface sends product, vendor and supplier names into outside searches.

Then run `python3 site/build.py` once and confirm it exits 0 without a warning (the report is rendered on the site). Return five lines: line count of the section, anything you could not source, the build result.
