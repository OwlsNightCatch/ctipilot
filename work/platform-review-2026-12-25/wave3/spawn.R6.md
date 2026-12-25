# Fix-check of v4.159 (reviewer C, fresh eyes on the fixes only)

Repo root `/home/user/ctipilot`, branch `claude/adoring-knuth-h0bxac`, an uncommitted release on top of commit `fe1231d3`. Two cold reviews found blockers and majors. The owners say they fixed them. You check that each fix holds, that it broke nothing next to it, and whether the same class of fault stands somewhere the reviewer did not look. You do not review the release again from the start.

Read first: `work/platform-review-2026-12-25/wave3/R4.md` (review A), `wave3/R5.md` (review B), `wave3/rulings.md`, `wave4/rulings.md` (ruling 9 above all), and the follow-up sections of the owners: `wave3/K3.md` "Follow-up 2", `wave3/P3.md` "Follow-up 2" and "Follow-up 3", `wave3/S3.md` "Follow-up 2", `wave4/V4.md` "Follow-up 2", `wave3/INT3.md`.

## What to check

1. **Review A (gate and verification):** B1 (every sentence of an entry stands in a claim row, also under 25 characters, also after `.**`, `."`, `.)`), M1 (page checks for dates, versions, CVSS and CVE ids of covered sentences), M2 (replaced action), M3 (first version in `cves[].fixed`), M4 (`internal` record making one of the four moves FAILs, a `correction` or `improvement` gets a NOTE), M5 (one citation rule in every file). Build your own cases, do not reuse the owner's tests. For B1 write three paragraphs of your own with short never-cut facts and run `tools/claim_ledger.py` on a scratch entry.
2. **Review B, site:** S1 (fact strip and fix versions on entries with several CVEs: read ten entries with two or more CVEs in the built site and compare the strip with "Do now" and the CVE details), S2 (window after "back", in Chromium at 1440 and 390 pixels), S3 (closed list caption and the "fix now exists" derivation: read 20 quiet rows of December and say how many hide something a responder must do), S4 (fix state without a CVE id).
3. **Review B, layer:** L1, L2, L3 and ruling 9. Attack "not affected" again with products the reviewer did not probe: pick five products from `config/product-names.yaml` that still have a tested rule, and for each read 10 "not affected" answers near a fix back against the record's `versions[]` and `changes[]` and, where the record is thin, the vendor's advisory. One more class of false "not affected" is a blocker and triggers ruling 9.5. Also L4 (stale vendor statement), L5 (time limit with a slow local server), L6 (one update row per product and branch), L8 (rows of a product's own assigner that no name matches are listed).
4. **Text against build:** five sentences each from `prompts/cti-run.md` step 3a, `prompts/check-run-fixes.md` (rows `change-line`, `citation-tokens`, `citation-cve`, `word-budget`), `docs/adr/0042`, `docs/adr/0045` and `docs/vulnerability-layer.md`, each checked against the code it describes.

## Rules

- Read-only on the repository. You write only your report `work/platform-review-2026-12-25/wave3/R6.md` (write into it as you go, a restart of the container is possible) and scratch under `/tmp/R6/`, removed at the end.
- 16 GB are shared with other agents. Every git and network command under `timeout 120`. Never `cp -r` a git worktree, never fetch between scratch repositories, never run `tools/fork_sync.py` against a scratch upstream. One `python3 site/build.py` at most, and only when `pgrep -f site/build.py` shows none. Never `python3 tools/check_run.py --all`.
- Blank `JINA_API_KEYS` and `JINA_API_KEY` in every command. The layer runs only with `tools/fixtures/filled-profile.yaml` or fixtures. Nothing about an organization leaves the container. Block the site's analytics host in any browser script (`page.route` on every request that is not `127.0.0.1`).
- Chromium and Playwright are installed (`require('playwright')` works from any directory). Screenshots at deviceScaleFactor 1.

## Report

Per checked finding one line: holds, holds with a limit (say it), or does not hold (file, line, shown case, proposed fix). New findings classed blocker, major, minor. Say what you did not check. Return at most 15 lines, verdict first: release, release after named fixes, or do not release.
