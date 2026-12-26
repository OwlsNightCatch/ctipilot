# Lane RT: review of every tool (read-only)

Read `work/platform-review-2026-12-25/wave6/common.md` first. You write only `wave6/RT.md` and scratch under `/tmp/RT/`. About 60 minutes.

Scope: all 91 `tools/*.py`, `tools/fixtures/`, anything else under `tools/`, the scripts under `.claude/hooks/`, the Python modules under `site/` (as code, not as design), and files in the repository root and under `config/`, `state/`, `sources/`, `entities/` that no code reads.

1. **Inventory by script, not by eye.** For every tool: who calls it (a prompt, an agent definition, `CLAUDE.md`, a doc, a workflow under `.github/workflows/` (read only), another tool, a test), whether it has a test file, whether `--help` works, its size. Write the table.
2. **Not used.** A tool, function, flag, fixture, config key, state file or doc-referenced path that nothing calls or reads. For each: proof (the greps you ran) and a recommendation: remove, or keep with the reason.
3. **Does it work.** Run every `tools/test_*.py` one at a time (never `python3 tools/check_run.py --all`, never `python3 site/build.py`, which other lanes may run) and record the last line and the time. For tools without a test, run `--help` and one harmless read-only call. Report every failure, traceback and warning.
4. **Does it make sense.** Two tools that do the same thing, logic copied between files instead of imported, a tool that writes where its doc says it only reads, a command whose output nobody reads, hard-coded dates, paths or counts that have gone stale, error handling that hides a failure from a fire, a network call without a timeout.
5. **Risk for the unattended fire.** Any tool on the fire path (`prompts/cti-run.md` names them) that can hang, exit non-zero for a reason the prompt has no recipe for, or write outside its files.
6. **Leftovers.** Files and directories that look like scratch or history and are tracked (`git ls-files` for odd places, `work/` directories that belong to no run and no review, `site/` modules nothing imports, large tracked files).

For each finding: file and line, the proof, the proposed change. Class them blocker, major, minor. Do not edit. Return at most 15 lines, counts first.
