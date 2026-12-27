# Lane w2-t: tools and config for Wave 2

Read `work/platform-review-2026-12-27/spawn.common.md`, then `work/platform-review-2026-12-27/contracts-w2.md` (whole), then `work/platform-review-2026-12-27/lanes/w2-design.md` sections B1 to B4 and B6, then `work/platform-review-2026-12-27/review/pipeline.md` sections "T4", "D3", "D5", "D6" and "D8" (lines 67 to 87, 127 to 133, 161 to 194, 208 to 216).

**Goal.** Build the tool side of Wave 2. Operator decisions D4 to D8 in `decisions.md`, defaults Q4, Q5, Q6.

1. **2.3 the feed rule** in `tools/entry_record.py`: the change kind `withdrawn` and the age rule of the contract. Test with the replay numbers of the contract (19 of 51, Forminator and Elementor Pro return). The replay reads past records and writes none.
2. **2.5 notifications paused**: the key `deployment.notify` and the behaviour of `publish_run.py live` and `notified` as the contract says. After you edit `config/org-profile.yaml`, run `python3 tools/compose_prompts.py --write` and `--check`, and list the composed files in your return. Ship the key empty.
3. **2.4** the new `tools/fire_changes.py` with `tools/test_fire_changes.py`. Prove it on this repository: how many fire commits since 2026-12-20 touched those paths, and name three.
4. **2.7** the new `tools/reader_issues.py` with its test (the test uses a canned API answer, no network). Then try it once live against the public API. If the sandbox blocks `api.github.com`, say so: the commander runs it elsewhere. This is also the proof that a routine can read issues without `gh`.
5. **2.2** remove the trim queue (`run_summary.py --over-budget-since`) as the contract says.
6. **2.8** `legacy_review.py --unaudited --stats` and 30 as the audit's number.

Each new tool gets `--help` text, and each command a fire or an audit will call is listed in your return in the exact form the prompts should quote (`tools/test_prompt_commands.py` parses every command the prompts quote).

**Scope.** As the contract's table says for w2-t. Not `tools/check_run.py`, not `site/`, not the prompt bodies (only the composed `ORG-PROFILE` blocks through the compose tool).

**Skills.** `engineering:testing-strategy` before you write tests. `engineering:debug` on a failing test.

**Output.** `lanes/w2-t.md`, return as the common brief says (up to 35 lines for this lane).
