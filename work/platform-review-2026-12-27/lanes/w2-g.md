# Lane w2-g: the gate and the content model for Wave 2

Done on 2026-12-27. Skill used: `engineering:testing-strategy`. No test failed in a way that called for `engineering:debug`.

## What changed

| File | Change |
|---|---|
| `site/content_model.py` | `outage` in `KINDS` and in `KIND_DAILY_SECTION` (`active-threats`). `withdrawn` in `CHANGE_KINDS`, after `fix`. `entry_technique_ids` returns nothing for an `outage`, so an id in its text never reaches the ATT&CK pages |
| `tools/check_run.py` | New check `outage-form` (`check_outage_form`), in run scope and in `--all`. `check_attack_mapping` no longer tells an outage to mirror ids into `techniques[]`. `check_change_lines` passes `aged_updates=` to `entry_record.record_problems`, true from `FEED_AGE_FROM = (4, 165)` on |
| `tools/test_check_run.py` | Four tests: the outage form, incident and outage apart, the kind in the model, the age rule on ten cases (version 4.164 and 4.165, exactly 30 days and one second more) |

`ATTACK_REQUIRED_KINDS`, `ATTACK_EXPECTED_KINDS`, `_constituency_incident` and `campaign-cves` already leave an outage out. Tests hold it for the two sets and for `campaign-cves`.

## Messages a fire or an audit will see

| Check | Level | When | Text |
|---|---|---|---|
| `outage-form` | FAIL | A technique in `techniques[]`, or an `actor:`, `campaign:`, `malware:` or `tool:` key | "<id>: an outage carries <what>, and an outage has no attacker: when a cited source states an attack, set `kind: incident` and map what it states. Otherwise take these out of techniques[] and entities[]. While an attack is only suspected, the entry stays an outage, and its text names who suspects it and as of when" |
| `outage-form` | WARN | An ATT&CK id of the pinned dataset in the main analysis | "<id>: the text of an outage names <ids>: take the ATT&CK id out" |
| `outage-form` | PASS | At least one outage in scope, none with a defect. No line when there is no outage | "<n> outage(s), none with a technique or an attacker" |
| `attack-mapping` | FAIL | `incident`, `threat` or `vulnerability` without techniques | Unchanged |
| `change-line` | FAIL | From v4.165: an `update` with a line of another kind on an entry older than 30 days | "<id>: the entry was first published <time>, more than 30 days before this update (<time>): an entry that old returns to the feed only when newly exploited (`exploited`), raised in priority (`priority`) or when its fix was withdrawn or reissued (`withdrawn`). [This record's diff supports <kinds>.] Otherwise leave the change line out (`amend --change-kind none` removes one): the record is still written, quietly, and shows on the entry and on the changes page" |
| `change-line` | FAIL | Newly exploited or raised, without a line, at any age | "<id>: the record moves <kinds> and carries no change line: ..." (unchanged) |
| `change-line` | NOTE | From v4.165: a named fix moved on an entry older than 30 days and the update is quiet | "<id>: `fixed` of a CVE that had a fix has changed and the update is quiet: was a fix withdrawn or reissued, ..." |

The `change-line` texts live in `tools/entry_record.py` (w2-t). The gate prints what that module returns.

## Proof

- `python3 tools/test_check_run.py`: 102/102 passed (98 before).
- `python3 tools/test_entry_record.py`: 43/43 passed. `python3 site/test_build.py`: "All tests passed." Both ran on the shared tree with the other builders' work in it.
- `python3 tools/check_run.py --all --fast`: `summary: 35 pass · 2 warn · 0 fail · 30 acknowledged`. The two warnings are the skipped build and tool tests that `--fast` implies. Nothing in the store is new. I took no `--all` baseline before my edits.
- Whole gate on a real entry, in a temporary copy of the store: the konfipay incident of 2026-12-27 turned into an outage with `techniques: []`. The verbose output of the run gate differs from the unchanged copy in three lines: the count of mapped entries, the new PASS `outage-form` and the summary. Both copies carry one FAIL, `retro`, because I did not copy `retros/`. With `T1498` added, the run gate and `--all` both FAIL `outage-form`.

## Differences from the design

- The design also asks for a FAIL on an outage with priority `critical` and a WARN above 120 words. The contract names neither, so I built neither. `word-budget` already bounds the main analysis (routine 100, notable 220). If the commander wants the `critical` FAIL, it is one condition in `check_outage_form`.
- The WARN on an id in the text and the empty result of `entry_technique_ids` are additions. Without the second, one id in the text would have put an outage on an ATT&CK page.

## For the prompt writer

- `prompts/check-run-fixes.md`: a new row `outage-form`, and the age rule in the row `change-line`.
- `docs/pipeline.md`: the kind, `withdrawn`, the check `outage-form` in the gate list, the age rule in the `change-line` text (near line 1797).
- `tools/revision_watch.py` gives an `incident` extra follow-up (victim names, the home region). An outage gets none. That fits the design, and a prompt should not promise it.

Confidence: high.

## Follow-up: no silent trim from v4.165 (D4)

`changelog-fields` lets an internal `improvement` shorten a published analysis only for runs up to v4.164 (`NO_TRIM_FROM = (4, 165)`). From v4.165 on it FAILs when more than 12 words changed: "<id>: the analysis changed by <n> words but this fire's only record is `internal: true` — a reader-facing change needs a non-internal record and its section (internal records may only re-point a citation or re-word a few words). No published entry is shortened for its length: put back what was cut only for that". Older runs see the earlier text. The test covers v4.164 (accepted) and v4.165 (refused).

## Follow-up: the word budget never orders a cut in published text (D4, record 0066)

On an entry an earlier fire published, `word-budget` reports only what this fire's record made longer, measured against the commits the fire started from. The record's own section and the entries of the fire under check are judged as before. A replaced text that is no longer than the one it replaces has not grown.

- WARN: "<id>: <part> is <n> words (bound <b>), <m> before this fire. Shorten what this record added, or state it in the record's own section. Never cut the published text"
- A new long sentence or citation label is named with "new text:" in front, and the published ones beside it are not named.
- The same text is a NOTE, with "A note, no warning." before "Shorten", inside the margin and where a published part, action or sentence grew by at most 12 words (`SMALL_CHANGE_WORDS`, which `changelog-fields` uses too).
- An over-long citation label is compared by its own words, so a new one is named also where it replaces a short one.
