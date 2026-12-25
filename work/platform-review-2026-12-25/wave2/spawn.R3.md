# Cold fix-check of wave 2 (round 2)

Repo root `/home/user/ctipilot`. A large uncommitted change (version v4.158) was reviewed cold by two reviewers. Their reports: `work/platform-review-2026-12-25/wave2/R1.md` and `R2.md`. The owners then fixed the findings: sections "Review round 1" in `wave2/T.md`, `K.md`, `F.md`, `P.md`, `S.md`, `INT.md`, and `wave2/B1.md`. You did not see any of that work. You edit nothing except your report `wave2/R3.md` and scratch files under `/tmp`, which you delete.

Do, in this order:
1. **Each blocker and major of both reviews:** reproduce the reviewer's original failing case against the tree as it is now. Fixed means the case passes and a test pins it. Say which test. Two blockers and seven majors.
2. **What the fixes may have broken.** The fixes touched the verifier's claim ledger (`tools/claim_ledger.py`), the state merge (`tools/merge_state.py`), the gate (`tools/check_run.py`), publishing (`tools/publish_run.py`), the fork tool, test isolation across many suites, and the prompts. For each: run its suite, then try three inputs its tests do not cover. In particular:
   - Build the claim ledger for the three latest fires under `runs/` (find how a fire calls it in `prompts/cti-run.md` Phase 5.7 via `python3 tools/prompt_section.py cti-run --list`) in a scratch copy and compare it with what the committed tool at `HEAD` writes: it must be identical for fires that touched no threat model record.
   - In a scratch copy, let a fire add an agent event and answer an RFI, build the ledger, and confirm the rows are there, that `tools/verify_close.py` refuses to close with those rows unanswered, and that a correction path works end to end.
   - `tools/publish_run.py`: prove on a scratch repository with a bare remote that a push from a `claude/…` branch works as before, that the default branch is refused, and that a key value in a staged file stops the push without printing the value.
   - The isolation change: confirm no test now skips on this repository that ran before (compare the number of tests run per suite with `git stash`-free means: run the suite from a `git worktree` of `HEAD` under `/tmp` and from the working tree, and compare counts. Remove the worktree afterwards).
3. **The prompts after the fixes:** read the changed passages of `prompts/cti-run.md`, `prompts/quality-audit.md`, `.claude/agents/cti-research.md`, `.claude/agents/cti-verification.md` (use `git diff HEAD -- <file>`). Is any new instruction ambiguous, contradicted elsewhere in the same file, or naming a command or flag that does not exist (`python3 tools/test_prompt_commands.py -v`).
4. **The operator's limits:** nothing scans, probes or enumerates an organization or its suppliers. The shipped `config/org-profile.yaml` holds no organization value in any new block. No `publish` flag hides anything.

Do not run `python3 tools/check_run.py --all` with link checks (a gate agent runs it). `--no-link-check` is fine. Blank the reader keys: prefix commands with `JINA_API_KEYS= JINA_API_KEY=`.

Report `wave2/R3.md`: a table of the nine findings (fixed, partly, not) with the pinning test, then new findings as blocker, major or minor with path:line, evidence and a proposed fix, then what you checked and found sound. Return at most 15 lines. English, no em dashes, no semicolons.
