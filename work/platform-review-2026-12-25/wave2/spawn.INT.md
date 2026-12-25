# Integration of wave 2: v4.158

Read `work/platform-review-2026-12-25/wave2/common.md` and `wave2/rulings.md`. You own what no other set may touch: `CLAUDE.md`, `.claude/settings.json`, `prompts/CHANGELOG.md`, the version banners of `prompts/cti-run.md` and `prompts/quality-audit.md`, `.claude/memory/`, `config/fork-manifest.yaml`, `config/branding.yaml` (comments only), `state/coverage_backlog.md`, and the two shim files named below. Report to `wave2/INT.md`. Do not commit.

Every set has returned. Their reports are `wave2/T.md`, `C2.md`, `F.md`, `A2.md`, `Q.md`, `N.md`, `D2.md`, `I.md`, `S.md`, `K.md`, `P.md`. Read each report's return summary and its "Requests" part for integration. Read no more of them than you need.

## Steps

1. **Version.** Banners to v4.158 in both master prompts. One CHANGELOG head entry `## 4.158 — 2026-12-25` in the form of the 4.157 entry (`### Why`, `### What changed`, `### What stays`), about 80 to 110 lines, no em dash and no semicolon in its body. It names: the threat model (and that it replaces the threat map of 4.157), cadence independence and gap fill, the fork model, the audit scope with Q's corrected numbers, the decision records 0001 to the last number, the fetched-content sentence and the secret scan, the pinned packages, `lookup.py` and `recall_check.py`, the hygiene fixes, and per changed prompt the text that each new rule replaced with the byte table from `wave2/P.md`. `### What stays`: PD-11 unchanged, every hard invariant, organization values empty.
2. **`CLAUDE.md`, ordered by the operator ("implement").** Apply the trim of `work/platform-review-2026-12-25/operator-claude-md.proposal.md` with its paste-ready blocks, then its addendum. Then bring it to the tree as it is now:
   - Command rows for the tools of v4.157 and v4.158: `threat_model.py`, `scope_rules.py`, `claim_ledger.py --sheet`, `cadence.py`, `fork_sync.py`, `adr.py`, `lookup.py`, `recall_check.py`, `legacy_review.py --unaudited`, and the changed rows the reports name. One short row each.
   - One pointer near the top: goals in `docs/goals.md`, the reasons for the rules in `docs/adr/` (read the record before changing what it covers, a change of such a decision writes a new record).
   - One rule: a new top-level path needs a line in `config/fork-manifest.yaml`.
   - Ruling 9 for the model sentence. Hygiene H15 (one line saying where open work stands: `state/coverage_backlog.md` and the latest report under `docs/audits/`).
   - **No binding rule may be lost.** Before you finish, list every ALWAYS and NEVER rule and every hard invariant of the file at `git show HEAD:CLAUDE.md`, and show for each where the new file carries it. Put that table in your report. If the proposal dropped one, restore it.
   - `python3 tools/test_prompt_commands.py` parses every command in this file and must pass.
3. **`.claude/settings.json`, ordered by the operator.** Add the one top-level line `"autoCompactWindow": 400000,` directly above `"modelSettings"`. Change nothing else in the file. Prove the file still parses (`python3 -c "import json;json.load(open('.claude/settings.json'))"`) and that `git diff` shows exactly one added line.
4. **Shims.** `grep -rn "threat_map" --include="*.py" --include="*.md" --include="*.yaml" --include="*.js" .` outside `work/`, `runs/`, `retros/`, `docs/audits/`, `docs/adr/` and `prompts/CHANGELOG.md`. When no caller is left, `git rm` `tools/threat_map.py` and `site/threat_map_model.py` and run the suites that used them. A remaining caller in another owner's file is reported, not edited.
5. **Fork manifest.** Classify every new path of this wave (`docs/adr/**` and `docs/goals.md` platform, `docs/decisions/**` instance, `threat-model/**` records instance with its README platform, `tools/requirements.txt` platform, the new tools, `config/instance.yaml` if F named it). `python3 tools/fork_sync.py check` and `python3 tools/test_fork_sync.py` must pass.
6. **Memory.** Update `.claude/memory/operator-directive-2026-12-25-threat-map.md` in place to the threat model name and add the operator's second set of directives of 2026-12-25 to it: the fires do not depend on the cadence and gaps fill automatically, a downstream fork personalizes by configuration and never receives upstream intel, organization values stay empty in the public example, decision records are kept. Apply the memory requests of A2, Q and F. Keep `MEMORY.md` an index with one line per file.
7. **Backlog.** Add two rows to `state/coverage_backlog.md` in the file's existing form, from `wave2/N.md`: IBM Verify Identity Access rated high by NCSC-NL and `notable` here, and CVE-2026-127506 named only in the Oracle entry's text and absent from its `cves[]`.
8. **Compose and check.** `python3 tools/compose_prompts.py --write` then `--check`, `python3 tools/state_edit.py check`, `python3 tools/adr.py check`, `python3 tools/test_prompt_commands.py`, then `python3 tools/check_run.py --all` (alone, with `export JINA_API_KEYS= JINA_API_KEY=`) and report its summary line. A failure that comes from another owner's file: name the file, the check and the message, and do not fix it.

Return at most 20 lines: the version, the `CLAUDE.md` size before and after with the rule table's result (rules kept, restored, none lost), the settings diff, shims removed or the callers left, the checks, and every problem for another owner.

## Added after the owners returned

- `tools/test_prompt_commands.py` holds `VERSION_TAG_CEILING` for `CLAUDE.md` (set by K at the file's current 42 tags). After the trim, lower it to the new count. That one constant is yours.
- `docs/cost-and-quality-v4.26.md` moved to `docs/measurements/2026-12-02-cost-and-quality.md` (P). Fix any reference in your files.
- The records `docs/adr/0034` to `0040` cite CHANGELOG 4.158: your entry must exist under that number and name them.
