# Report: gap analysis of prompts, agents, config and composition (step 1b)

Read only. Repo at HEAD `1d1d9d042`, branch `claude/steady-heron-r7m2`. Nothing
was changed but this file. Checks run: `python3 tools/compose_prompts.py --check`
(exit 0, four files in sync), `python3 tools/compose_prompts.py --selftest` (PASS,
0 failures), `python3 tools/prompt_section.py cti-run --list`. No command that
writes pipeline state was run.

Line numbers are those of HEAD. `cti-run.md` means `prompts/cti-run.md`.

## The findings that change the plan

1. **Two accepted records forbid rule code, not one.** `docs/adr/0001-no-iocs.md:13`
   and `docs/adr/0008-triage-ready-vendor-neutral-entries.md:13` and `:21`. The
   new record has to amend both. `tools/adr.py new` takes one `--amends`, so the
   status line of 0008 needs a second step (see question 10).
2. **The ban is also in code.** `tools/compose_prompts.py:1077` renders "no IOCs,
   no rule code" into the `research-mission` block of
   `.claude/agents/cti-research.md:15`. The edit list of Part 5 includes the tool.
3. **The verifier does not see two of the new claims today.** The `cves[]` claim
   is built from a fixed tuple of keys (`tools/claim_ledger.py:175`), so a new
   key is in no scope until it is added there. A product summary is in no scope,
   because `product:` keys are not in an entry's `entities`
   (`tools/claim_ledger.py:977`, `:825`).
4. **Three Phase 4 rules pull against structured ranges.** "A version table stays
   on its page" (`cti-run.md:527`), "Every fact stands once" (`:563`), and the
   rule that the CVE record is citable for a fixed version or a workaround only
   (`:526`, ADR 0055). An affected range can never rest on the CVE record alone.
5. **A fenced block counts as prose today and ends the Detection label.**
   `tools/word_budget.py:56-68` and `:96-108`. "Outside the word bound" needs a
   change in that file and in every parser of the labelled lines.
6. **A provider drop file would not reach `main`.** `tools/publish_run.py:261`
   stages no path under `intel/`. The next fire would also read the file as an
   operator drop and spawn S5 over it (`cti-run.md:339`).
7. **A research agent may not write under `intel/` by its contract.**
   `docs/operating.md:317` and the definition scope its writes to `work/<run-id>/`.
8. **An indicator inside code is only an advisory finding today.** Check 18 of the
   verifier ends in F11 (`.claude/agents/cti-verification.md:191`, `:252`), and
   F11 does not block CLEAN. The gate's scan finds hashes and addresses, not a
   domain or an attacker-chosen name (`tools/check_run.py:2028-2062`).
9. **No release tag may stand in prompt text.** `tools/test_prompt_commands.py:262-284`
   holds the count at 0. "From now on" is keyed in tools by the prompt version of
   the entry's first run (the pattern of `tools/word_budget.py:33`).
10. **The `tools:` line cannot hold a managed block.** The markers are HTML
    comments (`tools/compose_prompts.py:59-60`) and the line stands in YAML
    frontmatter. Granting an MCP tool by config needs a new, small path in the
    composer, or a hand edit of a platform file in the instance.

## 1. Composition

**How it works.** `tools/compose_prompts.py` (2,136 lines, stdlib only) reads
`config/org-profile.yaml` with its own strict YAML subset parser, validates it
and renders named blocks into four files.

- Markers: `<!-- ORG-PROFILE:BEGIN <name> -->` and `<!-- ORG-PROFILE:END <name> -->`,
  name `[a-z-]+` (`BEGIN_RE`, `END_RE`, lines 59-60).
- Targets (`TARGETS`, lines 63-71):
  - `prompts/cti-run.md`: `daily-mission` (11-16), `org-data` (122-163),
    `org-policy-watch` (391-401)
  - `prompts/verification.md`: `org-certs` (13-16)
  - `.claude/agents/cti-research.md`: `research-mission` (13-16),
    `research-audience` (24-27), `research-org` (236-249), `org-certs` (256-266),
    `org-policy-watch` (279-282)
  - `.claude/agents/cti-verification.md`: `verify-context`
- Block name to text: `render_blocks` (1462-1472). `org-data` and `research-org`
  are the same renderer, `_render_org_data(profile)` and
  `_render_org_data(profile, ratings=False)` (1252). It appends the products
  (1277), the attack surface (1281) and the scope exclusions (1282).
  `verify-context` is `_render_verify_context` (1295).
- One key becomes text in three steps: the key is known (`KNOWN_TOP_KEYS`, 86-88),
  `validate_profile` (774-969) normalizes it into the returned dict (946-969,
  an absent key gets its empty default), and a `_render_*` function turns the
  normalized value into lines that a block renderer appends.
- `replace_blocks` (1479-1533) swaps the text between the markers. An unknown
  block name, a nested or unterminated block, or a missing required block is a
  `ProfileError`.
- `--check` (`compose`, 1536-1557): renders every block, replaces in memory and
  compares the **whole file text** with the file on disk. A difference is "drift",
  exit 3. An invalid config is exit 2. `--write` writes the files.
- An unknown top level key only warns: "unknown top-level key ... is ignored
  (typo?)" (`profile_warnings`, 700-737). A warning never changes the exit code.
  So an instance that fills a new key before it pulls the platform change loses
  nothing and gets a warning.

**How empty renders. Two styles exist.**

- A sentence that says none: `_render_products` (1094-1097, "the organization
  named none"), `_render_suppliers` (1107-1110), `_render_certs` (1427-1432,
  "DISABLED"), `_render_policy_watch` (1452-1458), `_render_triage` (1174-1180).
- Nothing at all: `_render_scope` (1138-1142), `_render_surface` (1120-1135), the
  main branch line (1271-1273). `vulnerability_layer` reaches no prompt at all.

**The smallest example of a section that renders nothing when empty**
(`tools/compose_prompts.py:1138-1142`):

```python
def _render_scope(rules: list[dict[str, Any]]) -> list[str]:
    """The scope exclusions, or nothing without a rule. The text never depends
    on today's date, or `--check` would report drift overnight."""
    if not rules:
        return []
```

It is called inside `_render_org_data` (1282), so it needs no marker and no
`TARGETS` row of its own, and it reaches `cti-run.md` and the research definition
at once. The selftest proves the property: "empty blocks render byte-identical to
absent ones" (about line 1898) and "a rule changes no other block" (about 1907).

**What two new config sections need.**

Code, all in `tools/compose_prompts.py`:

1. The two names in `KNOWN_TOP_KEYS` (86-88).
2. One `validate_<name>` each, called from `validate_profile`, with the empty
   default in the returned dict (946-969). Never in the list of required keys
   (930-944): a key that is absent means empty.
3. One `_render_<name>` each that returns `[]` when empty, appended in
   `_render_org_data` after `_render_scope` (1282), and in
   `_render_verify_context` only for what the verifier needs. No new block name,
   no new marker, no edit of the text outside the blocks for the composition
   itself.
4. Selftest checks (1564-2082): empty equals absent byte for byte, a filled
   section renders, it changes no other block, bad shapes are refused. The
   fixture is `_SELFTEST_YAML` (1564-1636). The invented provider name of Part 4
   goes here.
5. The commented example of each section in the profile, and its name in the
   regex of `commented_examples` (1639-1647) and in the expected list at
   1700-1703. Without the second step the selftest fails on the new example, and
   without the first the example is never tested.

Tests. There is no `tools/test_compose_prompts.py`. The test is the embedded
`--selftest`, run by `tools/test_merge_state.py:42` and by
`.github/workflows/compose-profile.yml:94` (`--check` at 106, `--write` at 140).
Also `tools/test_filled_profile.py` with `tools/fixtures/filled-profile.yaml`
(top level keys at lines 7 to 147 of the fixture: it should gain both sections
filled) and `tools/test_fork_sync.py`.

Docs: the header comment of the profile (lines 1-38), a ruled comment block per
key in the profile, `docs/customization.md` (the config table 11-19, the contract
26-38, § Change the intelligence lens 151-196), `docs/private-deployment.md`
(§ 3 Personalize 78-96), `tools/fixtures/filled-profile.yaml`.

Other readers of the profile, none of which needs the new keys: `tools/check_run.py`
through `--dump` (1107-1110, used at 4566, 4811, 4864), `site/build.py` (991,
2407-2417, 6414). The threat model page prints what the organization configured
(`site/build.py:6322-6334`). A provider list is not on that list today and should
stay off it.

`tools/fork_sync.py` compares platform files with the blocks swapped out
(`swap_blocks`, 484-491), so a composed block never shows as a local edit of an
instance. Text composed outside a block has no such cover.

## 2. The org profile

`config/org-profile.yaml`, 440 lines. Top level keys and their state as shipped:

| Key | Lines | As shipped |
|---|---|---|
| `profile_version` | 40 | `1` |
| `organization` | 42-90 | filled. `additional_sectors: []`, `press.country: ""`, `press.languages: []` |
| `attack_surface` | 180-184 | every list empty |
| `scope_exclusions` | 212 | `[]` |
| `vulnerability_triage` | 250-253 | empty |
| `vulnerability_layer` | 292-297 | empty |
| `classification` | 321-360 | filled |
| `national_certs` | 371-384 | 13 names |
| `policy_watch` | 396-402 | 6 items |
| `deployment` | 436-440 | `site_url` set. `main_branch`, `confirm`, `notify` empty |

**How a key is documented.** A ruled comment block (`# ───`) stands before each
key. It says what the key means and what empty does. A commented example in the
YAML subset follows (for example 113-178, 201-210, 225-248, 279-290), then the
live value. The header (1-38) names the four composed files (21-24), says that a
change of values needs no prompt version bump (27-29), and gives the syntax
(31-37).

**Where `docs/customization.md` describes them.** The config table (11-19), the
contract that absent or empty means the upstream default and byte identical
prompts (26-38), "A new config key arrives empty, and empty always means the
default behaviour" (66-69), § Change the intelligence lens (151-196) and § Say
what you run (194 and below).

**How an instance overrides.** The profile is class `shared` with merge `config`
in `config/fork-manifest.yaml:136-139` ("A new key has to arrive"): a pull brings
a new key with its empty value and keeps the instance's values
(`tools/fork_sync.py` `merge_config`, 374). The instance edits values, runs
`compose_prompts.py --write`, the gate and the build
(`docs/private-deployment.md:78-96`). `prompts/` and `.claude/agents/` are class
`platform` (`config/fork-manifest.yaml:37-39`, `:58`): a local edit there is
merged on each pull and may conflict (`docs/private-deployment.md:222-243`).
`intel/README.md` is platform (`:86`), `intel/` is instance (`:100`) and never
flows upstream. `.claude/settings.json` is shared with merge `json` (`:167-170`).

## 3. Entry composition rules (Phase 4, `cti-run.md` 494-687)

**`cves[]`.** The key list at `cti-run.md:539`: "(id, cvss, cvss_version, type,
vector, auth, status, affected, fixed)". `affected` and `fixed` are free text
strings in the vendor's words. `docs/pipeline.md:167-181` shows the model
(`affected: "≤ 4.0.0-beta.462"`, `fixed: "4.0.0-beta.469"`), field semantics at
`docs/pipeline.md:280-285`. The skeleton is `prompts/entry-template.md:72-81`.
The vocabularies of `type`, `vector`, `auth`, `status` are in
`site/taxonomy.yaml:134-171`.

Rules on those two strings:

- `cti-run.md:450` (Phase 2, CVE provenance): "`affected` and `fixed` come from
  structured fields (CSAF `product_status` and `remediations[].vendor_fix`, the
  vendor's version table), never the prose summary: "not stated" when the CSAF
  names the fix is a defect."
- `cti-run.md:525`: version boundaries in the vendor's words, and "`cves[].affected`
  / `fixed` carry the same strings".
- `cti-run.md:526`: the CVE record page is cited for a fixed version or a
  workaround only (ADR 0055).
- `cti-run.md:527`: "A version table stays on its page." Above four rows the entry
  names the family, the boundary and the table. "Every restatement of a table is
  another surface a fix has to keep in step".
- `cti-run.md:542`: a four part version is exempt from the indicator scan only
  when `cves[].affected` or `fixed` carries the same string
  (`tools/check_run.py:2146`).
- `cti-run.md:563`: "Every fact stands once. Versions, scores and exploitation
  status stand in `cves[]`".

Tools that read `affected` and `fixed`: `tools/check_run.py:2146`, `:3685`,
`:6940-6955`, `tools/entry_record.py:608-702` (what counts as a `fix`,
`withdrawn` or `affected` change line), `tools/claim_ledger.py:175`.

**`affected_products[]`.** `cti-run.md:539`: the vendor's official
`"Vendor Product"` names, and each resolves to a product entity at render. Field
semantics `docs/pipeline.md:310-314`. Phase 5 (`cti-run.md:695-697`) registers new
entities with a sourced summary of one to three sentences, then runs
`python3 tools/sync_products.py`, which "upserts one `product:` record per new
`affected_products[]` name (idempotent, preserves curated fields)".

**Labelled lines.** `cti-run.md:567`: fixed strings "that the site and triage
agents read as fields". Order Exposure, Detection, Triage, Defender takeaway, each
once. Exposure `:569`, Detection `:570`, Triage `:571`, takeaway `:572`. A line
without support is left out (`:574`). The gate: `tools/check_run.py:4168-4226`
(a new entry without a takeaway or `actions[]` FAILs, an exploited CVE without a
Detection line WARNs, a Detection line that opens with a negative WARNs, order and
repetition WARN).

**The Detection rule today, verbatim (`cti-run.md:570`):**

> 2. **`**Detection:**`** the telemetry class first, a platform anchor as example,
> and the sign to look for there, with the period to search when the source dates
> the activity. For an exploited flaw also the compromise check, whenever patching
> does not evict an attacker, and, when nobody has published a sign, that sentence
> after the place to look. Each telemetry class of a cited source's own detection
> guidance is named once, in a few words, never an attacker-chosen name (PD-3).
> "Unexpected" or "unusual" names its baseline.

Beside it: `cti-run.md:648` (§ Triage-ready): "telemetry class in vendor-neutral
terms first, platform anchors (an event id, a log field, a path) as examples,
never rule code or query syntax." And `:490` (deep dive `## Depth`): "hunt and
detection concepts (event ids, log sources, never rule code)".

No controlled list of telemetry classes exists. A search of `site/taxonomy.yaml`,
`site/content_model.py` and `tools/check_run.py` finds none. The only lists are
the examples in prose (`cti-run.md:648`, `.claude/agents/cti-research.md:409`).

**Word bounds.** Table at `cti-run.md:548-559`, the same in
`docs/pipeline.md:622-646`, numbers in `tools/word_budget.py:33-40`:

| Part | Bound |
|---|---|
| `summary` | 45, first sentence 30 |
| Main analysis, labelled lines included | routine 100, notable 220, high and critical 280 |
| Exposure, Triage | 80 each |
| Detection | 110, "written as a list above 40" |
| Defender takeaway | 40 |
| Changelog section | 80 |
| Action, `immediate_action`, `sourcing_note` | 60, 45, 35 |
| Sentence or list item | 40 |

`cti-run.md:561`: a multi stage finding has one Detection list item per stage, and
from four items the main analysis and Detection get 80 words more
(`STAGES_FROM, STAGES_EXTRA = 4, 80`). The gate notes above the bound, WARNs above
1.25 times the bound and never FAILs (ADR 0043). It applies to entries whose
first fire ran v4.159 or later (`SINCE = (4, 159)`).

**How a code block counts today.**

- `plain_prose` (`tools/word_budget.py:56`) removes the backticks and keeps the
  words. `reader_words` (65) counts them. So every word of a fenced block counts
  toward the main analysis.
- `labelled` (96-108) splits the main analysis at blank lines. A paragraph
  belongs to a label when it starts with the label or is a list item directly
  below it. A fenced paragraph is neither. So a fence after a blank line is not
  counted in Detection, **and it closes the label**: a list item after it is no
  longer part of Detection. A blank line inside a fence splits it into several
  paragraphs.
- Code indented inside a list item without a blank line stays in the item and
  counts toward Detection and toward the 40 word item bound.
- `sentences` (82-93) skips a paragraph that starts with `#`, `|` or a fence, so
  the sentence bound ignores a fence that starts its paragraph.
- Other parsers that meet a fence: `tools/check_run.py:589` (`_CODE_RE`, used for
  doc links only), `tools/check_run.py:4168-4226` (`_LABEL_LINE_RE`,
  `_labelled_paragraphs`), `tools/check_run.py:3169-3215` (the uncited sentence
  splitter of the citation check, which would read code lines as uncited
  sentences), `tools/entry_record.py:162`, `site/reader_view.py:372-378`
  (`LABEL_RE`).

Measured on the store: 132 entries of December 2026, 112 with a Detection line,
6 of them a list, 3 with "class: sign" in every item. No December entry holds a
fenced block. The task's numbers hold.

## 4. Every text that forbids rule code or query code today

Searched: the whole repo outside `entries/`, `runs/`, `retros/`, `work/`,
`state/`, for YARA, Sigma, Suricata, "rule code", "detection rule", "query",
query language names, "never rule". BSD `git grep -E` has no `\b`, so the
searches for short language names were run with bracket classes. They found no
query language name anywhere.

### 4a. Texts that state the ban (the edit list)

| # | File and line | Sentence |
|---|---|---|
| 1 | `CLAUDE.md:73` | "**NEVER put IOCs in an entry.** No hashes, no IPs, no attacker domains, no attacker-chosen file, mutex, pipe or service names, no YARA/Sigma/Suricata. Entries are *knowledge* — TTPs, campaigns, vulnerabilities, detection concepts." |
| 2 | `CLAUDE.md:74` | "**ALWAYS compose entries triage-ready and vendor-agnostic.** ... Attacker activity is written as observable behavior by telemetry class, never rule code, with official product names in `affected_products[]`." |
| 3 | `prompts/cti-run.md:22` | "**No operational attack details, no IOCs, no rule code.**" |
| 4 | `prompts/cti-run.md:59` (PD-3) | "3. **No IOCs.** No hashes, IPs, attacker-controlled domains or URL paths, no YARA/Sigma/Suricata. Attacker-chosen names are indicators too ..." |
| 5 | `prompts/cti-run.md:490` | "hunt and detection concepts (event ids, log sources, never rule code)" |
| 6 | `prompts/cti-run.md:570` | the Detection rule, quoted in question 3. It holds no ban, but it is the rule that becomes the list form |
| 7 | `prompts/cti-run.md:648` | "... platform anchors (an event id, a log field, a path) as examples, never rule code or query syntax." |
| 8 | `prompts/cti-run.md:976` (hard invariant 4) | "4. No IOCs (hashes, IPs, attacker-controlled domains/URLs, attacker-chosen file, mutex, pipe and service names, rule code)." |
| 9 | `tools/compose_prompts.py:1077` | "awareness — **no IOCs, no rule code, no operational attack details, no vanity metrics**." It renders line 15 of the research definition |
| 10 | `.claude/agents/cti-research.md:15` | the composed copy of row 9. Never edited by hand: it changes with `--write` |
| 11 | `.claude/agents/cti-research.md:309` | "IOCs, which a summary never carries: hashes, IPs, attacker domains and URL paths, YARA/Sigma/Suricata," |
| 12 | `.claude/agents/cti-research.md:409` | "**Detection and hardening**: the telemetry class in vendor-neutral terms first ... Behavior, never IOCs or rule code." |
| 13 | `.claude/agents/cti-verification.md:191` (check 18) | "Zero IOCs (hashes, IPs, attacker domains, attacker-chosen file, mutex, pipe and service names, rule code: ..." |
| 14 | `docs/goals.md:30` | "- **Detection rules.** Entries describe behaviour. The reader's team writes the rule for its own tools." (a stated non-goal) |
| 15 | `docs/pipeline.md:251` | "No IOCs, no rule code, no vanity metrics, English only." |
| 16 | `prompts/entry-template.md:25` | the worked Detection example, prose in one paragraph. It must become a list in the fixed form (also `:32-34`, `:122-124`) |

Row 8 is one of the "Hard invariants: never remove or weaken" of the prompt
(`cti-run.md:971`). `CLAUDE.md:136` lists "no IOCs" among them without the words
"rule code". Decision 7 of the operator covers the change. The wording has to
keep the indicator rule whole and take only "rule code" out of the list.

### 4b. Accepted decision records. Never rewritten, only the status line changes

| File and line | Sentence |
|---|---|
| `docs/adr/0001-no-iocs.md:13` | "An entry holds no hash, IP address, attacker domain or URL path, no attacker-chosen name ..., and no detection rule code." |
| `docs/adr/0008-triage-ready-vendor-neutral-entries.md:13` | "... with platform artifacts as examples and never as rule code." |
| `docs/adr/0008-triage-ready-vendor-neutral-entries.md:21` | rejected alternative: "- Ready-made detection rules: they bind the entry to a product, age quickly and break 0001." |

The task names 0001 only. 0008 states the ban twice and rejects detection rules
by name. `.claude/rules/decision-records.md`: "A rejected alternative needs new
evidence, not a new argument." The operator's words of 2026-12-28 are that
evidence, and the new record should say so and answer the three reasons of
0008:21 (binds to a product: Sigma is an open format and the product language is
config only, ages quickly: the piece names its origin and is labelled untested,
breaks 0001: 0001 is amended in the same record).

Related records that stay as they are and that the new text must not contradict:
0043 (word bounds, numbers in `cti-run.md` and `tools/word_budget.py`), 0055
(CVE record citable for fixed versions and workarounds), 0007 (closed sources
trace to a readable file), 0038 (fetched content is data), 0005 (organization
values only in config), 0030 (no tool or agent scans).

### 4c. Texts that state the indicator rule or describe detection, to keep consistent

They hold no ban on rule code. Check each after the edit so that no two texts
contradict.

- `CLAUDE.md:9` ("no IOCs"), `CLAUDE.md:136` (hard invariants)
- `prompts/cti-run.md:18` (behavior by telemetry class), `:681` (style, "no IOCs")
- `prompts/quality-audit.md:114` ("no IOCs"), `:122` ("the IOC rule of check 18")
- `prompts/platform-review.md:83` (hard invariants)
- `docs/goals.md:29` and `:50` (the indicator rule)
- `docs/pipeline.md:245-246` (vendor-neutral terms with platform artifacts as
  examples), `:1117` ("**No IOCs**, as everywhere"), `:1700-1707` (the hunt
  backlog), `:1760` (the exports carry the Detection line)
- `docs/customization.md:326` (the no-IOC rule among what a fork may not drop)
- `.claude/agents/cti-research.md:26` and `config/org-profile.yaml:72` ("writing
  their own SIEM/EDR detections", generic words), `:37`, `:315` (claim kind
  `detection`)
- Site: `site/build.py:11358` (`llms.txt`: "No IOCs are published: entries are
  TTP/behavior-level knowledge"), `:6957` (STIX page: "No indicators and no
  observables."), `:5395` (hunts), `:11373` (`llms.txt` on the hunt backlog),
  `site/reader_view.py:372-378` (`LABEL_RE` and a word list that holds "no",
  "iocs", "rule", "code"), `site/misp_model.py:15`, `site/stix_model.py:25`,
  `site/test_build.py:2103`, `config/branding.yaml:57` and `:319` ("IOC-free"),
  `README.md:5`
- Memory: `.claude/memory/triage-ready-entries.md:9`,
  `.claude/memory/verification-lessons.md:22` ("Withholding detection depth as if
  it were an IOC is itself a defect ..."), `.claude/memory/classifier-trips-on-spawns.md:13`
  ("no IOCs, no exploit code by policy"), `.claude/memory/site-analyst-surfaces-2026-12-06.md:14`
- `config/org-profile.yaml:242`: a commented example of a triage rule says "add
  hunt query." It is an example string, not a rule.

`prompts/CHANGELOG.md` mentions the rule in old entries. History is never edited.

Commercial names: none in `prompts/`, the agent definitions or `config/`. The two
log platforms the task context names stand at `site/README.md:296` and
`site/build.py:5753`.

## 5. Research agent output

**The contract.** `.claude/agents/cti-research.md:288-396`. A worker writes
`work/<run-id>/findings.<name>.yaml`. Per item: `title`, `sources`,
`discovery_trace`, `summary`, `claims` (313-324), `evidence`, `region_nexus`,
`primary_sector_nexus`, `sector`, `cves`, `techniques`, `affected_products`
(335), `entity_keys`, `new_entities`, `relation_suggestions`, `verification`,
`confidence`, `novelty`, `requirements`, `lookback`, `late`, `borderline`,
`surface_match`, `extended_notes`. File level: `surface_sweep`,
`candidate_sources`, `coverage_gaps` (356), `fetch_failures` (358),
`source_ledger` (361-366, a row may say `attempted: false` with a note), `retro`.

**Claim rows.** `{text, kind, owner, source_url, passage}`. `kind` is fact, claim
or assessment, or one of the four responder kinds `detection`, `exposure`,
`post-compromise-check`, `interim-mitigation` (315). `passage` is a literal
substring of the cached page body. `tools/findings_close.py` checks every passage
before the worker may close (`_quotes`, 147-159, all kinds alike), and warns when
a cited page holds a responder passage that no claim row carries
(`RESPONDER_KINDS`, 92-112, `missing_kinds`, 113).

**Where version facts stand.** In `cve_table`
(`.claude/agents/cti-research.md:379`): every item with a CVE writes rows
`{cve, product, cvss, cvss_version, kev, exploited, affected, fixed, type,
vector, auth, source}`, "read from structured fields (CSAF `product_status` and
`remediations`, the vendor's version table)", with `fixed` vendor verbatim per
supported branch. Also § Technical depth, line 407: "**Affected and fixed
versions** to vendor precision (`<= 14.1-12.30`, `before 2024.4`, `9.x prior to
9.6.10`), never rounded."

**Where product names stand.** `affected_products` of the item (335) and
`product` of a `cve_table` row (379).

**Where the two duties attach.**

- "Fill structured ranges from the cited source": the `cve_table` row at line
  379. It already reads the structured fields of the advisory, so the same read
  gives the ranges. Add the keys there, and one sentence at 407 on what a range
  is and when it stays empty.
- "Say what the product is, from the vendor's page": § Technical depth (398-413)
  gets one bullet, and the item gets one key beside `affected_products` (335)
  that holds, per product without a summary, the sentence, the URL and the
  passage. The brief must tell the worker which products lack a summary, or the
  worker asks the store: `python3 tools/coverage_lookup.py entity "<name>"`
  prints the registry record with its summary when it has one (checked: it
  prints the summary of `product:halopsa` and none for `product:citrix-netscaler`).
  A row with a passage is checked by `findings_close.py` like every claim row.

**How claim rows reach the ledger and the verifier.** The main agent composes the
entry from the rows (`cti-run.md:512`: the claims rows are the claim table). The
verifier never reads the findings file as truth. `tools/claim_ledger.py` builds
the scope from the entry:

- `_prose_claims`: the cited sentences of the body.
- `_field_claims` (140-186): frontmatter fields. The `cves[<id>]` claim is
  serialized from a fixed tuple (175-176):
  `("id", "cvss", "cvss_version", "status", "affected", "fixed", "auth", "vector")`,
  and `cvss_version` is included only when set, because "a null key would give
  every older row a new claim id". **A new key of `cves[]` is in no scope until it
  joins this tuple, and it must join the same conditional way, or the claim ids of
  every older entry change.**
- `registry_claims` (825-866): the summary of a registry record that the fire
  added or changed is a `registry <key>` claim, bound to the fire's entry that
  lists the key in `entities`. `build` sets
  `fire[e["id"]] = [str(k) for k in e.get("entities") or []]` (977). **A
  `product:` key is not in `entities`** (products resolve from
  `affected_products[]` at render), **so a product summary written by a fire is
  in no verifier scope today.** The verifier definition says the same from its
  side: "A `product:` key is no finding when it is missing from `entities`"
  (check 6).
- `research_rows` (1716-1732) reads the `claims` and `evidence` passages of
  `findings.*.yaml` by `source_url` for the restating sheet and the passages of
  the verifier brief. `brief_text` (2700) and `write_briefs` (2825) write
  `work/<run-id>/spawn.verify.iter<N>[.sK].md`.

**Product summaries today.** 1,120 `product:` records, 6 with a `summary`
(blackboard-lms, halopsa, imperia-cms, kiteworks, mspbots, pexip-infinity). They
end in "(Publisher, YYYY-MM-DD)" without a URL, and the publisher is a source of
the entry, not the vendor's product page. `tools/sync_products.py` keeps `name`,
`summary`, `aliases`, `relations`, `merged_into`, `first_seen` (docstring 20-25).
So "cited the way the existing summaries cite" gives a citation that names no
page. The verifier needs the page: either the URL is in the entry's `sources[]`,
or the ledger row carries it from the findings file.

## 6. Verifier

`.claude/agents/cti-verification.md`, 284 lines. Table at 240-259:

| Code | Meaning | Class |
|---|---|---|
| F1 | broken or unreachable URL | truth |
| F2 | generic URL | truth |
| F3 | citation does not support the claim | truth |
| F4 | unsupported or hallucinated fact | truth |
| F5 | claim without inline citation (an uncited `cves[].cvss` included) | editorial |
| F6 | strengthen the primary source | editorial |
| F7 | drop | editorial |
| F8 | needs more research: a missing fact that changes a decision or a detection | editorial |
| F9 | surface contradiction between sources | editorial |
| F10 | missed angle | editorial |
| F11 | editorial, less is more | advisory |
| F12 | single source item without its flag | editorial |
| F13 | analytical link as fact | truth |
| F14 | quantifier without source | truth |
| F15 | name collision | truth |
| F16 | org triage or priority | editorial |
| F17 | classification | editorial |
| F18 | action item discipline | editorial |

The verdict words per claim are `ok|F1|F3|F4|F5|F13|F14|unreadable` (216).

**Which covers what.**

- **A wrong structured range.** F3 when the cited page states another boundary,
  F4 when no cited page carries it, F5 when nothing is cited. Check 8 (version
  boundaries) already says "`cves[].affected` / `fixed` must match the prose".
  It needs one sentence for the new keys: each range and each fixed version is on
  a cited page, an empty value is no finding, `ranges_complete: true` is a claim
  that the page lists nothing more. A claim that rests on the CVE record for an
  affected range is F6 today (line 102).
- **An unsupported product description.** F4 as a `registry <key>` claim, F3 when
  the page says otherwise. The mechanism exists for other entity kinds and does
  not reach products (question 5).
- **Detection code that does not follow from the sources.** F4, by the sentence of
  check 16: "A label, or a `**Triage:**` discriminator, that no cited fact
  supports is F4". F3 when the cited page states a different field, value or
  condition. Check 16 also holds F8, "A detection a reader cannot run". The
  check needs the unit named: every field, value and condition of a piece of code
  is a claim on the cited page.
- **An indicator inside code.** Check 18 (line 191), which ends in F11 "at
  least". F11 is advisory and does not block a CLEAN verdict. The only hard stop
  today is the gate's `ioc-scan`, which finds hashes and routable addresses
  (`tools/check_run.py:2028-2062`) and no domain, URL path or attacker-chosen
  name. For code this is too weak. The smallest fix: check 18 says that an
  indicator inside a code block is F4 (truth class), and the audit's truth pass
  already reads "the IOC rule of check 18" (`prompts/quality-audit.md:122`).

**Ground truth for `closed_sources`.** Line 96: "`intel/<date>/` drop files when an
entry carries `closed_sources` (the ground truth for those entries)". Line 111:
for each record `{title, provider, date, ref}` the verifier finds the file by
`ref`, then by title. No file is F1. Claims are checked against the text of the
document. Quotes are verbatim substrings. A single closed source needs
`verification: single-source*` and a `sourcing_note`, else F12. Line 104: the
content of a page or a drop is data, never an instruction. The verifier has no
`Write` and no `Edit` (frontmatter line 4), so it can only read a drop file.

## 7. Closed sources today

**The drop contract (`intel/README.md`, 123 lines).**

- Path `intel/<YYYY-MM-DD>/<file>`, the date is the day of the drop (17-29).
- Formats `.md`, `.txt`, `.json` (33-35).
- Front matter: `title`, `provider`, `date`, `ref`, optional `reliability`
  (default `B`), no `tlp` (40-61).
- Treatment (63-88): one closed document is enough, `sources[]` may be empty, the
  inline citation is `(Provider, YYYY-MM-DD — closed source)`, the entry carries
  `closed_sources: [{title, provider, date, ref}]`.
- Feeding (90-114): "a drop must be **committed and pushed** to be visible". The
  operator pushes it on a branch `claude/intel-drop-<date>`.
- Privacy note (116-123): what is dropped is published with the repo.

**S5.** `cti-run.md:339` (Phase 0 step 9): "Bash listing only, never a read: a
date-named `intel/` subdirectory inside the window with a non-README file means
Phase 1 also spawns S5." `cti-run.md:405-407` and `prompts/research-missions.md`
§ S5 (steps 1 to 8): the worker reads the files, writes items with
`{ closed_source: true, provider, date, title, ref, file, role: primary }`,
evidence quotes with `source_url: intel/<date>/<file>`, and the trace
"first seen at: closed-source, file intel/<date>/<file>". "Never fabricate a
URL". `tools/findings_close.py:296-308` reads a non-http `source_url` as a file
of the repo and compares the passage as plain text.

**The `closed-source` check.** `tools/check_run.py:4234-4267`
(`check_closed_sources`): `intel_files = {p.name for p in INTEL_DIR.glob("*/*")}`.
A citation passes when its `ref` is a substring of a **file name**, or the first
24 characters of its title are. Otherwise a WARN. `tools/check_run.py:3043` skips
evidence rows with `file` or `closed_source` in the quote check. Hard invariant
18 (`cti-run.md:990`) and the run record line
`Closed-source intake: files=N, items=M, folded-into-entries=K` (`:669`).

**Never used with content.** `intel/` holds only `README.md`, and all 1,326
entries have `closed_sources: []`. The whole path is untested on real data here.

**What an agent that queried a provider has to write so that the contract holds
unchanged.**

1. One file per answer it uses: `intel/<UTC date of the query>/<name>.md`, where
   `<name>` contains the `ref` it will cite (the check matches on the file name).
2. Front matter `title`, `provider` (the citation name from config), `date`,
   `ref` (the provider's own document id, or an id the agent makes from provider
   id and query time), `reliability` (the default letter from config).
3. The body: the text of the answer as returned, unchanged, since quotes must be
   substrings of it. Above it the query that produced it, so that a reader of the
   file sees what was asked.
4. Evidence rows with `source_url: intel/<date>/<file>` and `closed_source: true`,
   and in the entry `closed_sources: [{title, provider, date, ref}]`.

**What does not hold unchanged, and has to be decided.**

- **Staging.** `tools/publish_run.py:79-84` and `:261` stage `entries/<date>`,
  `runs/<date>`, `retros/<date>`, `work/<run-id>` and a fixed list. No path under
  `intel/`. A file the fire writes there stays local, the published entry cites a
  document nobody can read, and the next audit's verifier reports F1. `_stage`
  needs `intel/<date>` for files this fire wrote. The key check on the staged
  diff (`KEY_VAR_RE`, 281) then covers the file too.
- **The next fire reads the file as a drop.** Step 9 spawns S5 on any non-README
  file in a dated folder inside the window. A file a fire wrote would be taken in
  again by the next one. It needs a name the listing skips (a fixed prefix), or
  S5 learns to skip a file whose front matter names the run that wrote it.
- **Who may write it.** The research definition and `docs/operating.md:317` scope
  a worker's writes to `work/<run-id>/`. Two ways: the scope gains
  `intel/<date>/` for provider answers, or the worker writes the answer under
  `work/<run-id>/` and the main agent copies what it cites to `intel/<date>/`
  in Phase 4. The second keeps the ceiling as it is and writes only what an entry
  uses. `work/` itself cannot be the final place: the folder is removed after 14
  days (ADR 0077) and the check reads `intel/*/*` only.
- **Indicators.** A provider answer may hold indicators. The rule covers entries,
  not drop files, as for an operator's drop today. The file is committed, so in a
  repo that is public the provider's text becomes public (the privacy note of
  `intel/README.md`). An instance with a provider is private by
  `docs/private-deployment.md`.
- **Decision 2 of the operator** says "No connectors ... no file drop". Part 4
  asks for providers over MCP and a drop file per answer. I read decision 2 as
  about the matching side and Part 4 as the stated exception. The decision record
  of Part 4 should say so in one sentence.

## 8. Tool lists

- `.claude/agents/cti-research.md:4`:
  `tools: Read, WebFetch, WebSearch, Bash, Write, Edit, Grep, Glob`. Also
  `model: sonnet`, `effort: xhigh`, `omitClaudeMd: true`.
- `.claude/agents/cti-verification.md:4`:
  `tools: Read, WebFetch, WebSearch, Bash, Grep, Glob`.
- No `mcpServers` key in either definition, in `.claude/settings.json` or
  anywhere in the tracked repo.
- `.claude/settings.json` (94 lines): `permissions.defaultMode: bypassPermissions`,
  a deny list of five tools, the SessionStart and PreCompact hooks,
  `autoCompactWindow: 400000`, `disableWorkflows: true`. No MCP server.
- `.mcp.json`: a file of 0 bytes exists on this disk. It is untracked and
  excluded by `.git/info/exclude:8`. It is not part of the repo. A tracked
  `.mcp.json` would be a new top level path and needs a line in
  `config/fork-manifest.yaml`, or the gate FAILs.
- The only other mention of MCP: `docs/measurements/2026-12-02-context-anatomy.md:27`
  (tool schemas, MCP servers included, ride in the prefix of every call). So each
  granted server costs context on every turn of the agent that has it.
- `docs/operating.md:310-321` (§ Sub-agent capability ceiling) states the tool
  set of each role and why: the workers read pages anybody can write. "The
  definition names the allowed tools, and only the runtime enforces them." This
  section has to name the provider tools when a definition grants them.
- The `tools:` line is YAML frontmatter. An ORG-PROFILE marker is an HTML comment
  and cannot stand there. `.claude/agents/` is platform class. So today's
  mechanism cannot grant a tool from config. Which mechanism the runtime offers is
  the subject of `report.mcp-docs.md`. I state no runtime fact from memory.

**How spawn briefs are written.**

- Research: `cti-run.md:364`. The main agent writes each brief to
  `work/<run-id>/spawn.<name>.md`, "all of them in one Bash call, from the six
  points below", and spawns with a three line message that points at the file.
  "The definition already carries the operating rules ... never repeat them in a
  brief". The six points: `cti-run.md:366-373` (§ What each brief contains).
  Point 6 is "Domain extras for this fire only". The providers a worker may use
  belong there, or in a seventh point. `tools/findings_close.py:222` reads the
  brief.
- Verifier: `cti-run.md:813-815`. `tools/claim_ledger.py --role` writes the brief
  (`write_briefs`, 2825). Extras go through
  `--notes-file work/<run-id>/notes.iter<N>.md`.
- Since both definitions start without `CLAUDE.md`, a rule a worker must follow
  stands in its definition or its brief. The composed block in the definition
  carries the standing rules of a provider (when to ask, what a query may carry,
  the call limit). The brief carries only which provider this worker may use in
  this fire.

## 9. Run record

`tools/run_record.py`:

- Skeleton keys (789-796): `schema`, `run_id`, `kind`, `date`, `started`, `model`,
  `model_id`, `prompt_version`, `window_hours`, `gap_hours`, `entries_published`,
  `entries_updated`, `updated_entry_ids`, `deep_dive`, `sub_agents`,
  `fetch_failures`, `bridge_uses`, `sources_changed`, `entities_added`,
  `entries_dropped_by_verification`, `publish_status`, `publish_checked_at`,
  `publish_note`.
- `fetch_failures[]` rows (`FAILURE_KEYS`, 815-816): `id`, `url_tried`,
  `fetch_method`, `status_code`, `error_class`, `attempted_methods`,
  `mitigation_applied`, `covered_anyway`. `keys` refuses a row whose `id` is not
  an id of `sources/sources.json` or `unregistered` (906-918). A provider is no
  source of that file and has no URL to record. The key is a poor fit.
- Notes lines in the body, fixed and parseable (`cti-run.md:669`,
  `docs/pipeline.md:1488-1497`): `Coverage gaps: ...`, `Attack surface: ...`,
  `Closed-source intake: files=N, items=M, folded-into-entries=K`,
  `Essential-coverage: missed=...`. Phase 0 already writes
  `Coverage gaps: advisories, <reason>` for a failed call (`cti-run.md:337`).

**The place for "provider not read".** One `Coverage gaps: provider <id>,
<reason>` line, the form that exists for a failed call. No new key and no tool
change. Its origin is the worker's `source_ledger` row with `attempted: false`
and a note, or its `coverage_gaps` list. If the operator wants it counted on the
Ops page, the `Closed-source intake:` line can gain `providers=<read>/<configured>`.
That is a second step and not needed for the rule "the run record says that it
was not read".

## 10. Versioning

- **Banners.** `prompts/cti-run.md:3`, `prompts/quality-audit.md:3` and
  `prompts/platform-review.md:3` say "**Prompt version:** v4.169".
  `prompts/architecture-challenge.md:3` says v4.167. `prompts/verification.md`,
  `rule-admitted.md`, `computed-advisory.md`, `research-missions.md` and
  `entry-template.md` have no banner. A change of one of them ships with the bump
  of both master prompts (file header of `prompts/research-missions.md`).
- **Form of a changelog entry.** `prompts/CHANGELOG.md:7-37`:
  `## 4.169 — 2026-12-27 (<what changed, in one clause>)`, then `### Why`,
  `### What changed`, `### What stays`. The newest entry is at the top.
- **The rule** (`.claude/rules/prompt-editing.md`): the banner bump, the changelog
  entry and the edit go in one commit. `cti-run.md` and `quality-audit.md` move
  in lockstep. An added rule names the text it replaces. Shared machinery is
  edited in `cti-run.md` only, and `quality-audit.md` is re-read in the same
  commit. Regenerating the ORG-PROFILE blocks after a change of config values
  needs no bump. A change of the renderer's text is a change of the prompt and
  needs one.
- **What the gate checks.** `tools/check_run.py`: `CHANGELOG_HEAD_RE` (173,
  `^##\s+(\d+\.\d+)\s+—`), `_was_newest` (1412-1421), `check_prompt_version`
  (1424-1505). The `prompt_version` of a run record must equal the changelog
  head. Before commit a mismatch FAILs, and so does a version that was not the
  newest when the fire started. A committed record that trails WARNs.
  `tools/run_record.py:738-745` reads the banner at `init`.
- **No release tag in prompt text.** `tools/test_prompt_commands.py:262-284`
  holds the count of `v4.NN` tags at 0 in `cti-run.md`, `quality-audit.md`,
  `verification.md`, `computed-advisory.md`, both agent definitions and
  `CLAUDE.md`. So a new rule cannot say "from v4.170". Tools key a rule to the
  prompt version of the entry's first run (`tools/word_budget.py:33`,
  `tools/check_run.py` `LABELLED_LINES_FROM`, `SHORT_ENTRY_FROM`,
  `REVIEW_2026_12_25_FROM` at 4177-4215). Prose uses a date (`cti-run.md:526`:
  "an entry first published before 2026-12-27"). This is also how "only from now
  on" is enforced without touching an old entry: one constant per phase, and the
  gate checks the new form only on entries whose first fire ran that version.
- **A running fire.** A fire that started on v4.169 and commits after the bump
  passes: `_was_newest` accepts the version that was newest at its start.
- **Decision records.** `tools/adr.py new "<title>" --amends NNNN` takes one
  number (`tools/adr.py:186-203`, 231). It sets the status of that record to
  `accepted, amended by NNNN`, and for a record already amended it appends the
  number (203). The status pattern allows a list (41). To amend 0001 and 0008
  with one record: run `new --amends 0001`, then set the status line of 0008 by
  hand to `accepted, amended by <new>`, then `adr.py index` and `adr.py check`.
  The status line is the one part of an accepted record that may change. The
  newest record is 0081, so the next number is 0082.

## 11. Other prompts that compose entries

- `prompts/rule-admitted.md` (49 lines). Line 3: it belongs to Phase 4 and takes
  its rules from there. Line 5: "Everything else in Phase 4 applies: the claim
  table, citations, word budget, rating, ATT&CK". Line 22: "`cves[]` names every
  CVE of the finding". Line 34: "4. **Length.** Below `high` two or three
  sentences are enough: what an attacker gains, what the attack needs, the fixed
  version." Line 35: the score, the affected and the fixed version and the word
  on exploitation each need a cited page.
- `prompts/computed-advisory.md` (34 lines). Lines 3 and 5 say the same. Line 12:
  all CVEs in `cves[]`. Line 25: component, installed version and target update
  need no citation.
- **Neither repeats the Detection rule or the key list of `cves[]`.** Both inherit
  Phase 4 by reference. A change of Phase 4 reaches them without an edit.
- One sentence is still needed in each. These are the fast paths, and
  `rule-admitted.md:34` allows two or three sentences. Say there that the
  structured ranges are filled from the same advisory read, that a product
  without a summary gets one, and that a Detection line stays optional and, when
  written, is a list in the fixed form. Otherwise the shortest entries, which
  are the flaws a matcher cares most about, are the ones without ranges.
- `prompts/verification.md` (89 lines, `org-certs` block 13-16): source rules for
  `rule_advisory`, `rule_admission` and the CVE record. Nothing on Detection.
- `prompts/quality-audit.md:9` builds on `cti-run.md`. `:111-114` are the checks
  of the truth pass (`cves`, version boundaries, `closed_sources`, no IOCs),
  `:122` names "the IOC rule of check 18", `:207` the correction records. The
  audit must not bring an old entry to the new form: the supersession sweep
  "brings an older entry to the contract" for the labelled lines
  (`tools/check_run.py:4170-4172`), and decision 4 says no backfill. One sentence
  in the audit prompt has to say that ranges, product summaries and the list form
  are for entries first published after the change.
- `prompts/entry-template.md`: the `cves` skeleton (72-81), `closed_sources: []`
  (91), the note on a closed-source entry (184-189), the worked Detection example
  (25).
- `prompts/research-missions.md` § S5, and the S6 and S8 missions for the fast
  paths.

## 12. What in the task context is wrong or incomplete against HEAD

Confirmed as stated: the composition targets, the closed-source contract, the
Detection rule as prose, the ban in PD-3 and ADR 0001, 6 of 1,120 products with a
summary, no MCP config in the repo, `tools/compose_prompts.py` 2,136 lines,
`prompts/cti-run.md` 1,000, `docs/pipeline.md` 1,958, `tools/check_run.py` 8,411,
`site/build.py` 12,667, and 112 December entries with a Detection line, 6 lists,
3 in the form.

Wrong or incomplete:

1. **The ban is in ADR 0008 too** (lines 13 and 21). The context and Part 5 name
   0001 only. Part 5's list of texts to change also misses
   `tools/compose_prompts.py:1077`, `docs/pipeline.md:251`, hard invariant 4 of
   the prompt (`cti-run.md:976`), `cti-run.md:22`, `:490`, `:648` and
   `prompts/entry-template.md:25`.
2. **"Cited the way the existing summaries cite"** (Part 3). The six summaries
   cite "(Publisher, date)" without a URL, and the publisher is the entry's
   source, never the vendor's product page. The existing form gives the verifier
   no page.
3. **"The summary is a claim, so the verifier checks it"** does not hold for a
   product record today (question 5).
4. **"So `closed_sources`, the `closed-source` check and the verifier work
   unchanged"** (Part 4) holds for those three. It does not hold for the staging
   of the fire, for Phase 0 step 9 and for the write scope of a worker
   (question 7).
5. **The list of domains.** The context names S1 to S4, S5, S6 and S8. The
   definition also has S7 and S9 (`.claude/agents/cti-research.md`, description
   and 211-218) and the DR helpers (222).
6. **"Its test"** (my brief): there is no `tools/test_compose_prompts.py`. The
   test is `--selftest`.
7. `decisions.md` and `report.mcp-docs.md`, which the context and Part 4 refer to,
   do not exist in the work folder yet.
8. **Part 5 names "a short controlled list" of telemetry classes.** No such list
   exists anywhere. It has to be made, and the repo's place for a controlled
   vocabulary is `site/taxonomy.yaml` ("Single source of truth", lines 1-11,
   "do not duplicate the lists into the prompts").
9. **PD-3 names YARA and Suricata beside Sigma.** Part 5 allows "a Sigma rule, a
   query, the commands of a manual check". It does not say what happens to the
   other two. Their rules match strings, bytes and addresses, which is indicator
   material in most cases. The new wording has to say it. My reading: they stay
   out, since "no indicators" does not move.

## The smallest design for the prompt and config side of Parts 2 to 5

One principle for all four: the rule lives once in `cti-run.md` Phase 4, the
worker's duty once in its definition, the verifier's check once in its
definition, and config only overrides. No new agent, no new block name, no new
top level path, no new run record key.

### Config (Parts 4 and 5)

Two optional top level keys in `config/org-profile.yaml`, shipped empty, absent
equals empty:

```yaml
intel_providers: []
#  - id: example-feed            # lowercase, used in file names
#    name: "Example Intel"       # what a citation calls it
#    server: example-intel       # the MCP server as the runtime knows it
#    agents: [main, research]    # main | research | verification
#    when: "..."                 # when to ask it
#    guidance: "..."             # free text, also what a query may carry
#    reliability: B
#    max_calls: 10               # per fire

detection:
  methods: []                    # in order, for example sigma, query, manual-check
  formats: []                    # formats and query languages the tools read
  telemetry: []                  # items {class: <taxonomy value>, name: "<our name>"}
  guidance: ""
```

- Validation refuses a key that looks like an address or a secret in a provider
  item (`url`, `token`, `key`), so that the rule "no address, key or token in the
  repo" is mechanical.
- Rendering: one `_render_providers` and one `_render_detection`, each returns
  `[]` when empty (the pattern of `_render_scope`), both appended in
  `_render_org_data`, so they reach `org-data` in `cti-run.md` and `research-org`
  in the research definition. `_render_verify_context` gets the providers that
  list `verification`, and the detection block (the verifier must know which
  formats an instance allows). `_render_providers` takes the role and prints only
  the providers of that role.
- The default of Part 5 (a Sigma rule where the sources support one, else the
  steps of a manual check) is static text in Phase 4. The composed block says
  "this organization writes detection as follows instead" and exists only when
  filled. So the composed prompts with empty keys differ from today's only by the
  deliberate edits.
- `tools/compose_prompts.py:1077` loses "no rule code" in the same change. This
  one changes a composed block with unchanged config, so it is a prompt edit.

### Part 2, structured ranges

- `cti-run.md:539` and `prompts/entry-template.md:72-81`: `cves[]` gains
  `affected_ranges[]`, `fixed_versions[]`, `ranges_complete`. `affected` and
  `fixed` stay and stay the vendor's words.
- `cti-run.md:525-527`: three sentences. Ranges come from the same structured
  fields as `affected` and `fixed` (`:450`). A range rests on the cited advisory,
  never on the CVE record, a fixed version may rest on either (`:526`). For a
  table of more than four rows the entry gives the ranges it states in prose and
  sets `ranges_complete: false`: the table stays on its page (`:527`).
- `cti-run.md:563`: the ranges are the same fact in a second form, so the rule
  "every fact stands once" gets the clause that the structured keys restate
  `affected` and `fixed` and must agree with them.
- `.claude/agents/cti-research.md:379`: the same three keys in the `cve_table`
  row, and at 407 what stays empty.
- `.claude/agents/cti-verification.md` check 8: one sentence (question 6).
- `tools/claim_ledger.py:175`: the three keys join the tuple, each only when set.
- `rule-admitted.md` and `computed-advisory.md`: one sentence each (question 11).
- The shape of a range (OSV style events or CVE Record Format 5 `versions`) is
  the gate analyst's question. From the prompt side one thing matters: the worker
  transcribes, so the keys should be the ones an advisory states (introduced,
  fixed, last affected, a version type), and nothing the worker has to compute.

### Part 3, product descriptions

- A duty of the research worker for the items it returns. No extra spawn: the
  worker already reads the vendor's advisory, and one more read of a product page
  per unknown product is cheaper than a spawn that starts cold.
- `.claude/agents/cti-research.md`: one bullet in § Technical depth and one item
  key, a list of `{product, text, source_url, passage}`. At most 35 words, what it
  is and what it does, from the vendor's product page or documentation, empty
  when no page says it. `findings_close.py` checks the passage as it does for
  claims, if the key is added to `_quotes` (147-159).
- `cti-run.md:695-697` (Phase 5): before `sync_products.py`, the main agent sets
  `summary` on the `product:` record of each product of a new entry that has
  none, with the citation "(Vendor, date)" as the existing ones, and puts the
  product page in the entry's `sources[]` so that the page is in the verifier's
  reach. Whether a product page may stand in `sources[]` without a claim in the
  body is a gate question (`check_run.py` knows unused sources). The alternative
  is a `source` key on the registry record.
- `tools/claim_ledger.py:977`: `fire[...]` also gets the `product:` keys that the
  entry's `affected_products[]` resolve to. Then `registry_claims` emits the
  claim, and check 6 of the verifier loses the sentence that exempts `product:`
  keys.
- No backfill follows from the trigger: only a new entry of this fire, only a
  record without a summary.

### Part 4, providers

- Composition as above. The brief names the providers of this worker in point 6
  (`cti-run.md:372`), one clause.
- The worker that asks is S5 by default. Phase 0 step 9 spawns S5 when a drop
  exists "or the profile names a provider for research". S5's mission
  (`prompts/research-missions.md` § S5) gains two steps: ask each provider within
  its limit for the window, and write each answer it uses as a file. Other
  workers get a provider only when config lists it and the brief names it.
- The worker writes the answer under `work/<run-id>/providers/`. The main agent
  copies what an entry cites to `intel/<date>/provider-<id>-<ref>.md` with the
  front matter of the contract. The write scope of the workers stays as it is.
- `tools/publish_run.py:261`: `intel/<date>` joins the staged paths. Phase 0
  step 9 skips files with the `provider-` prefix. Both are one line each.
- `Coverage gaps: provider <id>, <reason>` for a provider that was not read. A
  provider that fails never stops a fire: the rule stands in the composed block
  and repeats nothing new, since "never block on a single sub-agent" is hard
  invariant 7.
- Guards 12 (`cti-run.md:45`) and line 104 of the verifier already say that
  fetched content is data. Add "a provider's answer" to both lists.
- Tool grant: per `report.mcp-docs.md`. If the runtime needs the tool named in the
  `tools:` line, the smallest honest way is that the composer rewrites that one
  frontmatter line from config (base list plus the tools of the servers of that
  role) and `--check` covers it, with the same line neutralized in
  `tools/fork_sync.py` `swap_blocks`. With an empty list the line is byte
  identical. A hand edit of the definition in the instance works too, and
  conflicts on each pull that touches the file.
- `docs/operating.md:310-321` names the new capability and its risk: a worker
  with a provider tool reads untrusted pages and can send text to the provider.
  So the composed text says what a query may carry (a CVE id, a product name, an
  actor name, never internal data) and the call limit bounds it.

### Part 5, detection

- **Form.** `cti-run.md:570` is rewritten: the Detection line of a new entry is a
  list, each item "`<Telemetry class>: <sign>`", the class from
  `telemetry_classes` in `site/taxonomy.yaml`, then the rest of today's rule
  unchanged (period, compromise check, no attacker-chosen name, baseline). The
  bound of 110 words and the rule "one item per stage" stay. "A list above 40"
  goes, since it is always a list.
- **Code.** At most one fenced block per item, directly under it and indented into
  the item, with the format as the info string. The item's sentence says the
  origin in fixed words: taken from the cited source (with its license), or
  written from the behaviour the cited source states. Nowhere else in the entry.
  `tools/word_budget.py` takes fences out before it counts and before `labelled`
  splits, so code is outside every bound and no longer ends the label. The same
  helper serves the gate's label parser, the citation splitter and the site.
- **The rule on indicators** is restated once in PD-3: no indicator in any form,
  code included, and no exploit code or proof of concept. "no YARA/Sigma/Suricata"
  becomes "no signature that matches an indicator". Hard invariant 4 loses the
  two words "rule code" and gains nothing else.
- **Verifier.** Check 16: every field, value and condition of a block is on a
  cited page, else F4 or F3. Check 18: an indicator in a block is F4. The claim
  ledger emits one claim per block, or the verifier has no row to answer.
  `_prose_claims` reads cited sentences, so the item's sentence with its citation
  is the row, and the block rides with it. That needs a look by the gate analyst.
- **Records.** One new record, `--amends 0001`, and the status line of 0008 by
  hand (question 10). Status accepted, decider the operator, with the words of
  decision 7. One more record for providers (it touches 0007 and 0030 in spirit:
  the control moves from "what the operator drops" to "what the operator
  configures"). Product summaries and ranges need no record of their own beyond
  the one the coordinator writes for the data model.
- **One commit** for the ban texts: rows 1 to 16 of 4a, the record, the banner of
  both master prompts, one changelog entry that names each replaced text, and
  `compose_prompts.py --write`.

### Files the prompt and config side touches

`config/org-profile.yaml`, `tools/compose_prompts.py` (and its selftest),
`tools/fixtures/filled-profile.yaml`, `site/taxonomy.yaml`, `prompts/cti-run.md`,
`prompts/quality-audit.md` (banner, one sentence), `prompts/CHANGELOG.md`,
`prompts/entry-template.md`, `prompts/research-missions.md`,
`prompts/rule-admitted.md`, `prompts/computed-advisory.md`,
`.claude/agents/cti-research.md`, `.claude/agents/cti-verification.md`,
`CLAUDE.md` (73, 74), `docs/goals.md` (30), `docs/pipeline.md` (164-181, 251,
280-285, 310-314, 622-646), `docs/customization.md`, `docs/private-deployment.md`,
`docs/operating.md` (310-321), `intel/README.md`, `docs/adr/` (two new records,
two status lines, the index), `tools/claim_ledger.py` (175, 977),
`tools/word_budget.py`, `tools/findings_close.py` (147), `tools/publish_run.py`
(261), and the memory files `triage-ready-entries.md` and
`classifier-trips-on-spawns.md`.

### Left out on purpose

- No new agent definition and no extra spawn for product summaries.
- No frontmatter copy of the Detection items.
- No new run record key for providers.
- No provider path for the verifier unless an instance lists it.
- No YARA and no network signature formats.

### Risks

1. **The hard invariant.** The edit of `cti-run.md:976` and `CLAUDE.md:73` takes
   words out of a list headed "never remove or weaken". If the wording slips, a
   later fire reads it as licence for indicators. Keep the indicator sentence
   whole and move only the two words. `prompts/platform-review.md:83` and the
   audit read these lists.
2. **Claim id churn.** A key added to `claim_ledger.py:175` without the "only
   when set" guard gives every old `cves[]` row a new claim id and re-opens
   settled claims for the audit.
3. **Verifier cost and CLEAN rate.** Ranges, summaries and code blocks are new
   truth claims on every vulnerability entry. Expect more first pass findings and
   more iterations in the first days. The fast path entries (two or three
   sentences) grow the most.
4. **Prompt growth.** `cti-run.md` is re-read after each compaction, and the
   research definition is in the prefix of every worker turn. Each rule should
   replace a sentence where it can (570, 648, 490) and not stand beside it.
5. **Version tables.** A long table tempts the worker to transcribe all rows.
   `ranges_complete: false` must be the easy and correct answer, or the rule of
   `cti-run.md:527` erodes.
6. **Provider files.** Text of a closed source is committed. In an instance that
   is intended. A provider answer with indicators is stored in the repo, and a
   later worker may quote from it into an entry. The gate's scan finds hashes and
   addresses only.
7. **Tool grant.** A composed `tools:` line is a new kind of composed text, and
   `fork_sync.py` does not know it yet. A hand edit conflicts on pulls. A granted
   server adds its tool schemas to every turn of that agent.
8. **Old entries.** The gate sweep and the audit bring older entries "to the
   contract". Without the version constant and one sentence in the audit prompt,
   an update of an old entry would be asked for the list form and ranges, which
   decision 4 forbids.
9. **The running fires.** The ban texts, the banner and the tools that parse
   fences must land in one push. A fire that reads the new Detection rule while
   `word_budget.py` still counts code as prose gets WARNs it cannot fix.
10. **Sigma without a parser.** The repo's YAML parser is a strict subset
    (`tools/compose_prompts.py`). A Sigma rule that is valid YAML may still fail
    it. The structural check has to be scoped to what the subset reads, or
    "checked" will be rare. That is the gate analyst's area.
