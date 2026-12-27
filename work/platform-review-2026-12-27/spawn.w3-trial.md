# Lane w3-trial: one trial fire's mechanical path through the new stream, in a scratch copy

Read `spawn.common.md` first (rules, sandbox, return format). **You change nothing in the repository.** Everything happens in a scratch copy under `$TMPDIR` that you delete at the end. You write only your lane report `lanes/w3-trial.md` in this folder.

**Skills you must invoke and name in your return:** `engineering:testing-strategy` (what the trial must cover), `engineering:debug` on any failure.

## Why

Wave 3 (v4.166) rebuilt the vulnerability stream: every CVE is a row in `state/cves/`, one rule picks leads, a second rule picks due findings that get an entry without triage. Each part has its tests, and the stream core ran `stream` and `stream-close` in a copy. What nobody has run is the whole gate over a run that used the new path: a run record, a rule-admitted entry with the block `rule_admission`, a due finding that waits, a lead that is dropped, and `tools/check_run.py <run-id>` (full, not `--fast`) on it. The first real fire will be an unattended Sonnet agent reading `prompts/cti-run.md`. Find what would stop it.

## What to do

1. Copy the working tree to `$TMPDIR/trial` without `.git` internals you do not need and without `site/_site` (`rsync -a --exclude site/_site --exclude .git` and then `git init` plus one commit in the copy, or `git worktree` is NOT allowed, the sandbox blocks it). The tree holds uncommitted Wave 3 work: the copy must have it.
2. In the copy set the stream's cursor back four days (`state/cve_stream.json`), so that there are due findings and leads. Keys blanked: `JINA_API_KEYS= JINA_API_KEY=`. On this Mac network reads need `SSL_CERT_FILE=/etc/ssl/cert.pem`. GitHub's keyless limit may be used up: that must show as a source line, not as a failure.
3. Follow `prompts/cti-run.md` as a fire would, command by command, for the parts that touch the stream, with a run id of your own (form `2026-12-27T1300Z-intel`): Phase 0 (`run_record.py init`, the prior-coverage index, `plan_sweep.py`, `vuln.py stream`), the S8 slice and what `prompts/research-missions.md` and `prompts/rule-admitted.md` tell S8 to do, Phase 2 (`check_run.py --drops`, `stream-drop` for a lead, `due ... wait` for one finding, `due ... mismatch` for one if any fits), Phase 4 for ONE due finding (compose a real, short entry file from the finding's own public record through `tools/fetch_source.py`, with the block `rule_admission`, by `prompts/rule-admitted.md` and `prompts/entry-template.md`. If the network refuses, write the entry from the row's facts and mark it in your report as not sourced: the trial tests the mechanics, not the research), `stream-close`, `findings_close.py`, `run_record.py fill`, the retrospective file the gate asks for (minimal but in form), then `python3 tools/check_run.py <run-id>` in full.
4. Read every FAIL and WARN. For each say: a defect of Wave 3 (name file and line, and the fix you propose), a consequence of the trial's shortcuts (no research sub-agents, no verifier), or older than this wave.
5. Read the prompts as the agent would while you go: wherever a command in `prompts/cti-run.md`, `prompts/rule-admitted.md`, `prompts/research-missions.md` or `prompts/check-run-fixes.md` does not run as written, names a key the file does not have, or leaves you without the next step, that is a finding with `path:line`.
6. Run a second `stream` for a later run id after a `vuln.py watch` in the copy: the waiting finding and the carried leads come back exactly once, and the entry you composed settles its finding.
7. Build the site in the copy (`python3 site/build.py`) and check that your entry's page shows the rule line, that `/vulnerabilities/` lists the CVE as covered by it, and that the build prints no warning.
8. Delete the scratch copy.

## Return

At most 25 lines: whether the full gate passed on the trial run (the summary line), each defect of Wave 3 with file, line and proposed fix (most severe first), each place where a prompt does not match the tool, what you could not run and why. Confidence. Skills used.
