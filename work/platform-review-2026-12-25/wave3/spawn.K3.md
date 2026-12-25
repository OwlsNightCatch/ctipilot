# Owner K3: gate and tools for the short entry and the quiet update (v4.159)

Repo root `/home/user/ctipilot`. Read, in this order: `work/platform-review-2026-12-25/wave3/common.md` (the operator's words and the rules: ignore its "read-only" line, you implement), `wave3/rulings.md` (decisions that override the reports), then the requests addressed to the gate and tools in `wave3/U2.md` (G1 to G8, E1 to E4), in `wave3/U2R.md` (the second reader's corrections and rules to add) and in `wave3/U1.md` (the `updates[].change` block: its kinds, when the tool requires a line, when it refuses a kind). Then `work/platform-review-2026-12-25/common-impl.md` for the working rules.

Your exclusive files: `tools/check_run.py`, `tools/entry_record.py`, `tools/claim_ledger.py`, `tools/claim.py`, `tools/findings_close.py`, `tools/verify_close.py`, `tools/run_summary.py`, `tools/fire_review.py`, their tests, and `docs/pipeline.md` only for the schema tables of the fields you add (the prompts owner owns the rest of that file: write your table text into your report for them if they are editing it). The site owner and the prompts owner work at the same time on `site/**` and `prompts/**`, `.claude/agents/**`. Report to `wave3/K3.md`.

## What to build, tests first

1. **`updates[].change: {kind, line}`** in the schema and in `entry_record.py add` and `amend`: optional, six kinds as designed, a line of at most 25 words. The tool requires it on the four moves of ruling 1 and refuses a kind the record's own diff does not support. A record without it is quiet. `updated_at` keeps its rule. The gate checks form and the same consistency. Records written before v4.159 are never touched and never fail.
2. **The word budget** with the bounds of ruling 5, counted in reader words without citations: one shared counting function used by the gate, by `entry_record.py outline` (prints each part against its bound) and by the site owner if they ask. WARN above a bound for entries first published from v4.159 on (decide the cut-over by `prompt_version` of the entry's run, not by date). No FAIL. The multi-stage allowance of ruling 5 needs a mechanical signal: propose the smallest one (for example the count of Detection list items) and say so.
3. **The rules of ruling 6 that a tool can check:** a headline or summary number or CVE that the body does not contain. A fact that a field holds is not flagged as missing prose. Do not try to judge prose meaning mechanically.
4. **G6 (ruling 8):** a citation covers the uncited sentences before it within its paragraph or labelled line, each sentence still its own claim row. Prove on the claim ledgers of the five latest fires that no claim loses its evidence and that the row count does not drop. This must be right: it is the verifier's scope.
5. **Restating fields:** U2 measured that title, headline, summary, actions and records hold 26% of first-pass claims and 39% of defects. Implement its request for these only if it lowers the defect rate without hiding a claim from the verifier. If a claim would leave the verifier's scope, do not ship it and say why.
6. **Audit support (ruling 9):** a command that lists the critical and high entries of a window over 1.5 times their bound, with their numbers, for the weekly audit (`run_summary.py` or `legacy_review.py`, whichever fits).
7. **Measure:** run the gate over the whole store and report how many entries would WARN by class if the cut-over did not exist, and that with the cut-over `python3 tools/check_run.py --all --no-link-check` stays at 0 warn and 0 fail.

Run every suite you touched plus `python3 tools/test_prompt_commands.py`. Blank the reader keys for every command (`JINA_API_KEYS= JINA_API_KEY=`). No commit. Return at most 20 lines: what shipped, what you declined and why, the measurements, and the exact text the prompts owner and the site owner need from you.

## Added by the commander

- v4.158 is committed, the tree is clean. A fourth owner builds new files `tools/vuln*.py` and edits `config/org-profile.yaml` and `tools/compose_prompts.py`: not yours.
- Run every command that starts git under `timeout 120`, and never more than one full `site/build.py` or `check_run.py --all` at a time (the container has 16 GB for all agents).
