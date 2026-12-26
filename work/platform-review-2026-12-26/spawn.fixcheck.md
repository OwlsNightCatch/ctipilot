# Fix check of release v4.163 (second cold pass, on the fix round only)

You review fixes you did not write. Work in `/home/user/ctipilot`, read-only: change no tracked file, do not commit or push. Scratch goes under `/tmp/pr-fixcheck/`. Your report file is `work/platform-review-2026-12-26/fixcheck.md` (the one file you write in the tree).

**What it is.** A first cold reviewer read the whole diff of this release and wrote `work/platform-review-2026-12-26/cold.md`. Three implementers then fixed its findings (`impl/F1.md`, `impl/F2.md`, `impl/F3.md`). The files as they stood before the fix round are in `/tmp/pr-prefix/` (same relative paths), so `diff -u /tmp/pr-prefix/tools/check_run.py tools/check_run.py` shows what a fix changed. Files the fix round created have no copy there. `CLAUDE.md` holds the hard rules, `work/platform-review-2026-12-26/contracts.md` the operator's decisions (do not re-argue them).

**What runs on this code.** An unattended routine fires at 03:55 UTC daily, reads `prompts/cti-run.md`, runs `tools/check_run.py` and publishes to a public site. A defect breaks a fire nobody watches or publishes something wrong.

## What to do

1. For each finding of `cold.md` (1 to 10): read the fix in the code, not in the implementer's report. Is the defect gone? Try to break the fix: for finding 1 (the CVE record page), invent spellings the tests do not hold (mixed case in the host, a trailing slash, `?ID=`, a second `id` parameter, the `/#/CVERecord` route, percent-encoding of the query, whitespace, a redirect-style URL that embeds the page as a parameter of another host) and run them through the gate's function and the site's helper. Report any that is accepted as a countable source or that the two helpers judge differently.
2. Did a fix break something else? Run the test files of every file the fix round touched, then `python3 tools/check_run.py --all --no-link-check`, `python3 tools/test_prompt_commands.py`, `python3 tools/compose_prompts.py --check`, `python3 tools/adr.py check`, `python3 site/test_build.py`. Blank the reader keys: `JINA_API_KEYS= JINA_API_KEY= <command>`.
3. The notification text changed (finding 5). Read what `tools/publish_run.py` prints now, and the Phase 7 lines of `prompts/cti-run.md` and `prompts/quality-audit.md` that tell the agent what to send and how to record it. Do the prompt, the tool's `--help` and the tool agree, word for word where a command is quoted?
4. The estate rule gained two wordings (finding 3). Read the six December lines it questions (`impl/F1.md`) and say whether any is a false question that would cost a fire a pointless re-judgement every day.
5. Anything else you see in the fix diff that is wrong.

Do not call `publish_run.py push` or `live` on a real run. No network call that carries an organization value.

## Output

`fixcheck.md`, at most 80 lines: verdict first (ship, or fix first), then per finding of `cold.md` one line (fixed, not fixed, fixed with a new defect), then new findings with severity, file and line, evidence and the smallest fix, then the result lines of the commands you ran. Return at most 15 lines to the commander.
