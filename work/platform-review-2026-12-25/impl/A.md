# Set A: scope exclusions and attack surface

## What shipped

| Finding | Files and functions | Tests |
|---|---|---|
| L9 F1, F6 schema and validation | `config/org-profile.yaml` (`scope_exclusions: []`, commented generic example). `tools/compose_prompts.py`: `validate_scope_exclusions`, `scope_conflicts`, `term_hit`, `profile_warnings`, `load_warnings` | `compose_prompts.py --selftest` section 4c |
| L9 F3 matching, F4 replay | new `tools/scope_rules.py` (`load_rules`, `match`, `mark`, `load_attack_surface`, `replay`, commands `check`, `match`, `replay`) | new `tools/test_scope_rules.py`, 9 tests |
| L9 F7 rendered text | `compose_prompts.py`: `_render_scope` in `org-data` and `research-org`, one paragraph in `verify-context`, `SCOPE_SAFEGUARDS` | selftest: a rule changes these three blocks only |
| L10 section 2 `attack_surface` | `config/org-profile.yaml` (empty block, example). `compose_prompts.py`: `validate_attack_surface`, `load_product_classes`, `_render_surface`, derived watchlist in `validate_profile` | selftest: derived watchlist, both forms filled, unknown class, review date, private markers |
| L9 F5 `check` mark | `tools/coverage_lookup.py`: `scope_rules_for`, `scope_line`, `cmd_check` | `test_a_scope_rule_marks_a_name_and_never_hides_the_record` |
| L9 F9, F10 docs | `docs/customization.md`, recipe "Say what you run and what you do not run" | both YAML examples parsed with the real validators |

## Choices inside the brief

- "Every affected product is excluded" counts over all active rules together. If one is `brief`, `brief` wins over `drop`.
- `match(..., exploited=True)` with an unknown severity returns None. Unknown counts as high.
- A conflict is a rule term that occurs in a watched product, its vendor or a supplier, or that contains its name. "Windows Server 2012" therefore conflicts with "Windows Server" in use.
- The two new blocks also warn on unknown keys inside a row. The attack surface warns when `reviewed` is over 180 days old.
- Warnings print on stderr in every mode of `compose_prompts.py`, exit code unchanged. `check_run.py` reads only stdout of `--dump`, so its gate does not show them.
- `load_attack_surface` also returns the rows of a filled old watchlist, with an empty class.
- While `publish` is false and the surface has rows, the `org-data` block wraps its tables in `<!-- ATTACK-SURFACE:PRIVATE:BEGIN -->` and `<!-- ATTACK-SURFACE:PRIVATE:END -->`, because the site renders `prompts/cti-run.md` under `/about/`. **The site does not strip them yet, see below.**
- No rule applies to a `critical` finding, exploited or not (commander decision, see the last section).

## Measured

`python3 tools/scope_rules.py replay --since 2026-12-11 --rules-file work/platform-review-2026-12-25/scratch/A/six-rules.yaml`, 3.6 seconds. The file carries the six technology rules of `scratch/L9/replay.py` (set B), because `scratch/L9/sample.yaml` holds only one.

| | L9 | This tool |
|---|---|---|
| Findings items matched | 24 of 435 | 24 of 435 (5.5%) |
| New entries removed | 8 of 76 | 8 of 76 (10.5%) |
| Verifier claim checks | 590 of 11,168 | 590 of 11,168 (5.3%) |
| Kept, critical, or high and exploited | 3 entries, 212 checks | 3 entries, 212 checks |
| Kept, another product not excluded | 2 entries, 159 checks | 2 entries, 159 checks |

- The replay shares L9's limits: the rules were written after seeing the window, and entry facts are today's.
- Four of the 24 matched items belong to an entry that is critical, or high and exploited (CAREL twice, Danfoss, Mirth Connect), so no rule applies to them. The supply-chain and actor safeguards are not simulated.
- Empty default: every rendered block is byte-identical to the output of HEAD's composer on HEAD's config.
- Six rules add 2,191 characters to `org-data` and to `research-org`, and 763 to `verify-context` (L9 estimated 1,850 without the column of match terms).
- With the empty default, `coverage_lookup.py check` prints the same bytes as HEAD on a three-item sample. With the six rules, 31 of 806 claimed-story rows in the window hold a field the rules match.

## Tests

`compose_prompts.py --selftest` PASS, `test_scope_rules.py` 9/9, `test_coverage_lookup.py` 23/23, `test_merge_state.py` 2/2, `test_prompt_commands.py` 5/5, `compose_prompts.py --check` in sync.

## For the prompts

- `python3 tools/scope_rules.py check`: first line `scope rules: N active, N expired, 0 conflicts`, one line per rule (`ACTIVE` or `EXPIRED`), one `attack surface:` line, `WARNING:` lines. Exit 2 with `scope_rules: INVALID: …` on an invalid profile.
- `python3 tools/scope_rules.py match "<product>" ["<product>" …] [--exploited] [--severity critical|high|notable|routine]`: all affected products of one finding. Prints `SCOPE <rule-id>: …` or `NO RULE (<why>)`.
- `python3 tools/scope_rules.py replay --since YYYY-MM-DD [--until YYYY-MM-DD] [--rules-file F]`: read-only.
- `coverage_lookup.py check` prints `  SCOPE <rule-id>: …` after the records of a name that an active rule covers.
- Drop line: `borderline-drop: <title> — scope:<rule-id>, <what you checked for exploitation>. Reopen on exploitation, or when a product in use is affected.`
- The composed blocks carry the policy once a rule exists. The static prompt text needs no copy of it.
- CLAUDE.md command table: one row for `tools/scope_rules.py` with its tests.

## Needed in other sets' files

1. `site/build.py`, the second `for p in prompt_files:` loop (`md_text=_read_text_capped(p, MAX_BRIEF_BYTES)`): remove everything from `<!-- ATTACK-SURFACE:PRIVATE:BEGIN -->` through `<!-- ATTACK-SURFACE:PRIVATE:END -->`. Without it `publish: false` does not hold for that page. Constants: `SURFACE_PRIVATE_BEGIN` and `SURFACE_PRIVATE_END` in `tools/compose_prompts.py`. Add a test in `site/test_build.py`. No effect on the shipped empty profile.
2. `tools/run_summary.py --brief`: print `scope rules: N active, N due within 30 days, N expired (inactive)` when rules exist (L9 F8). A fire sees no expiry otherwise.
3. `prompts/quality-audit.md`: L9 F8's Phase 3 sampling item for `scope:` drops.
4. `docs/architecture.md`, the organization profile section: name both blocks and `tools/scope_rules.py`.

## Change after the first report: the severity safeguard

Commander decision: a rule never applies to a `critical` finding, exploited or not, and never to a `high` finding whose exploitation is confirmed or suspected.

- `tools/scope_rules.py`: new `guarded(exploited, severity)`, used by `match` and `replay`. An exploited finding of unknown severity still returns None. `mark` and the command output say the same.
- `tools/compose_prompts.py`: `SCOPE_SAFEGUARDS[0]` and the `verify-context` sentence. The config comment and `docs/customization.md` match.
- `tools/test_scope_rules.py`: an unexploited critical in `match` and in the replay fixture. 9/9 pass. Selftest PASS, `test_coverage_lookup.py` 23/23, `--check` in sync.
- Replay with the six rules: no number moves (24 of 435 items, 8 of 76 entries, 590 of 11,168 claims, 3 entries kept by the safeguard). No matched entry in the window is an unexploited critical.

Two other files still state the old wording:

5. `tools/plan_sweep.py`, `SCOPE_NOTE`: "never to something exploited at high or critical severity" becomes "never to a critical finding, or a high one exploited or suspected exploited". Its marks carry no severity, so an unexploited critical title is still marked, as a question.
6. `tools/check_run.py`, `check_drop_reasons` and `_exploited_and_severe`: the WARN sees only exploited CVEs. An unexploited critical dropped under a rule passes unseen.
