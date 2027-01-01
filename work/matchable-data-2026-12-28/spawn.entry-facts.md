# Brief: stream `entry-facts`, structured versions and product descriptions on new entries (Parts 2 and 3, prompt and gate side)

You implement one stream of a larger change in the repo at
`/Users/galdor/Local/ctipilot`, on the branch that is checked out. A coordinator
integrates and commits. You do not commit, push, stash, reset or switch branches.
Scratch goes into one folder from `mktemp -d "$TMPDIR/ctipilot-XXXXXX"`, and you
delete nothing outside it.

## Read first

1. `work/matchable-data-2026-12-28/task.context.md` (goal, operator decisions,
   repo rules) and `task.parts.md` § Part 2 and § Part 3.
2. `work/matchable-data-2026-12-28/decisions.md`, D10, D11 and D12, and the
   section on numbers (your prompt version is v4.172).
3. `work/matchable-data-2026-12-28/report.gap-gate.md`: § 1 (`cves[]` today), § 5
   (products), § 6, § 7, § 9, and the design sections "Part 2" and "Part 3".
4. `work/matchable-data-2026-12-28/report.gap-prompts.md`: § 3, § 5, § 6, § 10,
   § 11, and the design sections "Part 2" and "Part 3".
5. `work/matchable-data-2026-12-28/done.detect.md`: the stream before you edited
   the same files (the run prompt, the gate, the ledger, both agent definitions)
   and set the pattern for "only new entries": one version constant in the gate,
   held in step with the ledger by a test. Follow it.
6. `.claude/rules/prompt-editing.md`, the decision records 0043, 0048, 0055, 0056,
   0011 and `docs/adr/0084-the-facts-of-a-cve-stand-in-a-store-beside-the-rows.md`
   (the range keys of a CVE's facts line, which your keys repeat).

Read `prompts/cti-run.md` by section (`python3 tools/prompt_section.py cti-run
"<heading>"`), `tools/check_run.py` and `docs/pipeline.md` by search, never whole,
and `prompts/CHANGELOG.md` only at its top.

## Goal

A later project matches an inventory against this store with a product, a version
and a range. An entry holds the affected and fixed versions as free text today,
and a product name often says nothing. For entries created from now on, the
versions also stand as data, and every product an entry names gets one or two
plain sentences that say what it is. Entries on file never change.

## Part 2: structured versions (D10)

Each row of `cves[]` of a new entry carries, beside `affected` and `fixed`, which
stay as the reader's text:

```yaml
affected_ranges:                 # [] when no cited page states a clear range
  - product: "Example Server"    # one of the entry's affected_products[], verbatim
    introduced: "0"              # "0" means from the first version
    fixed: "41.3"                # first version without the flaw, or
  - product: "Example Server"
    introduced: "42.0"
    last_affected: "42.1"        # last version with it. Never both
fixed_versions: ["41.3", "42.2"] # [] when none is stated
ranges_complete: true            # false when a range is missing, cut or conditional
```

- `scheme` is optional on a range, as in a facts line.
- The research worker transcribes these from the cited page into its item (the
  `cve_table` of `.claude/agents/cti-research.md`), and computes nothing. A range
  rests on the cited advisory, never on the CVE record. A fixed version may rest
  on either (record 0055). A long version table stays on its page: the entry
  gives the ranges it states and sets `ranges_complete: false`.
- An unknown value stays empty. A structured claim without a source is a failed
  check: the gate's token check finds every version of the new keys on the cited
  pages, as it does for the versions of `affected` and `fixed` today, and the
  verifier checks the keys against those pages (its check on `cves[]`).
- **Gate, shape, wherever the keys appear:** the three keys come together;
  `affected_ranges` is a list of mappings with known keys only; `product` is one
  of `affected_products[]`; every version is quoted text, and a YAML number FAILs
  (`42.10` read as `42.1` is silent data loss), in the content model so that the
  site build sees it too; never both `fixed` and `last_affected`;
  `ranges_complete` is a boolean, and `true` needs at least one range; a key that
  looks like one of the three and is not FAILs.
- **Gate, must-rule for new entries only (D11):** each `cves[]` row of an entry of
  a fire at or above your version carries `ranges_complete`. An update of an older
  entry is never asked for it, and the audit prompt says so in one sentence.
- **Ledger:** the three keys join the claim of their row in
  `tools/claim_ledger.py`, each only when set, so that no claim id of an entry on
  file moves. One claim per row, not one per range.
- `tools/lookup.py --json` carries the keys. `tools/entry_record.py` lets a later
  fire add or change them on an entry that has them or is new enough (see
  `report.gap-gate.md` § 7).
- `prompts/rule-admitted.md` and `prompts/computed-advisory.md` repeat rules of
  Phase 4: give each the one sentence it needs. A computed advisory may take its
  ranges from the facts line of its CVE where the vendor's page states the same.

## Part 3: what a product is (D12)

- When a fire creates an entry, every product of its `affected_products[]` whose
  `product:` record has no `summary` gets one: what the product is and what it
  does, one or two plain sentences, at most 35 words without the closing
  citation, no marketing words. The source is the vendor's own product page or
  documentation. One source is enough. When no page says what it is, the summary
  stays empty and is never guessed from the name.
- The research worker returns it with its items: the product, the text, the
  address of the page and the passage it rests on (`.claude/agents/cti-research.md`,
  and `tools/findings_close.py` checks the passage as it does for claims). No new
  spawn and no new agent.
- The main agent writes `summary` and a new key `summary_source` (the address) on
  the `product:` record in Phase 5. The summary keeps the closing "(Publisher,
  YYYY-MM-DD)" of the six on file. `tools/sync_products.py` keeps exactly six keys
  on a record today and would drop the new one: teach it, with a test that
  curated fields survive a sync.
- **Gate:** a product record with `summary_source` has an http or https address
  and a summary of at most 35 words. A summary that this fire wrote (found by
  comparing the registry with `main`, as `report.gap-gate.md` § 5 describes) needs
  `summary_source`. The gate prints as a note, never as a warning, the products
  of this fire's new entries that still have no summary. An empty summary stays
  legal. No record on file may fail or warn.
- **Verifier:** the summary is a claim. The ledger gives it to the verifier with
  the address, bound to the fire through the products of its new entries, and the
  verifier definition loses the sentence that exempts `product:` records, if it
  has one. An unsupported or promotional summary is a finding.
- No backfill: only a product of a new entry of this fire, only a record without
  a summary.

## Texts, versioning

One pass over `prompts/cti-run.md` (Phase 4 `cves[]`, Phase 5 products),
`prompts/entry-template.md`, `prompts/research-missions.md` if a mission names the
worker's item keys, both agent definitions, `prompts/quality-audit.md`,
`docs/pipeline.md` (the entry schema, the registry section on products). Replace a
sentence where you can and do not add one beside it. Banner to v4.172 in every
bannered prompt, one changelog entry that names what it replaces, no release tag
in prompt text, then `python3 tools/compose_prompts.py --write`. No decision
record: D10 to D12 extend the data model inside records 0048 and 0084, and the
changelog entry says so. If you think a record is required by
`docs/adr/README.md`, say so in your report and do not write one.

The two agent definitions cannot be replaced by git in this sandbox, only edited
in place. Edit them with your file edit tool, never with a shell command.

## Out of scope

- Anything under `site/` except `site/content_model.py` (the shape check). The
  export of ranges and summaries, the finding page and the data files are a later
  stream's.
- `tools/vuln*.py`, `tools/merge_state.py`: under review now.
- `site/build.py`, `site/reader_view.py`, `site/components.py`: another
  implementer edits them now.
- Intel providers, detection: other streams. Do not change the Detection rules.
- Any change under `entries/`, `runs/`, `retros/`, `state/`, and no change to a
  record of `entities/registry.yaml` (your tests use fixtures).

## Commands that must pass

```
python3 tools/test_check_run.py; python3 tools/test_claim_ledger.py; python3 tools/test_entry_record.py
python3 tools/test_sync_products.py; python3 tools/test_word_budget.py
python3 tools/compose_prompts.py --check; python3 tools/compose_prompts.py --selftest
python3 tools/test_prompt_commands.py; python3 tools/test_fork_sync.py; python3 tools/adr.py check
python3 site/test_build.py       # another stream edits the site now: a failure in its files is not yours, say which
python3 tools/check_run.py --all # one warning about the duration of the audit run 2026-12-27T1406Z is main's own
```

Prove that no claim id and no gate result of an entry on file moves: compare the
ledger over all entries before and after, with copies of the old tools from
`git show HEAD:<file>` in your scratch folder.

## What you report

Write `work/matchable-data-2026-12-28/done.entry-facts.md`: the files you changed,
each changed prompt text with old and new wording, D10 to D12 with where each is
implemented, the last lines of each command, the proof for the entries on file,
what the site stream needs from you (the key names and one example row and one
example product record), anything you could not do or prove, and open questions.
Return at most 300 words with the same points.
