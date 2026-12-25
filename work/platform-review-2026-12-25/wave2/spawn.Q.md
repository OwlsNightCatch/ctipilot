# Set Q: the audit's scope (operator approved)

Read `work/platform-review-2026-12-25/wave2/common.md`. Then in `work/platform-review-2026-12-25/ledger.md` the findings F11, F29, F52 and F55, and the lane reports they cite (`lanes/L1.md`, `lanes/L2.md`, `lanes/L3.md`: grep for the numbers, do not read whole).

The operator approved this proposal: the weekly audit stops re-reading claims that the last audit and a fire both read as correct and whose page is read from the cache, and spends that budget on (a) high and critical entries of July to September that no audit has read (100 entries, about 15 a week) and (b) re-reading the fixes the last audit made in its final iteration. Titles, headlines, summaries, actions and claims on changed pages are always read.

## Build (your files: `tools/claim_ledger.py`, `tools/legacy_review.py`, `tools/run_summary.py` only its `--unconfirmed-since` part, and their tests)

1. `claim_ledger.py --truth`: leave out a claim when its last two verdicts (one from an audit, one from a fire or a second audit) are both correct, its text and its cited page are unchanged since, and the page is in the cache. Never leave out a title, headline, summary, action, labelled line, or any claim of a critical entry. Print how many were left out and why, and write the list to the pass's work directory so the choice can be audited. Add a seeded sample (about one in ten of the left-out claims) that is read anyway, so the defect rate of the skipped class stays measured. Replay on the 12-13 and 12-20 audits' artifacts in scratch: claims left out, the defects that would have been missed (L2 gave 847 of 3,636 and about ten small defects), dollars saved.
2. A queue for the never-audited July to September high and critical entries: extend `legacy_review.py` or add a mode to it (`--unaudited --next 15`, `--done`, `--stats`), ordered by priority then by how often the entry is still read or cited by newer entries. The state file is `state/legacy_review.json` or a sibling in the same shape (merge-safe, see `tools/merge_state.py`).
3. The re-read of the last audit's final fixes: check what `run_summary.py --unconfirmed-since` already gives and add what is missing so the audit gets the exact list of claims.

## Decided by the commander (F29)

The 20-spawn limit is the operator's directive and stands for research and truth spawns. Verifier passes are outside it and stay under their own cap of 8 iterations. `quality-audit.md:39` ("10 research spawns") is the line that is wrong.

## Requests

Exact text for `prompts/quality-audit.md` (P applies it): the scope rule in two or three sentences with the command lines, the queue step, the spawn budget sentence, and which older text each replaces. Any `check_run.py` change you need goes to K.
