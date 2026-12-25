# Set A2: architecture decision records and goals

Read `work/platform-review-2026-12-25/wave2/common.md`.

## Goal

A future agent or person who opens this repository can learn, in a few minutes and without reading 4,000 lines of changelog, what the platform is for, which decisions shape it, why each was taken, what was rejected, and what would reopen it. The setup can then evolve over many iterations without re-arguing settled questions or silently undoing them.

## Build (your exclusive files: `docs/adr/**`, `docs/goals.md`, `.claude/rules/decision-records.md`, `tools/adr.py`, `tools/test_adr.py`)

1. **`docs/goals.md`**: the platform's goals, non-goals, the readers it serves, the hard invariants (from `CLAUDE.md` § Self-evolution) and the quality bars, each in one or two sentences. One page.
2. **`docs/adr/README.md`**: what a record is, when one is required (a change to an invariant, the data model, the publish chain, the verification loop, the cost model, the agent setup, a scope or relevance rule, an operator directive that binds future sessions), the status values (`proposed`, `accepted`, `superseded by NNNN`, `retired`), the rule that a record is never rewritten after acceptance except for its status line, and the index table.
3. **`docs/adr/0000-template.md`** and the records `NNNN-<slug>.md`: Status, Date, Deciders (operator, session or run id), Context (the problem and the evidence, with numbers), Decision (one paragraph), Consequences (what gets easier and harder), Alternatives rejected (each with the reason), Reopen when (the condition and the measure), Links (CHANGELOG version, audit report, code). Half a page to one page each.
4. **Backfill the decisions that carry the platform.** Mine `CLAUDE.md`, `prompts/CHANGELOG.md` (search by topic, do not read it whole), `.claude/memory/`, `docs/pipeline.md`, `docs/audits/`. Use the real dates and versions. Expect 20 to 30 records. At least these: one entry per finding with a changelog, the brief is rendered and never a file, no IOCs, triage-ready vendor-neutral entries, two-source verification, the verifier loop with double CLEAN and the cap of 8, the mechanical gate and zero-warning discipline, feature branch plus auto-merge publishing, quality over quantity with no entry count, the organization profile composed into prompts, no TLP gate, exactly one rating per entry, the entity registry and typed relations, ATT&CK in metadata from a pinned dataset, extract-first reading with `WebFetch` where walled out, sub-agent model pins by alias, memory committed to the repo, no time limits with structural termination, the retro per fire with dispositions, the notification policy, the audit builds on the intel-run prompt, the retired weekly strategic routine, cached bodies untracked, legacy entries stay labelled.
5. **The v4.157 decisions** (from `docs/audits/2026-12-25-platform-review.md` and `work/platform-review-2026-12-25/ledger.md`): scope exclusions never apply to a critical or an exploited high, the attack surface comes from configuration and nothing scans, the threat map ranks and never excludes with its exit rule, the drop-reason rule sharpens PD-11 (b) and does not widen it, the restating sheet trial and its comparative exit rule, double CLEAN kept on measured evidence, rejected exclusion dimensions.
6. **`tools/adr.py`**: `new "<title>"` (next number, from the template), `index` (rewrites the table in the README from the records), `check` (numbering without gaps, required sections present, a superseded record names an existing successor, the index matches). `tools/test_adr.py` runs `check` on the real directory so the gate enforces it.
7. **`.claude/rules/decision-records.md`**: a path-scoped rules file (look at `.claude/rules/prompt-editing.md` for the form) that loads when a session touches `prompts/**`, `tools/**`, `config/**`, `site/**` or `docs/**`: before changing something a record covers, read the record. A change that reverses or creates such a decision writes a new record in the same commit and marks the old one superseded. Ten lines.

Wave 2 will add more decisions (threat model, cadence independence, fork model, audit scope). You will be resumed to write those once they are final. Leave numbers free at the end, not in the middle.

## Requests

One pointer line for `CLAUDE.md` and one for `README.md` (integration and P apply them). Anything in `.claude/rules/prompt-editing.md` that should name the records.

## Report also

The list of records with one line each, and every decision you found that has no recorded reason anywhere (name it as "reason not on record", do not invent one).
