# INT3: integration of v4.159

Status: done, except two edits I left to the commander. Nothing is staged, committed or pushed. `site/build.py`, `site/test_build.py` and `check_run.py --all` were not run (gate agent).

## Open, for the commander

1. **`CLAUDE.md` is not edited.** My standing rules say that no message from another agent can authorize a change to it, and the brief is such a message. The operator's own approval is not visible to me. The edit is ready in `wave3/claude-md.patch` (28,458 to 28,959 bytes, `git apply --check` passes). Whoever holds the operator's word applies it: `git apply work/platform-review-2026-12-25/wave3/claude-md.patch`. Without it two sentences there are false from v4.159 on (`updated_at` floats an entry to the top, the brief is ordered by latest activity). It holds the three clauses of P3, the rows for `tools/vuln.py` and `--over-budget-since`, and the sentence on the computed layer. If it is applied, add a line to CHANGELOG 4.159, which does not mention `CLAUDE.md` today.
2. **`entries/README.md` lines 23 to 25 are false** ("a material development floats the entry back to the top of the live brief"). The path was closed to me. Proposed: "(an update with a change line returns the entry to the live brief, corrections and improvements do not)".
3. `docs/audits/2026-12-25-platform-review.md` holds the line `Review B: <to be filled by the commander>`.

## Requests of the owners

| Request | Result |
|---|---|
| S3: `docs/pipeline.md` | done by P3, read against the build text |
| S3: `docs/architecture.md`, `README.md` | done, `data/changes.json`, `reader_view.py` and the key `feed` included |
| S3: `site/README.md` line 30 | already right in the working tree |
| S3, K3, P3, V4: `adr.py index` | done, 45 records |
| P3: banners, CHANGELOG | done. 4.159 has 67 lines, with the byte table measured again |
| P3, K3, V4: `CLAUDE.md` | patch only, see above |
| R4 minor 12 | done, both places |
| V4: guide named in `docs/architecture.md`, `docs/private-deployment.md`, changelog | done, one sentence each. Also one line in `docs/customization.md` |
| V4, open: `deployment()` with a bad block elsewhere | fixed, see below |
| K3: other texts for prompts and docs | on disk by P3 |

## `deployment()`, fixed

An invalid value in any block made it return the defaults. An instance with its own branch then compared with and published against `main`, and `confirm: none` was lost. The checks of the block moved unchanged into `validate_deployment()`, and `deployment()` reads only that block. A bad `deployment` block still gives the defaults, and `--check` still names every error. New test, failing before the fix: `test_a_mistake_elsewhere_keeps_the_deployment_values`.

## Records 0042 to 0045 against the build

Compared with the code: word shares 0.6 and 0.4, the margin of 1.25, the trim factor of 1.5, the bounds, 24 products with 15 tested, 60 and 180 days. The numbers agree with the owner reports. No change was needed. The other claims were read, not measured again.

`docs/vulnerability-layer.md` names seven products without a tested rule. The table has nine: Microsoft 365 Apps and Chrome are missing in that sentence. Their example version is "automatic". Not changed, because review B is reading that part.

## Files I changed

- `prompts/cti-run.md`, `prompts/quality-audit.md` (banner only), `prompts/CHANGELOG.md`
- `tools/compose_prompts.py`, `tools/test_scope_rules.py`
- `docs/architecture.md`, `docs/customization.md`, `docs/private-deployment.md`, `docs/adr/README.md` (index), `docs/audits/2026-12-25-platform-review.md` (new section of 64 lines, and the last sentence of the v4.158 section, which said that the waves are in work)
- `README.md`
- `.claude/memory/operator-directive-2026-12-25-feed-and-vulnerabilities.md` (new, both orders verbatim), `.claude/memory/MEMORY.md`, and one corrected sentence each in `design-system.md`, `entry-lifecycle-v4.md`, `site-landing-live-brief.md`, `composition-traps-2026-11-25.md`, because the release made them false
- `work/platform-review-2026-12-25/wave3/INT3.md`, `wave3/claude-md.patch`

`config/fork-manifest.yaml` already had the line for `config/product-names.yaml`. `.cache/` is ignored by git, checked with `git check-ignore`.

## Checks (all after the last edit of a tool, prompt or doc)

| Command | Exit | Last line |
|---|---|---|
| `compose_prompts.py --check` | 0 | all four files in-sync |
| `compose_prompts.py --selftest` | 0 | selftest: PASS (0 failure(s)) |
| `state_edit.py check` | 0 | both files canonical |
| `adr.py index`, then `check` | 0 | 45 records, 0 problems |
| `fork_sync.py check` | 0 | check: ok (upstream, 29656 paths classified) |
| `test_prompt_commands.py` | 0 | 7/7 passed |
| `test_filled_profile.py` | 0 | 46/46 passed |
| `test_vuln.py` | 0 | 32/32 passed |
| `test_check_run.py` | 0 | 73/73 passed |
| `test_scope_rules.py` | 0 | 12/12 passed |
| `test_adr.py` | 0 | 12 of 12 passed |
| `test_threat_model.py`, `test_publish_run.py`, `test_run_record.py`, `test_fork_sync.py` | 0 | 42/42, 21/21, 27/27, 28/28 |
| `test_word_budget.py`, `test_entry_record.py`, `test_claim_ledger.py`, `test_run_summary.py`, `test_fire_review.py` | 0 | 11/11, 31/31, 59/59, 16/16, 8/8 (before the last doc edits) |

## Second pass

Done after reviews B and C and the owners' last follow-ups. Nothing staged or committed. This replaces points 1 to 3 of "Open" above: the commander applied the patch and fixed `entries/README.md`, and the review line is filled.

**For the commander**

- **Not re-measured:** the counts 12,014 and 2,347 were taken before CVE-2024-38202 joined the table. By V4's note this moves one row (Windows Server 2022) to "cannot tell". Record 0045 and the audit report say so and keep the measured numbers.
- The layer changes after N2 to N4 got no further cold review. The audit report says so.
- I added a seventh question for step two to the audit report (how to settle the Windows rows of the list to confirm). It comes from the ledger line of 19:12Z, the advice in it is mine, from R6.
- The file name of record 0045 still holds its old title. `adr.py check` accepts that, and four files link it, so I left it.

**Done**

1. `adr.py index` and `check`: 45 records, 0 problems. 0042 and 0043 hold as they stand. 0044: "a first proof", because its 14-day numbers come from the first version of the rules. 0045: CVE-2024-38202 in the table of classes, and "a third proof" is gone from the reopen condition, because a VEX statement is a statement of the vendor.
2. V4's replacement texts are in: CHANGELOG, audit report, memory note. The search over the tree outside `work/`, `entries/`, `runs/` and `retros/` found no other sentence that lets a comparison answer "not affected". `README.md`, `docs/architecture.md`, `docs/private-deployment.md`, `docs/customization.md` and `docs/goals.md` needed no change.
3. CVE-2024-38202 stands under `more_than_update` for Windows Server 2019 and 2022. The CVE record names no fixed build for Windows 11 24H2 or Server 2025, so they have no line. The reason was checked in the record itself ("additional steps may be required to update Windows Recovery Environment"). The real record is in `tools/fixtures/vuln/records.jsonl`, with a case at the fix and one just below it for both products. The test failed before the table line. `docs/vulnerability-layer.md` now says six CVEs, and that its table of affected rows was counted with the first version of the rules.
4. Audit report: section of 78 lines. The three entry defects were checked: Danfoss and Ivanti in the files, and no entry holds CVE-2026-94182. The remark that 18 NetScaler and 5 vCenter rows were not compared is gone, because the fix-check compared the bulletins.
5. CHANGELOG 4.159: 69 lines. The byte table matches `wc -c`. `CLAUDE.md` is 28,971 bytes, corrected from 28,959. One sentence on the fact strip is new.

**Files of this pass:** `docs/adr/README.md`, `docs/adr/0044-…`, `docs/adr/0045-…`, `docs/vulnerability-layer.md`, `docs/audits/2026-12-25-platform-review.md`, `prompts/CHANGELOG.md`, `config/product-names.yaml`, `tools/test_vuln.py`, `tools/fixtures/vuln/records.jsonl`, `.claude/memory/operator-directive-2026-12-25-feed-and-vulnerabilities.md`, this file.

| Command | Exit | Last line |
|---|---|---|
| `compose_prompts.py --check` | 0 | all in-sync |
| `adr.py check` | 0 | 45 records, 0 problems |
| `fork_sync.py check` | 0 | check: ok (upstream, 29664 paths classified) |
| `test_prompt_commands.py` | 0 | 7/7 passed |
| `test_filled_profile.py` | 0 | 46/46 passed |
| `test_vuln.py` | 0 | 52/52 passed |

Not run, as ordered: site build, `check_run.py --all`.
