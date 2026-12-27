# Lane w2-design: outages (2.1) and the feed rule (2.3), design and replay only

Read `work/platform-review-2026-12-27/spawn.common.md` first. You design and measure. You change no code, prompt or state. You write `work/platform-review-2026-12-27/lanes/w2-design.md`.

## A. Outages without an attacker (operator decision D3, default Q7)

**Goal.** A way to publish an outage honestly, without an attacker and without an invented technique. Two candidates: a kind of its own, or an `incident` with a marker. Decide, with the reason and the rejected alternative, so that an implementer can build it and a record can be written.

**Read.** `decisions.md` D3 and Q7. `review/pipeline.md` § "D2. Outages without an attacker" (lines 112 to 126). The relevance gate: `python3 tools/prompt_section.py cti-run --list`, then PD-11. `docs/pipeline.md` for kinds and the taxonomy. `site/taxonomy.yaml`. The decision record on the constituency incident floor and `.claude/memory/decision-2026-12-06-constituency-incident-floor.md`.

**Return for A.** (1) The decision. (2) Every place that must change, as `path:line` with the change in one line: the relevance gate PD-11, the gate in `tools/check_run.py` (the FAIL on an `incident` without techniques), the taxonomy, the exports (STIX, MISP, JSON, feeds), the verifier's F16, the site's labels and filters, `docs/pipeline.md`. (3) The size bar of Q7 as one testable sentence for the prompt. (4) The replay: the nine outages dropped since November (find them in the drop logs under `work/` and the run records), and for each whether it would now get an entry under Q7 and why. (5) The title of the new record and which records it touches.

## B. What returns an entry to the feed (operator decision D6, default Q4)

**Goal.** One clear rule in `tools/entry_record.py`, the site and the prompts. Corrections as today (record 0060). An update on an entry of at most 30 days returns only with something new for the defender to do or to know. Older than 30 days it returns only when the flaw is newly exploited, the priority rises, or a fix is withdrawn.

**Read.** `decisions.md` D6 and Q4. `review/pipeline.md` § "D4. What returns to the feed" (lines 134 to 160). Records 0042 and 0060 under `docs/adr/`. `python3 tools/entry_record.py add --help` (the change kinds). How the site decides a return (search `site/build.py` and `site/assets/js/brief.js` for the change line).

**Return for B.** (1) The rule as an exact predicate over a record's fields (type, change kind, entry age, priority before and after), and whether the change kinds that exist today can carry it or which kind is missing. (2) Every place that must change, as `path:line`. (3) The replay over the last 60 days: 236 updates returned (check the count). How many would return under the new rule, split by age of the entry and by change kind. The two newly exploited flaws of 2026-12-26 on old entries must still return: name them and show that they do. (4) What happens to records already written: the rule must not rewrite a past record, so say whether the site applies it to old records at render time or only to new ones, and what the reader sees either way. (5) The title of the new record and which records it amends.

**Skills.** `engineering:architecture` for both decisions. `engineering:testing-strategy` for the tests an implementer should write.

**Return** at most 40 lines for A and B together.
