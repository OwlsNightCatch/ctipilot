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

## Fix round

2026-12-31, on the merged tree (HEAD `602a3817f`, `origin/main` `078f00af8` is in
it). Nothing committed, pushed, stashed or reset.

### A. The merge

- **Version 4.171.** Banner in `prompts/cti-run.md`, `quality-audit.md`,
  `platform-review.md` and `architecture-challenge.md`. `DETECTION_ITEMS_FROM =
  (4, 171)` in `tools/check_run.py`. `TRIAGE_QUESTION_FROM = (4, 170)` is
  untouched. Record 0083, `docs/pipeline.md` (three places) and my tests say
  4.171. `docs/pipeline.md:1485` and `tools/plan_sweep.py` keep main's 4.170.
- **Changelog 4.171.** The body names what each text replaces on the merged
  text, the citation rule, the scan, the license rule, the always-read rule and
  that check 18 is stronger for prose too.
- **Triage rule of 4.170.** It asks its question "about each sign the Detection
  line names", which fits a list. Its gate note reads the label line, so it
  holds for a list as for a paragraph. No text of main changed.
- **Composed files.** `--write` changed nothing, `--check` in sync.

### B. The review

| Item | Done |
|---|---|
| M1 host names | `_CODE_HOST_RE` in `tools/check_run.py`: any labels joined by dots that end in two letters or more, any case, behind a dot, a wildcard or a quote. A dot escaped for a regex is read as a dot. No list of top level domains. A name passes by `_CODE_FILE_ENDINGS` (29 endings, one place, none is a top level domain), as one component of a path (behind one `/` or `\`, never `\\host` or `//host`), as a member of a `$variable`, or as a type name in square brackets. All rows of the review refuse, the 18 endings included |
| M2 addresses | IPv6 full and compressed (own ranges exempt: `::`, `::1`, `fe80::/10`, `fc00::/7`, `2001:db8::/32`), the first three parts of an IPv4 address with its dot, and an IPv4 address with escaped dots. Strict path only |
| Service names | Refused, as decided. One clause in the code rule of Phase 4, one in `check-run-fixes.md`, `docs/customization.md`, and a known limit under "Reopen when" of 0083 |
| M3 citation | Every item with a block needs its own citation, `derived` and `source` alike (`detection-code` FAIL). `_code_claims` reads only `item["sign"]` |
| M4 fenced block | Verifier check 16, the run prompt and the template say the same: only a fenced block is detection code, an inline span that names a command, a path, a field or an event id is prose and legal everywhere. `CLAUDE.md` and `docs/pipeline.md` follow. The `npm ls` span of the template stays: it stands in the Exposure line, whose rule asks how to read the running version, and the rule on installed products is about `commands` blocks |
| S1 license | `unknown`, `none`, `unclear`, `proprietary`, a placeholder and the like are refused: "link the page, do not copy" (`NO_LICENSE` in `tools/word_budget.py`) |
| S2 | Decided as prose. Written down in four places, see above |
| S3 outline | Reads the prompt version of the entry's first fire. An older entry gets no line, or `older item` where a block hangs on it, never `NO CLASS`. `wb.ITEMS_SINCE = (4, 171)`, held in step with the gate's constant by a test. Prompt: "An older entry keeps its Detection part as it is" |
| S4 truth ledger | A `detection-code` claim and every item of a labelled list are always read. On the store: 31 cited claims in 11 entries that could be settled are now read every time. No id moves |
| S5 fields | Every text of the frontmatter is scanned for a fence, `cves[].affected` and `evidence[].quote` included |
| S6 label | `**Detection**:`, `**Detection and hunting:**` and the like FAIL `detection-items` on an entry of the list form |
| S7 verifier | Attacker-chosen names, a payload, a check for an installed product and a product's query language under `commands` are named in check 16, F4 |
| S8 claim id | The code of a block is hashed as it stands. A re-indented rule is a new claim |
| B5 research | Unchanged |

Notes of the review also taken: a `condition` that names no selection, an empty
selection and `timeframe` as the only selection are refused. The key scan fails
closed when `site/build.py` does not load. A fence of four backticks gets a
clear message. "No bound counts code" and the exploit clause stand once in the
run prompt. The message of the word budget says "one telemetry class per item".
The tags of the rule format (`attack.…`) are no host names.

Not taken: a correlation rule of two YAML documents, a `logsource` with only
`definition`, and a `source` rule with its author's `references` stay refused.
A link is an indicator in code, so such a rule is linked and not copied.

### Deviations to confirm

1. The decision said "unless its last label is a known file extension". I added
   three structural positions: a path component, a `$variable` member and a type
   name in square brackets. Without them `\Microsoft.NET\Framework64`,
   `$proc.Name` and `[System.Net.Dns]` fail. A dotted name elsewhere fails
   (`Net.WebClient`, a `jq` path): the message says to match on a part without
   the dot.
2. A script ending that is also a top level domain (`sh`, `py`, `pl`, `so`) is
   not in the list. `/tmp/a.sh` passes as a path, a bare `beacon.py` fails.
3. Check 18 keeps F4 for an indicator in prose, as the brief asked for one
   category. The changelog says what that changes for audits.
4. Two constants for the cut (`check_run.DETECTION_ITEMS_FROM`,
   `word_budget.ITEMS_SINCE`), as `SHORT_ENTRY_FROM` and `SINCE` already are.

### C. Commands on the merged tree

```
python3 tools/test_word_budget.py            16/16 passed
python3 tools/test_check_run.py              126/126 passed
python3 tools/test_claim_ledger.py           71/71 passed
python3 tools/test_entry_record.py           45/45 passed
python3 tools/compose_prompts.py --write     in-sync (all four files)
python3 tools/compose_prompts.py --check     in-sync (all four files)
python3 tools/compose_prompts.py --selftest  selftest: PASS (0 failure(s))
python3 tools/test_prompt_commands.py        8/8 passed
python3 tools/test_fork_sync.py              29/29 passed
python3 tools/adr.py check                   84 records, 0 problems
python3 site/test_build.py                   All tests passed.
python3 tools/check_run.py --all             summary: 38 pass · 1 warn · 0 fail · 16 acknowledged
```

The one warning is not of this stream: `run-record: 2026-12-27T1406Z-audit:
duration_seconds=325656 (~90.5 h) exceeded the 24 h stall threshold`. It came
with main's audit record.

**Proof against main's tools** (`git archive origin/main tools site config
sources entities/registry.yaml` in a mktemp folder, the store of this tree):

- Claims: 1,358 entries, 36,454 claims (id, surface, kind, text, urls, covered),
  sha256 `eaaf02cc…97fc` with both sets of tools, `cmp` identical.
- Words: `parts`, `main_count`, `staged`, `labelled` (main and whole),
  `sentences` and `plain_prose` are equal for all 1,358 entries. `over` differs
  only by the reworded message on 410 entries.
- `entry_record.py outline`: equal for all 1,358 entries but for that message.
  No entry on file gets a `Detection items` line.

### Left

- The site side and D18, as before.
- What no pattern sees stays with the verifier: a name an attacker chose, a
  payload without a link, code in a four-space block or an inline span.
- A two-part address prefix (`'185.220.'`) passes the gate.
- `work/matchable-data-2026-12-28/decisions.md` is modified in the tree and not
  by me.

## Gate and build in step

Decision D32: the gate refuses in detection code everything the site build
stops on. Round of 2026-12-31, on HEAD `5485d2112`. Nothing committed.

### What was chosen for sharing

- **Placeholder patterns: moved.** The three patterns of `self_check` and the
  byte now stand in `site/build_stops.py` (`PLACEHOLDER_BYTE`,
  `CODE_PLACEHOLDER_RE`, `LINK_PLACEHOLDER_RE`, `CODE_PLACEHOLDER_STRICT_RE`).
  `site/build.py` reads them there, four lines changed, behaviour unchanged.
  The gate's copy `_PLACEHOLDER_SHAPES` is gone. The pin moved to
  `site/test_build.py`, letter for letter beside the other patterns, with the
  assertion that the build keeps no copy.
- **Key scan: the function.** The gate already imported `scan_for_secrets`
  from `site/build.py` (`_key_shapes`). It stays, and the test asserts it is
  the same object.
- **The rest:** `_site_stops()` in `tools/check_run.py` imports
  `site/build_stops.py`. No pattern of the build is written in the gate.

### What the gate does now

`_build_stops(text, dash=True)` in `tools/check_run.py` runs the build's
patterns over a text in the three forms the build writes: as it stands,
HTML-escaped, and as a JSON string. `check_detection_code` calls it:

1. On each block, whole: the fence line and the code, before the tags and the
   cited pages of a `sigma` rule are blanked for the host scan.
2. On the body outside its code blocks and on every text of the frontmatter,
   with `dash=False` (the build takes the em dash out of prose and spares it
   in a span).
3. An em dash in an inline span of a labelled line is refused by itself: the
   ticket text of the page carries the labelled lines as they are.

| Stop of the build | Refusal names | Fix it says |
|---|---|---|
| `scan_for_secrets` | a string in the shape of a key, with the build's label | describe the value in words (`<token>`), never a sample |
| `EM_DASH` | an em dash (U+2014) | a hyphen, a comma or a colon |
| `REFRESH_RE` | `http-equiv=refresh` without a quote | quote the value, or say it in the sign |
| `UTM_RE` (a warning in the build) | a tracking parameter `utm_…=` | take the parameter out, or say it in the sign |
| `PLACEHOLDER_BYTE` | a NUL byte | take the byte out |
| `CODE_PLACEHOLDER_STRICT_RE` | the word `CODE` with a number and no letter beside it | match on another part, or say it in the sign |

The site stream's cases, all refused now: the key in a `tags:` line (gap 1,
the scan ran after the tags were blanked), the key followed by a letter
outside ASCII (gap 2, found in the JSON form), the em dash in code, the
unquoted `http-equiv=refresh`, the tracking parameter. A tracking parameter
behind `&` is refused too, which is stricter than the build: the escaped page
hides it there.

One side change: `html` and `htm` joined the file endings of the host scan
(neither is a top level domain). Without it `index.html` in a `commands`
block read as a host name.

### The test that holds both together

`test_the_gate_refuses_in_code_what_the_site_build_stops_on` in
`tools/test_check_run.py`:

- One row per stop. It first asserts that the build's own pattern hits the
  block, then that the gate refuses it with the words and the fix of its row.
- Parity, three assertions. The upper-case names of `site/build_stops.py`
  equal the gate's two tables (`_BUILD_STOPS`, run, and
  `_BUILD_STOPS_NO_STOP`, with the reason). `_build_stops` reads each run
  name from the module. `self_check` and `redirects` of the build hold four
  patterns of their own, none of which reads the text of an entry (the
  analytics tag, the inline script, the data island, `location.replace` in a
  script file): a fifth fails the test with the instruction to put it into
  the module.
- Shown by mutation: a new name in the module fails it, a new `re.compile` in
  `self_check` fails it.
- **Limit:** a stop written into `self_check` as a plain `in text` test, with
  no pattern, is not seen. New key shapes need nothing: the gate calls the
  function.

### Point 4: prose and inline spans

Yes, a new entry could pass the gate and stop the build, and not only through
a span. Rendered with the build's own `render_markdown` and read with its
patterns:

| Text in the body | Build |
|---|---|
| `` `<meta http-equiv=refresh>` `` in a span, and the same words in plain prose | stops (`redirects`) |
| `ERR_CODE12` in a span or in prose | stops (placeholder check) |
| a key-shaped string in a span | stops (key scan) |
| `?utm_source=mail` in a span or in prose | warns |
| an em dash in a span of a labelled line | stops (ticket text) |
| an em dash in a span of the narrative | passes, `<code>` is spared |

Fixed, because it is the same call on more text: items 2 and 3 above. The
label stays `detection-code`, and the message names the text ("the body
outside its code blocks holds …", "summary holds …"). Measured before it went
in: 0 hits over every text of all 1,358 entries.

### Texts

- `prompts/check-run-fixes.md`: words replaced in the `detection-code` row,
  no new row.
- `prompts/CHANGELOG.md`: one sentence in the gate item of "What changed" of
  4.171. Banner untouched (v4.172).
- `docs/pipeline.md`: the `detection-code` sentence of the gate list.
- Not touched: `prompts/cti-run.md`. Its Detection code paragraph does not
  name these stops, the fix table does.

### Files of this round

`site/build_stops.py`, `site/build.py` (four lines in `self_check`),
`site/test_build.py`, `tools/check_run.py`, `tools/test_check_run.py`,
`prompts/check-run-fixes.md`, `prompts/CHANGELOG.md`, `docs/pipeline.md`,
this file.

### Checks

```
python3 tools/test_check_run.py        132/132 passed
python3 site/test_build.py             All tests passed.
python3 tools/test_filled_profile.py   54/54 passed
python3 tools/test_prompt_commands.py  8/8 passed
python3 tools/compose_prompts.py --check   in sync
python3 tools/adr.py check             84 records, 0 problems
python3 tools/check_run.py --all       39 pass · 1 warn · 0 fail · 16 acknowledged
```

The one warning is main's: the audit run `2026-12-27T1406Z`.

**Proof that no entry on file reads differently.** The committed tree
(`git archive HEAD` in a scratch folder, removed afterwards) and this tree,
each with `python3 tools/check_run.py --all --verbose --no-build-tests`: 130
lines each, `cmp` identical. `check_detection_code` alone over all 1,358
entries, with both sets of tools: 0 fails, the same output.

### Left

- The limit of the parity test named above.
- The gate was not run in run scope: it writes `work/<run-id>/gate.log`.
- No full site build with a planted entry was run. The test asserts the
  build's patterns on each block instead.

## The scan sees what the build sees

Review `review.detect-site.md`, finding M2 and the gate side of S2, S5 and S6.
Round of 2026-12-31, on HEAD `2e14f793e`. Nothing committed. `site/build.py`
and every other file of the site implementer are untouched.

### M2: both fixes, and why

The build removes control characters and direction overrides when it loads an
entry (`_strip_controls`) and scans after that. The gate now does both things
the review names:

1. **It scans what the build scans.** `_build_stops` in `tools/check_run.py`
   reads each text twice, as written and as loaded (`_as_loaded`), each in the
   three forms (as it stands, escaped, JSON string). Reason: parity must hold
   for whatever the strip lets through, today and after the site changes the
   strip.
2. **It refuses the character.** `_unseen(text)` FAILs any text of an entry
   that the load changes: a block, the body outside its blocks, every text of
   the frontmatter. Reason: the page would show another text than the one
   written, and the verifier's claim of a block is hashed over the code as
   written. The message names each character by code point and name
   ("U+202E right-to-left override", "U+0007 control character") and says to
   take it out.

All six rows of the review are refused now, each with two findings (the stop
and the character). The test first asserts that the build's own pattern misses
the line as written and hits it after `build._strip_controls`.

**The function is the build's own, no copy.** `_as_loaded` calls
`build._strip_controls` through the import that `_key_shapes` already makes
for `scan_for_secrets`. It fails closed with that import. The test asserts
`cr._BUILD_KEY_SCAN[1] is build._strip_controls`.

This differs from one sentence of the order. `_strip_controls` cannot be
imported without importing all of `site/build.py`, and the order says to scan
with a proven equal in that case. I did not write the equal: the gate imports
all of the build in the same step anyway, for the key scan, so an equal would
save no import and add a second place. If the equal is wanted, it is
`cm.UNSEEN_RE.sub("", <control pattern>.sub("", text))` with one copied
pattern, and one line in the test.

### S6: characters nobody sees, in code

`_unseen(text, code=True)` on each block also refuses every other character
of the classes Cc, Cf, Zl, Zp and Cs, tab and line break excepted: zero width
space, right-to-left mark, soft hyphen, line separator, byte order mark, word
joiner (all six tested). The load keeps these, so only the gate stands before
the page. In prose they stay legal, as `site/content_model.py` says a finding
may need one. Two bodies on file hold one (U+200B, U+2060), no block does.

### S2: the em dash under a label only the site reads

Yes, the gate can see it with the same call. The check of round D32 read
`wb.labelled` of the main analysis. `_ticket_lines(body)` now gives it the
lines of both readers: the gate's, the site's (`reader_view.labelled_runs`,
which imports only `content_model` and `word_budget`), and the takeaway of
every changelog section. All four cases of the review are refused (a label
variant, a second variant, a label inside a paragraph, the takeaway of an
update section when the main analysis has none). The control passes: a span
of the story. 0 hits over the 1,358 entries.

### S5: the parity test

Three ways to drift are seen now:

- a new name in `site/build_stops.py` (as before),
- a new `re.compile` in `self_check` or `redirects` (as before),
- **new:** a new place where `self_check` records something. The test counts
  the `append` and `extend` calls of `self_check` by list (`errors`,
  `warnings`, `emdash_pages`, `utm_pages`, `umami_warnings`). A stop written
  as a plain `in text` test must record somewhere, so it fails the test with
  the instruction what to do.

Still unseen: a new condition joined to an existing place (`or` in an `if`
that is there), and a stop outside `self_check` and `redirects`
(`track_problems`, `_xml_validate`). Only the table closes these.

### Owed to the site side

1. **The table.** `site/build_stops.py` gets one table of the stops, each
   with its name, whether it stops or warns, and the form of text it reads.
   `self_check` runs every check of entry text from that table and from no
   other place. The gate reads the same table, and the parity test then
   compares two tables and drops its counts. Needs a change of
   `site/build.py`.
2. **Two functions to move** into `site/build_stops.py`, so that the gate
   reads them without importing the build: `_strip_controls` with
   `_CONTROL_CHAR_RE`, and `scan_for_secrets` with `_SECRET_PATTERNS` and
   `_SECRET_ANCHORS`. The gate then changes two lines in `_key_shapes`.
3. **The two feed warnings** (`**` left in a feed, an unrendered link) are
   checks of the rendered feed, no pattern on text. The gate does not run
   them: an orphan `**` in a Detection sign passes the gate and gives three
   build warnings (the review's case, not fixed). To close it the site would
   offer the function that renders the feed content of one entry, and both
   patterns in the shared module.
4. **When `self_check` gains or loses a place that records**, the numbers in
   `test_the_scan_sees_what_the_build_sees` are set again. The failure says
   so. They hold for the tree of this round, the site implementer's
   uncommitted `site/build.py` included.
5. **S1** (two readers of labels): the gate now follows
   `reader_view.labelled_runs` for the ticket lines, so a fix there reaches
   the gate without a change.

### Not done here

- S3 and S4 have a gate side the review names (FAIL a block below
  `## Depth`, FAIL a repeated Detection label on an entry with code). Each is
  one small check in `check_detection_code`. The order did not list them, and
  the site side may fix them where they arise.
- The gate reads text and the build reads renderings. A stop that exists only
  after Markdown is rendered (a backslash before the underscore of a key, for
  example) is not seen. Not tested.

### Texts

`prompts/check-run-fixes.md` (words in the `detection-code` row),
`prompts/CHANGELOG.md` (the sentence of 4.171 extended, 4.171 is not on
main), `docs/pipeline.md` (one hunk at the `detection-code` sentence, far
from the site implementer's two hunks in that file).

### Files of this round

`tools/check_run.py`, `tools/test_check_run.py`, `prompts/check-run-fixes.md`,
`prompts/CHANGELOG.md`, `docs/pipeline.md` (one hunk), this file.

### Checks

```
python3 tools/test_check_run.py        134/134 passed
python3 tools/test_prompt_commands.py  8/8 passed
python3 tools/check_run.py --all       40 pass · 1 warn · 0 fail · 16 acknowledged
```

The one warning is main's: the audit run `2026-12-27T1406Z`. The full gate ran
the site tests and the tool tests inside it, with the site implementer's
uncommitted files: no failure.

**Proof that no entry on file reads differently.** `git archive HEAD` in a
scratch folder (removed afterwards) against this tree, each with
`python3 tools/check_run.py --all --verbose --no-build-tests`: 131 lines each,
`cmp` identical. Measured before the change: no text of the 1,358 entries is
changed by `build._strip_controls`, and no entry holds an em dash in a span
of a line that either reader takes as labelled.

## Last gaps

After the site side's fix round (`done.detect-site.md`, "Owed to the gate").
Round of 2026-12-31, on HEAD `e074f1b88`. Nothing committed. No file under
`site/` touched.

### 1. A repeated Detection label FAILs on a new entry

`_detection_form_defects` in `tools/check_run.py` (label `detection-items`,
run scope, only entries whose first fire read the list form) counts the
Detection parts of the main analysis with both readers of labels: the gate's
(`wb.labelled`) and the site's (`reader_view.labelled_runs`, which also takes
bold words that open with Detection or Hunting). More than one FAILs: "the
main analysis has 2 Detection parts … merge them into one. One label, at most
one sentence of lead-in, and one list that holds every item". The warning
`labelled-lines … repeated` stays as it was, for every label and every entry.

Entries on file: **two** have two Detection parts, both only by the site's
reader (`2026-05-28/nx-console-tanstack-…`, fire on v2.60, and
`2026-09-17/mandiant-ai-risk-resilience-report-…`, fire on v4.10). Neither is
held to the form, in its own fire or when a fire of today updates it: 0 FAIL
both ways. No entry on file is held to the list form yet (0 of 1,358).

### 2. The feed warnings

`_feed_warnings(entry)` calls the build's own `build.entry_feed_warnings`.
`check_detection_code(…, feeds=True)` asks it for the entries of a run (new
and updated). What warns in the build FAILs under `detection-code`:

- `feed-emphasis`: "two asterisks that reach the feeds as written": close the
  pair inside one paragraph, write a glob or a power in an inline code span,
  keep `title` free of emphasis.
- `feed-link`: "a Markdown link that reaches the feeds as written": one line,
  no space in the address, none in `title`, `headline`, `summary` or the
  summary of a changelog record.

It needs all of `site/build.py` (the function renders feed items). The key
scan no longer imports the build, so this is the gate's one import of it.
**Cost on `--fast`:** 0.81 s for the 15 entries of the newest run against
0.02 s without, that is about 0.7 s once for the import and 3 ms an entry.
`--all` does not ask it (5 s more for the store, and all 1,358 entries return
nothing, measured). A build that does not load, or cannot render the entry,
clears nothing and says so.

### 3. The parity test reads the table

`_BUILD_STOPS` in the gate is keyed by the row names of `build_stops.table()`
and holds only words and fix. `_build_stops` asks `row.hits` of every row
that reads a written file, in the forms the build writes, and holds no
pattern of its own (the test asserts that its source names no `re.`).
`test_the_gate_refuses_in_code_what_the_site_build_stops_on` walks the table:
each of the seven rows has a case, the row's own test hits the case, and the
gate refuses it with the words and the fix. A row without a case, without
words, or with a form of text the gate does not know fails the test with the
instruction. `_BUILD_STOPS_NO_STOP` and the pin on upper-case names are gone.

**A correction of round D32.** I wrote there that `EXIT_CODE1` and
`ERR_CODE12` stop the build. They do not: the build's check has two steps,
and the loose pattern does not open on a word with an underscore before
`CODE`. The gate was stricter than the build. It now asks the row, so
`test $EXIT_CODE1 -eq 0` passes and `echo $CODE1` is refused, as in the build.

### 4. Texts

- `prompts/check-run-fixes.md`: words in the rows `detection-items` and
  `detection-code`, no new row.
- `prompts/CHANGELOG.md`: one sentence in the gate item of 4.171. Banner
  untouched (v4.173).
- `docs/pipeline.md`: the two sentences on `detection-items` and
  `detection-code`.

**Found on the way:** the build renders the prompt files as pages, so an
example `CODE` with a number in the fix table stopped the build ("markdown
placeholder leak in about/prompts/check-run-fixes"). My first wording had
one. It is out. The gate reads entries, not prompts, so only
`site/test_build.py` catches this.

### Checks

```
python3 tools/test_check_run.py        134/134 passed
python3 tools/test_prompt_commands.py  8/8 passed
python3 tools/check_run.py --all       39 pass · 1 warn · 1 fail · 16 acknowledged
```

- The warning is main's: the audit run `2026-12-27T1406Z`.
- **The failure is not of this stream:** `test-build`, one case of
  `site/test_build.py`, "a default that is none of the three words, and an
  address behind a claim that is no http or https address, are refused"
  (`$.default` against `$` in a schema finding). It reads `site/schemas/`,
  which the other implementer edits now.

**Proof that no entry on file reads differently.** `git archive HEAD` in a
scratch folder (removed afterwards) against this tree, each with
`python3 tools/check_run.py --all --verbose --no-build-tests`: 131 lines each,
`cmp` identical, exit 0. With the feed rows asked of all 1,358 entries: 0 FAIL.

### Left

- The gate was not run in run scope (it writes `work/<run-id>/gate.log`).
  The run scope calls are covered by the tests and by the timing above.
- The feed check renders an entry alone. A warning that only two entries of
  one day cause together would not be seen. No such case is known.
