# Lane w2-g: the gate and the content model for Wave 2

Read `work/platform-review-2026-12-27/spawn.common.md`, then `work/platform-review-2026-12-27/contracts-w2.md` (whole), then `work/platform-review-2026-12-27/lanes/w2-design.md` sections A1, A2, A6, B1, B2, B6.

**Goal.** Build the gate and model side of items 2.1 (outages get a kind of their own) and 2.3 (what returns an entry to the feed). Operator decisions D3 and D6 in `decisions.md`.

**Scope.** `tools/check_run.py`, `tools/test_check_run.py`, `site/content_model.py` and its test. Three other builders edit other files now. `site/taxonomy.yaml` gets its theme from w2-s: if a test of yours needs it before w2-s is done, use a fixture.

**Done when.** A test entry of `kind: outage` with `techniques: []` passes the entry checks. One with a technique or an attacker entity FAILs `outage-form`. An `incident` without techniques still FAILs as before. No check counts an outage as an attack. Past entries and run records in the store raise nothing new: run `JINA_API_KEYS= JINA_API_KEY= python3 tools/check_run.py --all --fast` at the end and paste its last line (other builders' half-done work may show in it: say what is yours).

**Skills.** `engineering:testing-strategy` before you write tests. `engineering:debug` on a failing test.

**Output.** `lanes/w2-g.md`, return as the common brief says. List for the prompt writer every check name and message a fire or an audit will see.
