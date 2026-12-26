# Cold review of release v4.163 (the whole diff)

You review a change you did not write. Work in `/home/user/ctipilot`, read-only: change no tracked file, do not commit or push. Scratch files go under `/tmp/pr-cold/`. Your report file is `work/platform-review-2026-12-26/cold.md` (the one file you write in the tree).

**What it is.** The architecture challenge of 2026-12-26 (`docs/audits/2026-12-26-architecture-challenge.md`) found defects in this autonomous threat intelligence pipeline. The operator ordered them built and answered five questions (`work/platform-review-2026-12-26/contracts.md`, C1 to C4 and C3a: these are the operator's decisions, do not re-argue them, check that they were built as narrowly as stated). Twelve implementers changed tools, the site, prompts and docs. Their reports are under `work/platform-review-2026-12-26/impl/`. The diff is `git diff origin/main` plus the untracked files (`git status --short`).

**What runs on this code.** An unattended routine fires at 03:55 UTC every day and reads `prompts/cti-run.md` from `main`. It researches, writes entries, runs `tools/check_run.py`, spawns verifiers, and publishes with `tools/publish_run.py`. A weekly audit reads `prompts/quality-audit.md`. A defect here breaks a fire that nobody watches, or publishes something wrong to a public site. That is the measure for severity.

**Read first:** `CLAUDE.md` (the hard rules and invariants), `.claude/rules/prompt-editing.md`, `contracts.md`. Read an implementer's report only after you have formed your own view of its part of the diff, so that its claims do not steer you.

## What to look for, in this order

1. **A fire breaks.** A command quoted in a prompt that the tool does not accept. A new check that fails or warns on what a correct fire writes (replay the gate on the last three fires: `python3 tools/check_run.py <run-id> --no-link-check`, run ids under `runs/2026-12-2*/`, and think about a fire on v4.163, which the store does not have yet: build a fixture run if you need one). A step the prompt now asks for that cannot be done in the routine container. A tool that now needs the network or a file that a fresh clone does not have. An exit code that changed.
2. **Something wrong gets published or a hard invariant weakens.** Two-source verification, no IOCs, one entry per finding, the changelog rule, no direct push to `main`, the mechanical gate, the verifier loop, relevance discipline, the notification policy (nothing new may be sent, only recorded). Check C1 hardest: the CVE record must never count as a source of a finding, in every check that counts sources.
3. **Old data changes meaning.** The store has 1,315 entries and about 500 run records. Nothing may fail, warn or render differently for them unless the report of the set says so and why. Check the claim "byte-identical" for the feeds on a build if you doubt it. Check the STIX and MISP `modified` logic for a date that moves backwards or into the future.
4. **Prompts and code disagree.** For each of C1, C2, C3, C3a and the notification step: read the prompt text, the doc text, the decision record and the code, and say where they differ.
5. **Tests that prove nothing.** A test that passes with the change reverted, a replay number that the implementer could not have measured, a fixture shaped to pass.
6. **Prompt cost and clarity.** `prompts/cti-run.md` is read in every fire. A new line that an agent would misread, that repeats another line, or that states a rule the gate already enforces without adding what to do.
7. **Security of what was added.** The vendored analytics script and its hash, the fetch tool's new read path (a URL that reaches it comes from a web page), the notification text (built from an entry's title: can a title carry something that should not go to a phone), anything that writes outside its directory.
8. **The fork contract.** A new config key ships empty and an empty value means the default. A new top-level path has a line in `config/fork-manifest.yaml`. No site-identity literal in `site/build.py`.

Run what you need: the test files, `python3 tools/check_run.py --all --no-link-check`, `python3 tools/test_prompt_commands.py -v`, `python3 tools/compose_prompts.py --check`, `python3 tools/adr.py check`, `python3 site/test_build.py`. Blank the reader keys: `JINA_API_KEYS= JINA_API_KEY= <command>`. Do not call `publish_run.py push` or `live`. No network call that carries an organization value.

## Output

`cold.md`, at most 150 lines. One line of verdict first: ship, ship after fixes, or do not ship. Then the findings, most severe first, each with: severity (blocks the fire / wrong output / drift / nit), file and line, what happens and how you know (the command you ran and its output, or the two texts that disagree), and the smallest fix. Then what you checked and found sound, in a few lines, and what you did not check. Do not list style. Do not praise. A finding you could not confirm by running or reading the code is marked "unconfirmed".

Return at most 25 lines to the commander: the verdict and the findings by severity with file and line.
