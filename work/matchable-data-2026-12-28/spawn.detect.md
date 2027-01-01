# Brief: stream `detect`, detection items and detection code (Part 5, prompt and gate side)

You implement one stream of a larger change in the repo at
`/Users/galdor/Local/ctipilot`, on the branch that is checked out. A coordinator
integrates and commits. You do not commit, push or switch branches.

## Read first

1. `work/matchable-data-2026-12-28/task.context.md` (goal, operator decisions,
   repo rules) and `task.parts.md` § Part 5.
2. `work/matchable-data-2026-12-28/decisions.md`, D11 and D13 to D18. They are
   decided. If one cannot be built as written, stop and say why in your report.
3. `work/matchable-data-2026-12-28/report.gap-gate.md`: § 0 to § 4 (the Detection
   line today, the checks, the indicator scan, a structural check for Sigma), § 7,
   § 9, § 10, and the design "Part 5: Detection items and code" at the end.
4. `work/matchable-data-2026-12-28/report.gap-prompts.md`: § 3, § 4 (4a is your
   edit list of 16 texts, 4b the accepted records, 4c the texts to keep
   consistent), § 6, § 10, § 11, and the design sections "Config" and "Part 5".
5. `.claude/rules/prompt-editing.md`, `docs/adr/0001-no-iocs.md`,
   `docs/adr/0008-...md`, `docs/adr/0043-...md`, `docs/adr/0005-...md`.

Read `prompts/cti-run.md` by section (`python3 tools/prompt_section.py cti-run
"<heading>"`), `tools/check_run.py`, `tools/compose_prompts.py` and
`docs/pipeline.md` by search. Never read them whole, and never read
`prompts/CHANGELOG.md` beyond its top entries.

## Goal

The operator decided on 2026-12-28: "Code for detections is allowed, especially
certain queries or similar. Allow this only for the detection / hunting part". So
the Detection part of a new entry becomes data a machine can read, and it may
carry code. Everything else about an entry stays prose, and the rule against
indicators does not move.

## What to build

**1. The form (D13).** The Detection part of a new entry is the label, an optional
lead-in of one sentence, then one list. Each item is `- <Class>: <sign>`, with its
citation as today. The classes are a new key `telemetry_classes` in
`site/taxonomy.yaml`, twelve as the gate report proposes. The word bound of the
part stays.

**2. Code (D14, D15, D16).** At most one fenced block per item, indented into the
item, with no empty line before or inside it. The fence line is `<format>
derived`, or `<format> source license=<id>` for a piece taken over, whose source
is the citation of its item. Where the license is unclear the entry links and
does not copy. Formats as shipped: `sigma` and `commands`. Another format is
valid only when `detection.formats` of the profile names it. `commands` look for
signs of the behaviour, never for whether a product is installed. Code is
optional: where the sources support no honest rule or query, the item stays prose.
No hash, address, domain or attacker-chosen name in code, and no exploit code,
payload or proof of concept steps.

**3. One parser.** `detection_items(...)` in `tools/word_budget.py` returns the
items as `{class, sign, code: {format, origin, license, text} | null}`.
`plain_prose` drops fenced blocks before it counts, and the label splitter no
longer ends the Detection part at a fence that hangs on an item. The gate,
`tools/entry_record.py outline` and the claim ledger use this one reading. The
site will use it in the next stream, so keep it free of gate imports. Write its
tests in `tools/test_word_budget.py` before anything builds on it, among them a
store test: for every entry on file, the Detection text and every word count are
the same before and after your change.

**4. The gate.** In `tools/check_run.py`, with tests in `tools/test_check_run.py`:

- Shape checks wherever a fence appears, in run scope and in `--all`: a fence
  stands only under a Detection item of the main analysis; no empty line inside;
  a known format and origin on the fence line; `source` needs a license and a
  citation on its item; no fence in the summary, the actions, the immediate
  action or a changelog section; a strict indicator scan over every block
  (hashes, addresses, domains, URLs, and the build's own patterns for a
  secret-shaped or placeholder-shaped string, so that the gate refuses first what
  would stop the site build); for `sigma` a structural check with the YAML parser
  the gate already has: `title`, `logsource`, `detection`, a `condition` that
  names only selections the rule defines. All FAIL, each with a message that says
  how to fix it.
- Must-rule for new entries only (D11): one constant for the prompt version that
  introduces the form, used through the existing way the gate tells the entries
  of a run. An entry of a fire at or above it has its Detection part as a list
  whose items open with a class of the taxonomy. No date, no `schema: 2`. An
  update of an older entry is never asked for the new form.
- No entry on file may fail or warn: `python3 tools/check_run.py --all` ends as
  today, 0 warnings and 0 failures.

**5. The ledger and the verifier (D17).** `tools/claim_ledger.py` reads cited
sentences without their fences and emits one claim per code block, bound to the
citation of its item. Claim ids of entries on file must not move: prove it with a
test or a before and after run over one existing run. In
`.claude/agents/cti-verification.md`: every field, value and condition of a block
follows from the cited page, and an indicator in a block is a blocking finding of
the same category as an indicator in prose.

**6. The config.** A new optional key `detection` in `config/org-profile.yaml`,
shipped empty: `methods` (in order), `formats`, `telemetry` (items of a taxonomy
class and the organization's own name for it), `guidance`. One renderer in
`tools/compose_prompts.py` that returns nothing when the key is empty, appended
where the profile reaches the run prompt, the research definition and the
verifier's context. The default (a Sigma rule where the sources support one, else
the steps of a manual check) is static text in Phase 4. With the key empty the
composed files differ from today's only by your deliberate edits. Add the filled
case to `tools/fixtures/filled-profile.yaml` with invented names, and document
the key in `docs/customization.md`. No commercial product, query language or
vendor schema anywhere in the public files.

**7. The texts.** In one consistent pass, every text of
`report.gap-prompts.md` § 4a and of `report.gap-gate.md` § 10: `CLAUDE.md` (the
hard rules on IOCs and on triage-ready entries, the hard invariant list),
`prompts/cti-run.md` (prime directive 3, the composition rule of the Detection
line, the other lines the list names), `prompts/entry-template.md`,
`prompts/rule-admitted.md`, `prompts/computed-advisory.md`, both agent
definitions, the line `tools/compose_prompts.py` renders into the research
definition, `docs/goals.md` (the non-goal), `docs/pipeline.md`, `README.md` and
the memory files the list names. Search for the rest, so that no two texts
contradict each other. Keep the indicator sentence whole wherever it stands: only
the ban on rule code moves, and only for the detection part. Replace a sentence
where you can and do not add one beside it: the run prompt is re-read after every
compaction.

**8. Versioning and the record.** Banner to the next free version (v4.170 unless
`prompts/CHANGELOG.md` already has it), `prompts/quality-audit.md` in lockstep
with one sentence that an update of an older entry is not asked for the new form,
one changelog entry in the form of the top entries that names each replaced text.
No release tag in prompt text (`tools/test_prompt_commands.py` checks it). Then
`python3 tools/compose_prompts.py --write`. Fill
`docs/adr/0083-detection-code-is-allowed-in-the-detection-part-of-an-entry.md` (it
exists as a template and amends 0001): status accepted, decider the operator,
with the quoted words above and the date 2026-12-28, the rules of point 2, the
alternatives of `decisions.md` D14 to D16, and a reopen condition. Record 0008
states the same ban: set only its status line to `accepted, amended by 0083` by
hand, and name 0008 in the new record. Never change another line of an accepted
record. Then `python3 tools/adr.py index` and `check`.

## Out of scope

- `site/build.py`, `site/reader_view.py`, `site/components.py`: the next stream
  renders and exports the items. `site/taxonomy.yaml` and `site/content_model.py`
  are yours where the gate needs them.
- `tools/vuln*.py`, `tools/merge_state.py`, `docs/vulnerability-layer.md`, the
  record 0082: another stream edits them now. If a gate fails on a file you do
  not own, report it and do not fix it.
- Structured ranges, product summaries and intel providers: later streams.
- Any change to a file under `entries/`, `runs/`, `retros/` or `state/`.
- `.claude/settings.json` and `.claude/hooks/`.

## Commands that must pass

```
python3 tools/test_word_budget.py
python3 tools/test_check_run.py
python3 tools/compose_prompts.py --check && python3 tools/compose_prompts.py --selftest
python3 tools/test_prompt_commands.py
python3 tools/test_fork_sync.py
python3 tools/adr.py check          # 0082 may still be a template: that one is not yours
python3 site/test_build.py
python3 tools/check_run.py --all    # about two minutes
```

## What you report

Write `work/matchable-data-2026-12-28/done.detect.md`: the files you changed, the
table of the 16 texts with old and new wording, each decision with where it is
implemented, the last lines of each command above, what the next stream needs
from the parser (its signature and one example), anything you could not do or
prove, and open questions. Return at most 300 words with the same points.
