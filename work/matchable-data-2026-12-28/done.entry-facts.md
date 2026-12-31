# Done: stream `entry-facts` (Parts 2 and 3, prompt and gate side)

2026-12-31. Branch `claude/steady-heron-r7m2`, nothing committed, pushed, stashed
or reset. Parts 2 and 3 are built as the brief asks. Prompt version v4.172. No
decision record was written.

## Files changed

| File | What |
|---|---|
| `site/content_model.py` | `RANGE_ROW_KEYS`, `RANGE_ITEM_KEYS`, `has_range_keys()`, `range_defects()`, called from `validate_entry`. The comment on product summaries in `validate_registry` |
| `tools/check_run.py` | `STRUCTURED_VERSIONS_FROM = (4, 172)`, `check_structured_versions`, `_structured_versions`, the new versions in `_field_version_texts` and `check_field_tokens`, the IOC exemption, `PRODUCT_SUMMARY_WORDS`, `product_summary_defects`, `check_product_summaries`, calls in run scope and `--all` |
| `tools/entry_record.py` | `RANGES_SINCE = (4, 172)`, `ranges_backfill()`, the refusal in `add`, `amend` and `apply`, one line in `outline` |
| `tools/claim_ledger.py` | the three keys in the claim of their row, the product summary claim with its page, product keys of new entries in the fire's keys |
| `tools/sync_products.py` | keeps and writes `summary_source` |
| `tools/findings_close.py` | `product_summaries` rows: passage on the cached page, the four fields, 35 words |
| `tools/lookup.py` | the three keys in `--json` rows that have them |
| `tools/test_check_run.py` (5 tests), `test_claim_ledger.py` (2), `test_entry_record.py` (1), `test_sync_products.py` (1), `test_findings_close.py` (1), `test_lookup.py` (1) | |
| `prompts/cti-run.md`, `quality-audit.md`, `platform-review.md`, `architecture-challenge.md` | banner v4.172, the texts below |
| `prompts/entry-template.md`, `rule-admitted.md`, `computed-advisory.md` | the texts below |
| `prompts/CHANGELOG.md` | entry 4.172 |
| `.claude/agents/cti-research.md`, `.claude/agents/cti-verification.md` | the texts below, edited with the file edit tool. `compose_prompts.py --write` changed nothing |
| `docs/pipeline.md` | six exact replacements: the YAML subset sentence, the `cves:` block, § Field semantics (`cves[]`), § Products (two places), the gate list |
| `.claude/memory/product-entities.md` | four lines on the summary and on `sync_products.py` |

Not touched: `entries/`, `runs/`, `retros/`, `state/`, `entities/registry.yaml`,
`site/` apart from `content_model.py`, `tools/vuln*.py`, `tools/merge_state.py`,
`CLAUDE.md`, `prompts/research-missions.md` (no mission names the worker's item
keys), `prompts/check-run-fixes.md` (each new message carries its fix).

## Prompt texts, old and new

| Where | Old | New |
|---|---|---|
| `cti-run.md`, Phase 2 item 4 | "`affected` and `fixed` come from structured fields (…)" | "`affected` and `fixed`, and the ranges of the row beside them, come from structured fields (…)" |
| `cti-run.md`, Phase 4, "Version boundaries" | "… `cves[].affected` / `fixed` carry the same strings." | "… carry the same strings, and each row of a new entry carries the same boundaries as data, transcribed from the cited page and never computed: `affected_ranges` (one item per range: `product`, a name of `affected_products[]` as it is written there, `introduced`, which is `"0"` from the first version, and then `fixed`, the first version without the flaw, or `last_affected`, the last version with it, never both, and neither while the range is open), `fixed_versions` (every first fixed version, once) and `ranges_complete` (`true` when the ranges hold everything the cited page says about affected versions, `false` when a range is missing, cut or bound to a condition). Every version is one quoted string as the page prints it (`"42.10"`: unquoted it is read as the number 42.1). What no cited page states stays empty: `affected_ranges: []`, `fixed_versions: []`, `ranges_complete: false`. A condition, "no fix planned" and every other word stay in `affected` and `fixed`. A range rests on a cited advisory, never on the CVE record, and a fixed version may rest on either." |
| `cti-run.md`, "A version table stays on its page" | "… never with a longer list. Every restatement of a table …" | "… never with a longer list. The row's `affected_ranges` then hold the ranges the entry states, with `ranges_complete: false`. Every restatement of a table …" |
| `cti-run.md`, § Writing an entry file | "`cves[]` (id, cvss, cvss_version, type, vector, auth, status, affected, fixed)" | the same list plus "affected_ranges, fixed_versions, ranges_complete" |
| `cti-run.md`, gate pitfalls | "(the IOC scan exempts it only when the entry's `cves[].affected`/`fixed` carry the same string)" | "(the IOC scan exempts it only when a `cves[]` row of the entry carries the same string in `affected`, `fixed` or its structured versions)" |
| `cti-run.md`, "Every fact stands once" | "Versions, scores and exploitation status stand in `cves[]`, steps in `actions[]`." | the same, plus "The structured versions of a row say what its `affected` and `fixed` say, in a second form for a machine, and never anything else." |
| `cti-run.md`, § Updating an existing entry, step 3 | ends "… for every CVE the entry carries." | plus "A row that carries `affected_ranges`, `fixed_versions` and `ranges_complete` keeps them in step with its `affected` and `fixed` (`fields: [cves]`, the `outline` names such rows), and a row of an older entry never gets them: the tool and the gate refuse it." |
| `cti-run.md`, Phase 5, § `entities/registry.yaml` | ends "Then `python3 tools/sync_products.py` upserts one `product:` record per new `affected_products[]` name (idempotent, preserves curated fields)." | plus "**Say what each product is.** For every product of this fire's new entries whose record has no `summary` (the gate's `product-summary` note lists them), take the `product_summaries` row a research item returned for it, or read the vendor's product page or documentation yourself, and write two keys on the record with an `Edit`: `summary`, what the product is and what it does in one or two plain sentences of at most 35 words, no marketing words, closed with "(Publisher, YYYY-MM-DD)" (the page's date, today's where it prints none), and `summary_source`, the address of that page. One source is enough. Where no page of the vendor says what the product is, the summary stays empty and is never written from the name. A record that has a summary keeps it, and no product of an older entry gets one. The summary is a claim: the ledger hands it to the verifier with its page." |
| `entry-template.md`, vulnerability skeleton | `affected` and `fixed` close the row | six lines after them: `affected_ranges` with one range, `fixed_versions`, `ranges_complete`, each with its comment |
| `rule-admitted.md` item 4 | "… the fixed version." | plus "The rows of a new entry carry their structured versions all the same (`affected_ranges`, `fixed_versions`, `ranges_complete` from the cited advisory, or `[]`, `[]` and `false`), and each of its products without a summary gets one in Phase 5." |
| `computed-advisory.md` item 4 | ends "… cite the record for that one fact (…)." | plus "The rows of a new entry carry their structured versions like every entry, and its products get their summary in Phase 5. A range may be taken from the CVE's facts line (`python3 tools/vuln.py status <CVE>`) where the vendor's page you cite states the same boundary, and stays out where it does not." |
| `quality-audit.md`, improvements | "… and an older entry's Detection paragraph is never rewritten into the list form of newer entries for the form alone." | "… and an older entry is never brought to the form of newer ones for the form alone: its Detection paragraph stays a paragraph, its `cves[]` rows get no `affected_ranges`, `fixed_versions` or `ranges_complete` (an entry that has them keeps them right), and no product gets a summary because an older entry names it." |
| `cti-research.md`, `cve_table` | `{cve, product, cvss, cvss_version, kev, exploited, affected, fixed, type, vector, auth, source}` | the three keys after `fixed`, and four sentences: what each holds, one quoted string per version, the advisory and never the CVE record, what stays empty, a table of more than four rows |
| `cti-research.md`, item example | `affected_products: […]` | plus the line `product_summaries: []  # { product, text, source_url, passage }` |
| `cti-research.md`, § Technical depth | "**Affected and fixed versions** … never rounded." | "… never rounded, and the same boundaries as ranges in the `cve_table`." A new bullet "**What the product is**": for a name of a `novelty: new` item that the store has no summary for (`coverage_lookup.py entity`), one row with text, the vendor's page and the literal passage, at most 35 words, no row where no page says it |
| `cti-verification.md`, scope description | registry rows "judged against the cited pages of the entry it is bound to" | plus "and what a `product:` record says its product is against the page in the row's `urls`, the record's `summary_source`" |
| `cti-verification.md`, check 6 | "A `product:` key is no finding when it is missing from `entities`: …" | kept, plus: the record's summary is a claim, F4 for a clause the page does not carry and for a marketing word, F3 for a contradiction, F5 for a product summary without a page |
| `cti-verification.md`, check 8 | "`cves[].affected` / `fixed` must match the prose." | plus: the three keys are part of the row's one claim, F3 or F4 per range and fixed version, an empty list is no finding, `ranges_complete: true` over a page that names more is F3, a range on the CVE record alone is F6 |

The verifier had no sentence that exempts a product summary. The one sentence on
`product:` is about a key missing from `entities`, which stays true, so it stays.

## Decisions and where each stands

- **D10** three keys in the row. Shape: `content_model.range_defects` (gate, `--all`
  and the site build through `validate_entry`). Source rule: `field-tokens`
  (WARN, as for `affected` and `fixed` today). One claim per row:
  `claim_ledger._field_claims`. Prompt: Phase 4 "Version boundaries".
- **D11** version cut. `check_run.STRUCTURED_VERSIONS_FROM = (4, 172)`, read
  through `_short_entry_ids` from the entry's first fire, and
  `entry_record.RANGES_SINCE`, held in step by
  `test_structured_versions_start_with_the_prompt_that_states_them`. Must-rule:
  `check_structured_versions`, run scope only. Shape checks have no cut.
- **D12** `summary_source`. `sync_products.py` keeps it. Gate:
  `check_product_summaries`. Ledger: `registry_claims` puts the address into
  `urls`, and `build` binds the claim through `affected_products[]` of the fire's
  new entries. Worker: `product_summaries`, checked by `findings_close.py`.

## Last lines of each command

```
python3 tools/test_check_run.py              131/131 passed
python3 tools/test_claim_ledger.py           73/73 passed
python3 tools/test_entry_record.py           46/46 passed
python3 tools/test_sync_products.py          9/9 passed
python3 tools/test_word_budget.py            16/16 passed
python3 tools/test_findings_close.py         14/14 passed
python3 tools/test_lookup.py                 14/14 passed
python3 tools/compose_prompts.py --check     in-sync (all four files)
python3 tools/compose_prompts.py --selftest  selftest: PASS (0 failure(s))
python3 tools/test_prompt_commands.py        8/8 passed
python3 tools/test_fork_sync.py              29/29 passed
python3 tools/adr.py check                   84 records, 0 problems
python3 site/test_build.py                   All tests passed.
python3 tools/check_run.py --all             summary: 38 pass · 1 warn · 1 fail · 16 acknowledged
```

The one failure of `--all` is not in a file of this stream. `test_filled_profile.py`
ends 53/54: it runs every suite in a filled copy without entries, and there the
site stream's new test in `site/test_build.py` fails ("0 entries on file read as
before the list form, 0 are of it: got ([], False), want ([], True)"). In the real
tree `python3 site/test_build.py` passes. `test_vuln_known.py` and
`test_vuln_rows.py` no longer fail. The one warning is main's own (the duration
of the audit run `2026-12-27T1406Z-audit`). The store itself: 0 fail, and
`product-summary` passes with "0 product summaries with a source, each in form".

My own first run of `--all` failed on one of my tests for the same reason (it
asked for more than 1,500 rows, and the filled copy has none). I took the count
out, and the suite passes in both trees.

## Proof for the entries on file

The tools of `HEAD` (`c7a6be974`, `git archive HEAD tools site config sources
prompts attack` in the scratch folder) and the tools of this tree read the same
store, 1,358 entries. Five dumps, each compared with `cmp`, all identical:

| What | Size | sha256 |
|---|---|---|
| `claim_ledger.entry_claims` (id, entry, surface, kind, text, urls, covered) | 36,454 claims | `285cf42c…1f47` |
| `content_model.validate_entry` with the real taxonomy and registry | 0 entries with an error, both sides | `d2c67454…66c6` |
| `check_run._field_version_texts` (what `field-tokens` reads) | 5,807 fields | `62bc7d08…11c5` |
| `entry_record.outline` | 1,358 outlines | `67329169…be9c` |
| the `cves` rows of `lookup --json` | | `bcf81adf…75cb` |

No entry carries one of the three keys, and no row of the store has a key that
looks like one (1,769 rows). No product record has `summary_source`, so the six
summaries on file are not judged: `product-summary` passes on the real registry.
`sync_products.py` old and new render the same block, byte for byte.

## What the site stream needs

Keys of a `cves[]` row, present only on entries of v4.172 or later:
`affected_ranges` (list of `{product, introduced, fixed | last_affected, scheme?}`),
`fixed_versions` (list of text), `ranges_complete` (boolean). A row without the
keys says nothing. `content_model.has_range_keys(row)` tells the two apart, and
`content_model.RANGE_ROW_KEYS` and `RANGE_ITEM_KEYS` name the keys.

```yaml
cves:
  - id: CVE-2026-0001
    affected: "All before 41.3, plus 42.0 and 42.1"
    fixed: "42.2 and 41.3"
    affected_ranges:
      - product: "Pexip Infinity"     # resolve with content_model.product_key, as for affected_products[]
        introduced: "0"
        fixed: "41.3"
      - product: "Pexip Infinity"
        introduced: "42.0"
        last_affected: "42.1"
    fixed_versions: ["41.3", "42.2"]
    ranges_complete: true
```

A range may have `introduced` alone (open, no fix yet). `"0"` is the first
version. Versions are text and nothing compared them.

```yaml
  - key: "product:example-server"
    type: product
    name: Example Server
    aliases: []
    summary: "Application server of Example Corp that runs business applications (Example Corp, 2026-12-31)."
    summary_source: "https://vendor.example/products/example-server"
    first_seen: 2026-12-31
```

`summary_source` stands only beside a summary a fire wrote from now on. The six
on file have none.

## Not done, not proven

- **No fire has written the keys or a summary.** Tests cover the parser, the gate,
  the ledger and the tools on fixtures only.
- **The source rule is a warning,** as `field-tokens` is for `affected` and `fixed`
  today, and it is silent where a cited page is unreadable. It cannot see whether a
  range rests on the advisory or on the CVE record. Both are the verifier's.
- **The must-rule runs in run scope only,** not on `--all`, like the Detection form.
- **The backfill refusal compares with `HEAD`.** A fire that commits in the middle
  of its run and then adds the keys to an older entry passes.
- **`python3 tools/sync_products.py --check` reports drift** on this tree, with the
  tool of `HEAD` as with mine (the same block from both). The registry was not in
  sync before I started. I did not run the sync: the brief forbids a change of a
  registry record.
- The site side (finding page, data files, export of ranges and summaries).

## Design choices to confirm

1. **`introduced` is required on a range,** and a range may have no end. So "all
   before 41.3" is `introduced: "0"`, `fixed: "41.3"`, and "42.0 and later, no fix"
   is `introduced: "42.0"` alone. The brief did not say either.
2. **A version that is words FAILs** (`"42.2 and 41.3"`, `"no fix planned"`, an
   operator, a comma). The brief asked only for quoted text. Without it a range in
   words passes as a version.
3. **A near miss of a key name FAILs by pattern:** a row key that holds `range`,
   `complete`, `affected_`/`fixed_` or `affected_version`/`fixed_version`. The keys
   on file (`note`, `cvss_note`, `status_note`, `epss`) pass.
4. **The closing "(Publisher, YYYY-MM-DD)" is checked** on a record with
   `summary_source`. A vendor's product page often prints no date, so the prompt
   says: the page's date, today's where it prints none.
5. **A marketing word is F4, also where the vendor's page uses it.** The brief said
   "a finding". F11 would not block a CLEAN verdict.
6. **The main agent may read the vendor's page itself** when no worker row came
   back. The brief names the worker as the one who returns it.
7. **An older entry may not get the keys at all** (tool and gate refuse), read from
   "an entry that has them or is new enough". Before, nothing stopped it.
8. **The product page is kept out of the entry's pool of pages** in the ledger, so
   that no uncited claim of the entry is pointed at it (D12 rejected the product
   page in `sources[]`).

## Open questions

- Is a decision record wanted after all? `docs/adr/README.md` asks for one when a
  change creates or reverses a decision. I read D10 to D12 as extensions inside
  0048 and 0084, as the brief does, and the changelog says so. One point is new
  ground and has no record: a fire now writes product summaries as a duty, where
  `docs/pipeline.md` said "no summary unless an operator writes one".
- `CLAUDE.md` does not name the new keys. Another implementer holds that file.
