# Fix set S: sources, backlog rows and the parliament fallback

Read `work/platform-review-2026-12-25/common-impl.md` first. It carries the rules, working style and output contract that bind you. Your report file is `impl/S.md`. The evidence is in `work/platform-review-2026-12-25/lanes/L5.md` (read its source section and its findings on MongoDB, ZeroTier, SEPPmail, Censys and amendes.gouv.fr).

**Your files.** `sources/sources.json` and `state/source_health.json` (only through `python3 tools/state_edit.py` and `python3 tools/source_health.py`), `state/coverage_backlog.md`, `tools/fetch_source.py` and its test suites `tools/test_fetch_source_*.py`, `.claude/memory/source-fetch-blocks.md`.

**1. Source edits.** The L5 analyst prepared 12 exact commands in `work/platform-review-2026-12-25/scratch/L5/edits.sh` (the new record is in `scratch/L5/src-hn.json`) and proved them on a throwaway copy. The commander approves them. Read the script, then run each command on the repo, then `python3 tools/state_edit.py check`. In short: `ahnlab-asec`, `forescout-research`, `f6-press-releases` and `kaspersky-securelist` to `webfetch`. `censys-blog` health command to its listing, `binarly-blog` to its working feed. Demote `schneier`. `cert-pl` to the standard tier. Swap the tiers of `watchtowr` and `watchtowr-intelligence`. A new candidate record for Hacker News incident titles (a discovery lead only: its reliability letter must say so, and nothing is ever cited from it). If a command fails, fix the command, not the tool, and report it. Then `python3 tools/source_health.py --only <the ids you changed>` and report each verdict.

**2. Parliament fallback.** `parlament-ch-odata` has returned HTTP 403 since 12-24 on every transport, and it was the only source behind two Federal Council answers. `api.openparldata.ch` reads and returned the same answer text. Add it as a fallback inside the `parlament` recipe of `tools/fetch_source.py`: tried when the primary host fails, with the output saying which host answered. Test first (no live network in the test). Then one live call to prove it.

**3. Backlog rows.** Add open rows to `state/coverage_backlog.md` in the file's own format (look at the newest rows, one of them is a Java4Shell row another implementer added today), so the next fire acts on them. This review session publishes no entry itself. Rows:
- MongoDB Ops Manager CVE-2026-155101: dropped on 12-24 as "patch cycle" although the fire's own research note says pre-authentication Global Owner takeover with default self-registration. Publish candidate at `high` after reading MongoDB's own bulletin. CERT-FR and the vendor disagree on whether 8.0.29 and 9.0.3 are fixed.
- ZeroTier vendor intrusion (18 to 22 December, vendor notice 2026-12-25T01:00Z): hosted controller keys possibly accessed, customers asked to create new networks and re-enrol MFA. Publish candidate at `high`. The status page is a JavaScript shell, its API endpoint reads (L5 names it).
- SEPPmail critical entry: the vendor says only hotfix 15.1.2.2 closes the GINA flaw, 15.1.2.1 does not. The entry needs an `update` record.
- Censys report of 2026-12-23 on mass exploitation of WordPress file-upload plugins: `notable`, short, fold the Elementor Pro and Forminator deltas into it.
- amendes.gouv.fr: the Paris prosecutor says ANSSI confirmed the compromise, which meets the 12-25 drop's reopen condition. `routine`.
Each row carries its source lead and the date added. Keep rows short.

**4. Memory.** `.claude/memory/source-fetch-blocks.md`: add what this session learned in at most five lines (the four hosts that now read only through WebFetch, the parliament fallback host), and correct any line your edits make stale.

**Verify.** `python3 tools/state_edit.py check`, `python3 tools/test_state_edit.py`, `python3 tools/test_source_health.py`, your `fetch_source` suites, `python3 tools/test_prompt_commands.py` (it parses every source `health_cmd`). Blank the reader keys first.
