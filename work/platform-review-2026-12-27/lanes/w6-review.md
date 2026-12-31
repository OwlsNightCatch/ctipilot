# Cold review of lane w6-sec

Tree: worktree `agent-a7b2860fe465cb614`, base `cc7cc09c9`. The diff was read before the lane report. Nothing was changed there, no GitHub setting was touched, nothing outside the repository was probed.

## Blocks the wave

### B1. `docs/security.md` states a protection that the history contradicts

- `docs/security.md:48`: a push to `claude/**` can write "Everything but workflow files".
- `docs/security.md:57`: "The merge workflow's token cannot change a workflow file, because GitHub refuses that."
- `docs/security.md:78`: "Workflow files are out of reach: GitHub refuses them from a session's token."

Counter-evidence: `e89055f2c` (2026-09-30T13:24:42Z, committer `Claude`, with a `Claude-Session:` trailer) is the run commit of `2026-09-30T0634Z-audit`. It changes `.github/workflows/source-health.yml`. It stands on `main` in a straight line, and its successor `01318c423` recorded `publish_status: ok` at 13:27:24Z, under three minutes later. `4888ceeb6` (2026-09-30, also with a session trailer) changed `auto-merge-claude.yml` itself and is on `main`.

Limits: the history does not show which credential pushed, and GitHub or the app's rights may have changed since. The only support in the tree is the same sentence in `docs/architecture.md:341`, `docs/operator-patches.md:5`, `config/fork-manifest.yaml:171` and `docs/audits/2026-12-25-platform-review.md:319`. `gh-facts.txt` says nothing about it: the read of installed apps failed with 401.

Fix: say it is not verified and name the September commits. Set the state to open until the operator has read the Claude app's permission for workflows (add that to step 1). Then correct `docs/architecture.md:341` too.

### B2. "Links may hold nothing a shell or Markdown reads" is false

`docs/security.md:86`, and the comment at `tools/vuln_sources.py:228-229` ("nothing that a shell expands"). The pattern `WEB` accepts `https://a.example/;id`, `https://a.example/&id`, `https://a.example/a)b` and `https://a.example/x*`. Run against both `WEB` and `_url`: all four pass. Unquoted, `;id` and `&id` run a command. `)` closes a Markdown link.

Do not tighten the pattern: `&` stands in 35 stored links, `;` in 10, parentheses in 1. Fix the sentence and the comment: "links hold no space, quote, bracket, backslash, pipe, backtick or `$`. `&`, `;` and parentheses stay, because real links have them, so quotes on the command line are still needed."

## Fix before ship

### F1. The prompt contradicts the new way out of a refused push

`tools/publish_run.py:455-463` tells the fire to run `git reset --soft`. `prompts/cti-run.md:911` and `:922` still say: for exit 3 "Re-run `push`", and under **Always** "never roll back the local commit on a push failure". The tool's own last line also says "re-run push". In a scratch remote that refuses like GitHub, a plain re-run failed again with exit 3, and the reset path went through with exit 0. So the advice is right and the prompt is wrong.

Fix: a row "3, a rule of GitHub refused it: do what `push` prints", an exception in the **Always** line, a row for the new exit 1 (a key value in a commit never pushed), and no "re-run push" at the end after a refusal.

### F2. `fire_changes.py` lists clean merges as "a change of their own"

`tools/fire_changes.py:86-96`. `git log --cc --name-only` names every file that differs from all parents, so two sides that edited different lines of one file count. Proved in a scratch repository: a clean automatic merge is listed while its `--cc` diff has 0 lines. The one merge listed since 2026-12-20, `cc7cc09c9`, is such a case: 0 lines for the listed files. The lane report counts it as proof that the tool works. The docstring at :28 is wrong for the same reason. The new test uses a file only one side touched, so it cannot see this.

Fix: keep a merge only when `git show --cc --format= <sha> -- <paths>` prints something, and test a clean merge of one file edited on both sides.

### F3. The audit cannot apply its new rule

`prompts/quality-audit.md:184` asks for a review of each commit without a session and each merge "that no person made". The output names no author. Since 2026-12-20 it lists 11 commits without a session, among them four build waves of 18 to 85 files, all from interactive sessions. An audit that reads the rule strictly reviews all of them.

Fix: print the committer and say how to tell, or limit the rule to commits whose session is unknown and that touch hooks, settings, agent definitions, memory, the gate or `publish_run.py`.

### F4. "Profile check" is not "Closed"

`docs/security.md:52`. `compose-profile.yml` runs `tools/compose_prompts.py` from the pushed branch while a token with `contents: write` stands in `.git/config`. "It never commits to `main`" is what the script does, not a limit. It is the same case as the merge workflow, which the table rates Reduced. Fix: say so, state Reduced.

## Notes

- `tools/publish_run.py:305`: a key value that stands only in a commit message is not found (tried). `docs/security.md` says the tool compares "what it commits". Add "files, not messages", or check the message.
- `tools/publish_run.py`: if an earlier push of the branch was never merged, the soft reset drops that pushed commit and the next push is no fast-forward. Rare. Read from the code, not tried.
- `tools/vuln_sources.py:223`: `strftime("%Y")` does not pad years below 1000 on Linux with older Python versions, so `0001-01-01`, a usual empty date, could become `1-01-01`. From memory, not reproduced here (macOS, Python 3.13.3 pads). `return m[0]` after the check avoids it.
- `tools/vuln_sources.py:230`: `WEB` alone accepts a direction character (U+202E) in a CVE record's link. `_url` refuses it.

## What was checked and holds

**`publish_run.py`.** No healthy fire is stopped in what I tried: a new branch without upstream, a hash in a state file, clones of depth 1 and 2, a merge of `origin/main` that brings a file with a key already public. A key in a merge solved by hand and in a file added inside a merge is found. One false positive needs a re-fetch with `--depth=1` and a key that is already public. Without key variables the check returns at once. The refusal branch fires only on `GH013` or "rule violations" in git's error, so a network failure is still retried. No value is printed: variable and masked path only.

**Links and days.** 79 files, 23,305 rows, 12,399 links (8,251 different), 70,007 days. The new patterns refuse 0 links and 0 days.

**`fire_changes.py --since 2026-12-20`.** 47 lines, 4 kB: 2 commits of fires, 1 audit, 20 other sessions, 11 without a session, 1 merge. The volume is fine.

**Prompts.** No edit inside an `ORG-PROFILE` block. `compose_prompts.py --check` in sync, `test_prompt_commands.py` 8/8. No banner bump, as ordered. The only contradiction found is F1.

**`docs/security.md` and `SECURITY.md`.** Match `gh-facts.txt`: ruleset, bypass, collaborators, keys, hooks, secrets, token default, fork approval, secret scanning, private reports, HTTPS. Match the tree: five workflows with own permissions, no outside action, quoted inputs, `_safe_url`, path segments, `https` only in the page reader, the pull that runs upstream's newer tool, the unpinned fallback. A search of the history of `HEAD` for GitHub, Anthropic, Jina and AWS key forms hit three commits, in `SECURITY_REVIEW.md` and `site/test_build.py` only. I listed the files and did not open the values. Nothing about the operator's person, nothing from analytics, no key, no em dash, no semicolon.

**`w6-workflows.patch`.** Applies. A job's time limit does not count the wait for its concurrency group. 20, 30 and 15 minutes look ample for a repository of 365 MB and a build of several minutes, but no real run times were available. The publish step makes its own repository in `site/_site` and adds its own remote, and the build runs no git, so taking the token off disk breaks nothing. The clone step with the removal ran in a scratch repository, and no file under `.git` named the remote afterwards.

## Tests run, keys blanked

`publish_run` 38/38, `fire_changes` 8/8, `vuln_feeds` 33/33, `vuln` 127/127, `vuln_rows` 63/63, `fork_sync` 29/29, `prompt_commands` 8/8, `adr.py check` 0 problems. `check_run.py --all` was not run, as ordered.

Skill used: `engineering:code-review`.

**Ship after fixes.** B1 and B2 are changes of text.
