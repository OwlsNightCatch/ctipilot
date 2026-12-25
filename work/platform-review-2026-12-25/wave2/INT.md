# INT: integration of wave 2, v4.158

## What was done

1. **Version.** Banners of both master prompts at v4.158. CHANGELOG head entry, 97 lines, no em dash or semicolon in its body. It names records 0001 to 0041.
2. **`CLAUDE.md`.** Built by `scratch/INT2/trim.py` from HEAD's text, the operator proposal's eight blocks and the additions below, so every change can be read in one script. 44,906 to 27,764 characters.
3. **`.claude/settings.json`.** One added line, `"autoCompactWindow": 400000,`, above `"modelSettings"`. `git diff --numstat` says `1 0`, and the file parses.
4. **Shims.** No caller was left. `tools/threat_map.py` and `site/threat_map_model.py` are deleted. They were untracked stand-ins, and git records both old files as renames, so `git rm` did not apply.
5. **Fork manifest.** No edit was needed. All new paths of this wave are covered: `docs/adr/`, `docs/goals.md`, `docs/deploy-examples/`, `tools/requirements.txt`, the new tools and `threat-model/README.md` are platform, `docs/decisions/`, the records under `threat-model/`, `state/threat_model.json` and `config/instance.yaml` are instance. `check` classifies 29,503 paths, `test_fork_sync.py` passes 12 of 12.
6. **Memory.** The directive note is renamed to `operator-directive-2026-12-25-threat-model.md` and carries all orders of the day, the one behind ruling 13 verbatim. `docs/adr/0031` names the new file. Updated: the audit budget (Q), the legacy corpus (H2), the customization note (F), the `MEMORY.md` conventions and index (A2, F).
7. **Backlog.** Two open rows: the priority of IBM Verify Identity Access, and CVE-2026-127506 missing from an Oracle entry's `cves[]`.
8. **`config/branding.yaml`.** Comments only: how an instance takes improvements, and that `github_repo` may be empty.
9. **`tools/test_prompt_commands.py`.** `VERSION_TAG_CEILING` for `CLAUDE.md` is 0. The seven tags the trim left are cut too, words unchanged otherwise.

## `CLAUDE.md`: every rule of HEAD and where it stands now

"Same" means the line is unchanged except for release tags.

| HEAD line | Rule | New place |
|---|---|---|
| 52 | `check_run.py` must exit 0 before a commit | same |
| 54 | Zero warnings, a run never acknowledges its own | same |
| 22 | The coverage index is read through lookups, never whole | command table. **Restored** |
| 32 | A PDF without text means not extractable, not empty | command table, "Read a page" |
| 47 | Never type counts, clocks or the verification block | command table. **Restored** |
| 17 | The full gate before each verifier spawn and before commit | command table. **Restored** |
| 42 | Fold only after the fire's record stands on the survivor | command table. **Restored** |
| 58 | Always commit memory | same |
| 59 | Never push to `main` | same |
| 60 | One entry per finding, changes through the changelog | shorter bullet. **Restored:** the frontmatter moves to the current state, a wrong earlier statement is fixed where it stands |
| 61 | Never finish without a run record and a retrospective | same |
| 62 | Never duplicate covered ground | same, plus "longer after a pause" |
| 63 | Never inflate volume, never hardcode a count | shorter bullet |
| 64 | `actions[]` at the do-now bar | shorter bullet |
| 65 | Never a second entity key | same |
| 66 | Relationships typed and sourced | shorter bullet, vocabulary in `docs/pipeline.md` |
| 67 | Never filter on TLP | same, plus: the threat model page and the fires get everything configured |
| 68 | Exactly one rating | shorter bullet |
| 69 | Never hand-edit an ORG-PROFILE block, compose in the same commit | same |
| 70 | No site-identity literal in `site/build.py` | same |
| 71 | No IOCs | same |
| 72 | Triage-ready and vendor-neutral | shorter bullet, detail in `cti-run.md` Phase 4 |
| 73 | ATT&CK in metadata, never empty, never hand-edit the pin | shorter bullet |
| 74, 75 | CISA and NCSC.ch recipes, extract first, WebFetch, jina last, keys only in the environment | one bullet. **Restored:** all three cases where `WebFetch` is right (the proposal named only cisa.gov) |
| 76 | WebFetch only with the outbound-links template | same |
| 77 | Never cite a homepage, listing or NVD page | same |
| 78 | Never skip the gate | same |
| 79 | No time limits, every run ends, never wait on a stalled agent | same |
| 81 to 83 | Notify only for critical vulnerabilities and a broken pipeline | same |
| 91 | `sonnet` pins, never a dated id, rules for sub-agents live in their definition | same, main models by family with a pointer to the run record |
| 93 | Self-identification, never `general-purpose` | same |
| 97 to 116 | Feature branch, sync, never `git add -A`, retry form, publish check, `gh` | same, plus one sentence on `deployment.confirm` |
| 120 to 122, 124 | Small writes, persist state, never end a turn mid-run, about one source per run | same |
| 123 | Re-read after a compaction | shorter bullet, measured figure |
| 125 | Verifier loop, two CLEAN verdicts, cap 8, residual count | shorter bullet, roles and `fix-check` in `cti-run.md` Phase 5.7 |
| 129 | Prompt versioning | same |
| 133, 135 | Self-evolution, every hard invariant | same. `threat-model/` joins the list of what the routine may modify, by order of the operator. The invariants are byte for byte the same |

**Result:** all 37 rows and all hard invariants kept, seven details that the proposal dropped restored, none lost. New rules: a manifest line for each new top-level path, a new config key ships empty, and read the decision record before you change what it covers.

## Checks

Run after P, S and F were quiet for 60 seconds (15:25Z to 15:30Z):

- `check_run.py --all`: `37 pass · 0 warn · 0 fail · 30 acknowledged`, exit 0. It runs every tool suite and `site/test_build.py`.
- `site/build.py`: exit 0, no warning.
- `compose_prompts.py --write` and `--check` in sync, `state_edit.py check` canonical, `adr.py check` 41 records and 0 problems, `fork_sync.py check` ok, `test_prompt_commands.py` 7 of 7.
- After these runs only one byte count in the CHANGELOG table and this report changed.

## For the commander

- Stage `state/legacy_review.json`, `threat-model/` with its `.gitkeep` files, `config/fork-manifest.yaml`, `docs/adr/` and `docs/deploy-examples/` with the commit.

## Review round 1

**Changes**

- **R2 M3.** `.claude/rules/prompt-editing.md`, `.claude/rules/decision-records.md` and `CLAUDE.md` (a paragraph after "Goals and reasons") say how an agent works where `config/instance.yaml` exists.
- **Different from the order.** The order said a local change to a platform file is named in `own_paths`. The guide and the tool say otherwise: `pull` merges a local edit, and `own_paths` is for a new path or a file replaced for good, because a path there gets no upstream fixes. `fork_sync.py check` fails on unclassified paths and on a pull mixed with own content, and not on a local edit. The new text follows the guide.
- **`CLAUDE.md`.** The conflict sentence names `state/threat_model.json` and the records under `threat-model/`. Size 28,458 bytes (27,895 before this round, 45,150 at HEAD).
- **CHANGELOG 4.158.** 102 lines (97 before). The round 1 changes are in, and the byte table comes from the files (`scratch/INT2/bytes.py`).
- **Decision records**, corrected in place: 0034 (agent text passes the verifier, a wrong answer is replaced or withdrawn, one rejected alternative), 0024 (threat model statements are claims), 0036 (`--adopt`, the refusal, the per-commit check, the fixed list, values that do not arrive empty, the GitHub test), 0038 (a key in a file name, no scan of commits made by hand). 0041 needed no change.
- **Fork manifest.** No edit. `tools/` covers `tools/fixtures/`, `tools/suite_profile.py` and `tools/test_filled_profile.py`.

**Checks**, reader keys blank, after `B1.md` and 90 quiet seconds, with `B1-site-test.patch` applied

| Check | Output |
|---|---|
| `compose_prompts.py --check` | exit 0, all in sync |
| `state_edit.py check` | exit 0, canonical |
| `adr.py check` | `41 records, 0 problems` |
| `fork_sync.py check` | `check: ok (upstream, 29592 paths classified)` |
| `test_prompt_commands.py` | `7/7 passed` |
| `check_run.py --all`, 16:27Z to 16:29Z, link checks on | `summary: 37 pass · 0 warn · 0 fail · 30 acknowledged`, exit 0 |
| `site/build.py` | exit 0, no warning, 1307 entries |

After the gate I changed one half sentence in the CHANGELOG. The site build, `adr.py check` and `test_prompt_commands.py` ran after it. No file under `entries/`, `runs/` or `retros/` changed.

**Open**

- The bodies of `cti-run.md` (§ META, step 2) and `quality-audit.md` (item 7 and "Systemic causes") still order the banner bump and `adr.py new` without the exception for an instance. `CLAUDE.md` and the rule files carry it, and `CLAUDE.md` is in every session. A clause in both prompts would remove the contradiction (owner P).
- For a fork that adopts existing content, the gate limits after a profile change stand in `docs/private-deployment.md` line 74. An incident whose sources support no technique has no clean way yet.
