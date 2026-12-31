# 0085. New entries carry their versions as data, and a fire says what a product is

- **Status:** accepted
- **Date:** 2026-12-31
- **Deciders:** operator (the task of 2026-12-28, its parts 2 and 3), coordinating session of 2026-12-28 (design, decisions D10 to D12 and D34 to D37)

## Context

A later project will match an inventory against this store with a product, a version and a range. An entry held its versions as text only: `cves[].affected` and `cves[].fixed` in the vendor's words ("All before 41.3, plus 42.0 and 42.1"). A reader understands that and a machine does not. The rows of the CVE stream got their ranges as data in record [0084](0084-the-facts-of-a-cve-stand-in-a-store-beside-the-rows.md), from the CVE record. An entry is the verified reading of the vendor's advisory, which often says more than the CVE record, and it had no such form.

A product name often says nothing. On 2026-12-31 the registry held 1,139 `product:` records, and 6 of them said what their product is. `docs/pipeline.md` said that a product record carries no `summary` unless an operator writes one, and the verifier never saw a product summary unless an entry also listed the product in `entities`.

The review of 2026-12-31 read how vendors write a boundary. Of the 1,595 `affected` texts on file, 874 give an upper bound and no start, and 399 of those, a quarter of all, name two or more versions: a bound per branch ("10.x before 10.0.25; 11.x before 11.0.7"). 49% of the `fixed` texts name two or more versions. The same review found that the gate's note counted 15, 13, 0, 5 and 12 products without a summary in the five latest fires.

## Decision

**Versions as data beside the text.** Each `cves[]` row of an entry carries three keys beside `affected` and `fixed`, always together: `affected_ranges[]`, `fixed_versions[]` and `ranges_complete`. A range is `{product, introduced, fixed}` or `{product, introduced, last_affected}` with an optional `scheme`, the keys of a facts line of record 0084. `product` is one of the entry's `affected_products[]` as it is written there. Every version is one quoted string as the cited page prints it, and a YAML number FAILs, because an unquoted `42.10` is read as 42.1. The text stays the reader's form on every entry, and the keys never say more than the text.

**Only what a cited page states.** A range rests on a cited advisory, never on the CVE record, and a fixed version may rest on either ([0055](0055-the-cve-record-may-be-cited-for-fixed-versions-and.md)). What no cited page states stays empty: `[]`, `[]` and `ranges_complete: false`. A range needs a start that the page states. `introduced` is `"0"` only where the page gives the bound for the product without naming a branch ("all versions before 41.3"). A bound for a branch whose start the page does not state gives no range: its fix goes into `fixed_versions`, and `ranges_complete` is `false`. A start is never computed and never written as a pattern (`"11.x"` FAILs). So for about a quarter of the texts a consumer gets fixed versions and no range, and `docs/pipeline.md` says how to read that: the reader's text holds the boundary, and an empty list never says that no version is affected.

**New entries only, by one version constant.** A row owes the keys when its entry was first published by a fire of prompt v4.172 or later (`STRUCTURED_VERSIONS_FROM` in `tools/check_run.py`, the same number as `RANGES_SINCE` in `tools/entry_record.py`, held in step by a test). A row that a later update adds to such an entry owes them too. An older entry is never asked for the keys and never gets them: the gate and `entry_record.py` refuse them there. The shape of the keys is checked wherever they stand, in `site/content_model.py`, so the gate and the site build see one rule, and `tools/findings_close.py` runs the same check over a research worker's rows.

**One claim per row.** The keys join the verifier's claim of their row. The verifier holds each range and each fixed version against the cited page and against the row's own text.

**A fire says what a product is.** The `summary` of a `product:` record says what the product is and what it does, in one or two plain sentences of at most 35 words, closed with "(Publisher, YYYY-MM-DD)". A new key `summary_source` holds the address of the vendor's product page or documentation it rests on. A fire writes both for a product of its own new entries whose record had neither, from what a research worker returned with its passage, and leaves the summary empty where no page of the vendor says what the product is. The gate FAILs every other change of `summary` or `summary_source` on a product record by a run, an audit's too. A commit outside a fire has no run id, and the store gate reads only the form of a record: that is how the operator corrects a summary. The summary is a claim of the entry that names the product, and the ledger hands it to the verifier with its page. This changes the sentence of `docs/pipeline.md` that only an operator writes one.

## Consequences

A consumer reads ranges and fixed versions of a verified finding from the entry, with the same keys as on a facts line. A product's page and the finding page can say what the product is, with the page that says so one step away.

The run prompt grew from 28,266 to 28,793 words, the worker's definition by 406 words and the verifier's by 328. The count of claims per row does not grow. Each product summary is one more claim and one page for the verifier, and each product without a summary is one page for a research worker. Nothing on file moved: the claim ledger of every run, the outline, the lookup record and the schema result of all 1,358 entries were the same bytes with the tools before and after.

Given up:

- The 1,358 entries on file never get the keys, so the store holds two forms for as long as they are read.
- For a bound per branch the consumer gets no range. A matcher that wants one has to read the text or the facts line of the CVE.
- No version is compared with another. The gate checks the shape of a range and looks each version up on the cited pages, as a warning and only where the page is in the cache. Whether a range says what the row's text says is the verifier's judgement.
- Empty lists satisfy the rule. Whether a page stated a range that the entry left out is the verifier's finding.
- A fire cannot correct a wrong summary on file. It names it in its run record, and an audit in its report.
- A product gets its summary only when a new entry names it. The products of older entries stay without one.

## Alternatives rejected

- Ranges computed from the text, such as `"11.0.0"` as the start of "11.x before 11.2.3": the page does not print that version, and the values of an entry are transcribed, never computed. `"0"` on each branch range is wrong: a patched 10.0.25 would read as affected by the range that ends at 11.0.7.
- The branch as the page prints it (`"11.x"`) as a start: no matcher can order it.
- A backfill of the entries on file: the operator's task says that new keys appear only on entries created after the change, and that no file under `entries/` changes for it. A further reason is not on record.
- A claim per range: it multiplies claims where record [0043](0043-every-part-of-an-entry-has-a-word-bound.md) found the most defects.
- A date as the start of the rule: a fire that runs on the old prompt while the change is pushed would fail. `schema: 2` on entries: rejected with it, the reason is not on record.
- The summary inside the entry: the task stores it once, on the record that the product's page already shows. A further reason is not on record.
- The product page in the entry's `sources[]`: a source without a claim in the body.
- A new agent or a spawn of its own for the summaries: the task asks for the cheapest worker that fits, a duty of the research worker for the items it returns, and for no new agent definition unless one is shown to be needed.

## Reopen when

Counted over the first 30 days of fires on v4.172 or later:

- More than half of the `cves[]` rows of new entries carry an empty `affected_ranges`. Then the keys cost their words and give a consumer too little, and the start of a branch needs another answer.
- The truth passes of the quality audit find a wrong range or a wrong product summary in published entries on two audits in a row. Then one claim per row, or one page per summary, is not enough for the verifier.
- A fire reads more product pages than it publishes entries on three fires in a row. The note of the gate counted up to 15 products a fire before the change.

A consumer that needs the ranges of the entries on file reopens the backfill.

## Links

CHANGELOG 4.172 · the operator's task of 2026-12-28 (parts 2 and 3, condition 4 "only from now on") · decisions D10 to D12 and D34 to D37 of the build, and its review of 2026-12-31 · `site/content_model.py` (`range_defects`, `products_without_summary`) · `tools/check_run.py` (`structured-versions`, `product-summary`, `field-tokens`, `STRUCTURED_VERSIONS_FROM`) · `tools/entry_record.py` (`ranges_backfill`) · `tools/claim_ledger.py` (`registry_claims`) · `tools/findings_close.py` (`version_problems`), `tools/findings_digest.py` (`versions_as_text`) · `tools/sync_products.py` (`--no-summary`) · `prompts/cti-run.md` Phase 4 "Canonical phrasing" and Phase 5 "`entities/registry.yaml`" · `.claude/agents/cti-research.md`, `.claude/agents/cti-verification.md` checks 6 and 8 · `docs/pipeline.md` "Structured versions" and "What a product is" · [0084](0084-the-facts-of-a-cve-stand-in-a-store-beside-the-rows.md), [0055](0055-the-cve-record-may-be-cited-for-fixed-versions-and.md), [0048](0048-one-id-for-a-product-and-one-for-a-vendor.md), [0043](0043-every-part-of-an-entry-has-a-word-bound.md)
