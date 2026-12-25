# Owner P3: prompts and docs for the short entry and the quiet update (v4.159)

Repo root `/home/user/ctipilot`. Read, in this order: `work/platform-review-2026-12-25/wave3/common.md` (the operator's words and the rules: ignore its "read-only" line, you implement), `wave3/rulings.md` (decisions that override the reports), `.claude/rules/prompt-editing.md` and `.claude/rules/decision-records.md`, then the prompt requests in `wave3/U2.md` (P1 and following, with full replacement text), the second reader's corrections in `wave3/U2R.md`, and the prompt requests in `wave3/U1.md` (how a fire decides whether an update returns to the feed and writes its change line). Then `work/platform-review-2026-12-25/common-impl.md`.

Your exclusive files: `prompts/**` except `prompts/CHANGELOG.md` (an integration agent writes it: put your CHANGELOG text into your report, with `### Why`, `### What changed`, `### What stays`, and for each rule you add the text it replaces), `.claude/agents/**`, `docs/pipeline.md` (the tools owner sends schema table text through `wave3/K3.md`), `docs/goals.md` only if the reader goal needs a sentence, and new decision records under `docs/adr/` through `python3 tools/adr.py new`. The tools owner (`tools/**`) and the site owner (`site/**`) work at the same time. Report to `wave3/P3.md`.

## What to write

1. **Composition (Phase 4 of `prompts/cti-run.md`):** the entry is short by construction. The bounds of ruling 5, the rules of ruling 6, and the order a responder reads in (what it is and who is affected, what to do, how to detect and triage, then the rest). Take U2's replacement text as the base and apply every correction of the second reader: its P1 as written cuts "no workaround", "this update is not enough" and "whether data left is open", and that must not happen. State the principle and the bounds once, with one worked example of at most 120 words. Do not add a list of banned phrases. Say what makes a sentence earn its place: it changes what a responder does, checks or concludes.
2. **Updates:** when an update returns the entry to the feed (the four moves, the six kinds) and when it is quiet. The change line: what changed and what the reader does differently, at most 25 words, supported by the section's cited text. An update section says only the delta.
3. **The verifier (`.claude/agents/cti-verification.md`):** rule F8 today pushes text into entries (67 of 82 new entries grew between first and last pass). Change it so that a finding asks for a missing fact only when it changes a decision or a detection, and names the dropped condition when a shortened sentence widens a claim. The verifier checks the change line like any claim. A finding never asks for a longer entry as such.
4. **The research agent (`.claude/agents/cti-research.md`):** only what it must hand over differently, if anything. Probably nothing: say so.
5. **The audit (`prompts/quality-audit.md`):** ruling 9 as one item, with the command the tools owner provides (name it from `wave3/K3.md` when it stands there, else write a placeholder line in your report for integration and do not put a command into the prompt that does not exist: `python3 tools/test_prompt_commands.py` must pass). Cut-only, through the changelog, `internal: true` when no reader-facing statement changes.
6. **Net size:** both master prompts must end smaller than they are now. U2 found 6,590 bytes to cut. The stories of past incidents leave the prompts (their dates go into your CHANGELOG text). Report bytes before and after per file.
7. **Decision records:** one for the quiet update (it changes what ADR 0016's lifecycle rule means for the feed: read 0016 and decide between a new record that refines it and one that supersedes it), one for the content budget. Each with the alternatives the design lanes rejected and a reopen condition (the budget's: the next review, after rewrites of a multi-stage campaign and a large advisory). `python3 tools/adr.py index` and `check`.
8. **`CLAUDE.md`** is not yours. Write the one clause it needs into your report.

Every rule you write must be checkable by the gate or the verifier, or it is a guide and says so. Wording for the prompts: plain, short sentences, no em dashes, no semicolons, positive form where possible, the reason next to the rule in a few words.

Run `python3 tools/test_prompt_commands.py`, `python3 tools/compose_prompts.py --check` (never hand-edit an ORG-PROFILE block), `python3 tools/adr.py check`. Blank the reader keys for every command. No commit, no banner bump (integration does it). Return at most 20 lines.

## Added by the commander

- Your decision records take the numbers 0042 and 0043. Another owner writes 0044 and 0045 at the same time. Do not run `python3 tools/adr.py index` (integration does), only `check`.
- v4.158 is committed. `prompts/cti-run.md` stands 2,405 bytes above its v4.157 size, so the net cut of this wave matters: report both master prompts against their v4.158 sizes.
- Run every command that starts git under `timeout 120`.
