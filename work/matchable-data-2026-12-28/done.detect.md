# Done: stream `detect` (Part 5, prompt and gate side)

2026-12-31. Branch `claude/steady-heron-r7m2`, nothing committed, nothing pushed.
All eight build points of `spawn.detect.md` are built. The required commands pass,
except where a file of the other stream fails (named below).

## Files changed

| File | What |
|---|---|
| `tools/word_budget.py` | `fences()`, `strip_code()`, `paragraphs()`, `telemetry_classes()`, `detection_items()`, `detection_defects()`. `plain_prose`, `sentences`, `labelled`, `staged`, `over` read without code |
| `tools/test_word_budget.py` | five tests, one over the whole store |
| `site/taxonomy.yaml` | key `telemetry_classes`, twelve values |
| `tools/check_run.py` | `DETECTION_ITEMS_FROM = (4, 170)`, `check_detection_code`, `sigma_defects`, strict `_scan_iocs(strict=True)`, `detection-items` inside `check_labelled_lines`, calls in run scope and `--all` |
| `tools/test_check_run.py` | six tests |
| `tools/claim_ledger.py`, `tools/test_claim_ledger.py` | claim kind `detection-code`, one per block |
| `tools/entry_record.py`, `tools/test_entry_record.py` | `outline` prints the items, counts no code |
| `tools/compose_prompts.py` | key `detection`: `validate_detection`, `_render_detection`, selftest cases, the research mission line |
| `config/org-profile.yaml` | `detection:` shipped empty, with a commented example |
| `tools/fixtures/filled-profile.yaml` | the filled case, invented names |
| `prompts/cti-run.md`, `prompts/quality-audit.md`, `prompts/platform-review.md` | banner v4.170, the texts below |
| `prompts/entry-template.md`, `prompts/rule-admitted.md`, `prompts/computed-advisory.md`, `prompts/check-run-fixes.md` | the texts below |
| `prompts/CHANGELOG.md` | entry 4.170 |
| `.claude/agents/cti-research.md`, `.claude/agents/cti-verification.md` | the texts below, composed block regenerated |
| `CLAUDE.md`, `README.md`, `docs/goals.md`, `docs/pipeline.md`, `docs/customization.md` | the texts below, § Detection code, § Say how you detect |
| `docs/adr/0083-…md` | filled, accepted, dated 2026-12-28 |
| `docs/adr/0008-…md` | status line only: `accepted, amended by 0083` |
| `docs/adr/README.md` | by `python3 tools/adr.py index` |
| `.claude/memory/triage-ready-entries.md`, `.claude/memory/MEMORY.md` | one footnote, one index line |

Not touched: every file under `entries/`, `runs/`, `retros/`, `state/`, `site/*.py`,
`tools/vuln*.py`, `tools/merge_state.py`, `tools/publish_run.py`, record 0082,
`.claude/settings.json`, `.claude/hooks/`. No new top-level path.

## The 16 texts of `report.gap-prompts.md` § 4a

| # | Where | Old | New |
|---|---|---|---|
| 1 | `CLAUDE.md`, hard rule on IOCs | "… no YARA/Sigma/Suricata. Entries are *knowledge* …" | "… and no signature that matches one, in prose or in code. Entries are *knowledge* … Detection code (`sigma`, the `commands` of a manual check, another format only where `detection.formats` of the profile names it) stands only in a fenced block under an item of the `**Detection:**` list, says on its fence line whether it is `derived` or taken from a `source` with its license, and never holds exploit code, a payload or proof of concept steps (0083)." |
| 2 | `CLAUDE.md`, triage-ready rule | "… by telemetry class, never rule code, with official product names …" | "… by telemetry class, with official product names in `affected_products[]`. A new entry writes `**Detection:**` as a list of `- <Class>: <sign>` items, the class from `telemetry_classes` in `site/taxonomy.yaml`, and every part of an entry but the code under such an item is prose." |
| 3 | `prompts/cti-run.md:22` | "**No operational attack details, no IOCs, no rule code.**" | "**No operational attack details and no IOCs, in prose or in code.**" |
| 4 | `prompts/cti-run.md` PD-3 | "**No IOCs.** … no YARA/Sigma/Suricata." | "**No IOCs, in prose or in code.** … and no signature that matches one (file, memory and network signatures do, so they stay out)." The directive ends: "Code that detects the behaviour stands in one place, under an item of the `**Detection:**` list (Phase 4 § The actionability contract), and holds no exploit code, payload or proof of concept steps." |
| 5 | `prompts/cti-run.md:490` | "(event ids, log sources, never rule code)" | "(event ids, log sources: code stands under a Detection item, never here)" |
| 6 | `prompts/cti-run.md`, the Detection rule | "the telemetry class first, a platform anchor as example, and the sign to look for there, with the period to search …" | "the label, at most one sentence of lead-in (the period to search …), then one list below it. Each item is `- <Class>: <sign>` with its citation. The class is a value of `telemetry_classes` in `site/taxonomy.yaml` …". One new paragraph "**Detection code** …" follows the list (place, fence line, formats, default, what no block holds). Budget table: "110, written as a list above 40" became "110, always a list, with two items or more above 40. Code is not counted" |
| 7 | `prompts/cti-run.md`, § Triage-ready | "… as examples, never rule code or query syntax." | "… as examples. Rule and query code stands only under a Detection item (§ The actionability contract)." |
| 8 | `prompts/cti-run.md`, hard invariant 4 | "No IOCs (hashes, … service names, rule code)." | "No IOCs (hashes, … service names), in prose and in detection code alike." |
| 9 | `tools/compose_prompts.py` | "no IOCs, no rule code, no operational attack details, no vanity metrics" | "no IOCs, no operational attack details, no vanity metrics" |
| 10 | `.claude/agents/cti-research.md:15` | composed copy of 9 | composed copy of 9 (`--check` in sync) |
| 11 | `.claude/agents/cti-research.md:309` | "… attacker domains and URL paths, YARA/Sigma/Suricata," | "… attacker domains and URL paths, rules that match them," |
| 12 | `.claude/agents/cti-research.md:409` | "Behavior, never IOCs or rule code." | "Behavior, never IOCs. Where a cited page publishes a detection rule or query for the behavior, say so in a `kind: detection` row with its format and the license the page states (or that it states none), and paste no code: the composer decides what the entry carries." |
| 13 | `.claude/agents/cti-verification.md`, check 18 | "Zero IOCs (hashes, … service names, rule code: a legitimate system binary …)" | "Zero IOCs, in prose and in detection code alike (hashes, … service names: a legitimate system binary …)" and "An indicator is F4 and blocks, in a sentence and in a code block alike. Each of the others is F11 at least." Check 16 gained the part "Detection code" (one claim per block, every field, value and condition from the cited page, F3 or F4) |
| 14 | `docs/goals.md:30` | "**Detection rules.** Entries describe behaviour. The reader's team writes the rule for its own tools." | "**A tested rule set.** Entries describe behaviour. A Detection item may carry a rule or the commands of a manual check where its sources support one, checked for structure and never run on live data (0083). Tuning and running it stay with the reader's team." |
| 15 | `docs/pipeline.md:251` | "No IOCs, no rule code, no vanity metrics, English only." | "No IOCs, no vanity metrics, English only." plus the list form and a pointer to the new § Detection code |
| 16 | `prompts/entry-template.md` | the Detection paragraph of the worked fragment | a list of two items, the first with a `sigma derived` block. The note below and the skeleton's body note name the form |

Beside the 16: `rule-admitted.md` item 4 and `computed-advisory.md` item 6 (one
sentence each), `check-run-fixes.md` (rows `detection-items`, `detection-code`, a
clause on `ioc-scan`), `quality-audit.md` (an older Detection paragraph is never
rewritten for the form alone), `README.md`, `docs/pipeline.md` (budget row, gate
list, the two checks). A search for "rule code", "YARA", "Suricata" and "query
syntax" over `CLAUDE.md`, `README.md`, `prompts/` (history excepted), `.claude/`,
`docs/`, `config/` and the composer finds nothing left.

## Decisions and where each stands

- **D11** version cut: `DETECTION_ITEMS_FROM = (4, 170)` in `tools/check_run.py`,
  read through `_short_entry_ids(…, since=…)` from the entry's first fire. An
  entry without a run record counts as old. Shape checks run wherever a fence is.
- **D13** list form: `prompts/cti-run.md` Phase 4, `telemetry_classes` in
  `site/taxonomy.yaml`, `detection_items()`, gate label `detection-items`.
- **D14** place and fence line: `detection_defects()` in `tools/word_budget.py`,
  FAILed by `check_detection_code` (`detection-code`).
- **D15** formats: `SHIPPED_CODE_FORMATS = ("sigma", "commands")`, plus
  `detection.formats` of the profile. The rule on `commands` is prompt text.
- **D16** "checked" is not stored: `sigma_defects()` FAILs the gate. No field.
- **D17** indicator in code: strict scan in `_code_indicators`, claim kind
  `detection-code` in `tools/claim_ledger.py`, verifier checks 16 and 18 (F4).
- **D18** export: not built here, it belongs to the next stream.

## Last lines of each command

```
python3 tools/test_word_budget.py      16/16 passed
python3 tools/test_check_run.py        122/122 passed
python3 tools/test_claim_ledger.py     70/70 passed
python3 tools/test_entry_record.py     44/44 passed
python3 tools/compose_prompts.py --check     in-sync (all four files)
python3 tools/compose_prompts.py --selftest  selftest: PASS (0 failure(s))
python3 tools/test_prompt_commands.py  8/8 passed
python3 tools/test_fork_sync.py        29/29 passed
python3 tools/adr.py check             0082-…md: template text is still in it · 83 records, 1 problems
python3 site/test_build.py             All tests passed.
python3 tools/check_run.py --all       summary: 35 pass · 0 warn · 3 fail · 16 acknowledged
```

The three failures of `--all` are tool tests and none is in a file of this stream:

- `test_adr.py` `test_the_real_directory_is_clean`: record 0082 is still the template.
- `test_vuln_feeds.py`: three tests (`euvd`, `github`, `msrc`) fail on rows of the
  other stream's work in progress.
- `test_filled_profile.py` 52/54: it reruns the two suites above.

The store itself: 0 warn, 0 fail.

**Claim ids did not move.** `entry_claims` over all entries with the tools of HEAD
and with the changed tools: 1355 entries, 36106 claims, the same sha256
(`4ddf272a…848d`), `cmp` identical. Repeated on the final tree.
The store test of `test_word_budget.py` reads all 1355 entries with the old and
the new `plain_prose` and `labelled`: no difference. No entry holds a fence.

## What the next stream needs from the parser

```python
import word_budget as wb          # tools/ on sys.path, no gate import
wb.detection_items(main: str) -> list[dict]     # main = body above the first "## " section
wb.detection_defects(main: str) -> list[str]    # shape defects, as fix messages
wb.strip_code(text: str) -> str                 # the text without fenced blocks
wb.telemetry_classes() -> frozenset[str]        # the slugs of site/taxonomy.yaml, cached
```

Example, the worked fragment of `prompts/entry-template.md`:

```python
[{"class": "process-creation",
  "sign": "`osascript` or `powershell.exe -enc` started under `node` or `npm` (Sysmon EID 1, auditd `execve`) ([Vendor, YYYY-MM-DD](url)).",
  "code": {"format": "sigma", "origin": "derived", "license": None,
           "text": "title: Interpreter started by a package install\nstatus: experimental\n…"}},
 {"class": "network-telemetry",
  "sign": "DNS-over-HTTPS to a resolver that is not the corporate one.",
  "code": None}]
```

`class` is the taxonomy slug, or `None` when the item opens with no known class
(an older list). `sign` is Markdown on one line, with its citation. `code.text`
is dedented by the fence's indent. An older Detection paragraph gives `[]`.

## Not done, not proven

- **The site.** How the renderer shows a fence indented into a list item, and the
  words "structure checked, not tested on live data", are the next stream's.
  `site/test_build.py` passes, and no entry has a block yet.
- **D18**, `detection_items[]` in `data/hunts.json`.
- **No fire has written the form.** The prompt text is checked by tests on the
  worked fragment only (parser, gate, word count 117 of 220).
- **The sigma check is structural**: one mapping, `title`, `logsource`,
  `detection`, a `condition` over defined selections, no aggregation. No status,
  level or field name is checked, and nothing runs a rule.
- **The must-rule runs in run scope only**, not on `--all`.

## Design choices to confirm

1. Host names are refused in code outright, a legitimate service host too. Such a
   sign stays prose.
2. A `derived` block needs no citation on its own item. The ledger then binds it
   to the next citation of the list. A `source` block without one FAILs.
3. A lead-in above one sentence is a FAIL, not a warning.
4. The record's date is 2026-12-28, the day of the decision. Its reopen measure
   ("more than one of ten entries with code") is marked as proposed, no number
   is on record.
5. `prompts/platform-review.md` got the banner v4.170 without another edit, as in
   4.168.
6. The research worker names a published rule's format and license and pastes no
   code. The composer reads the page itself.
