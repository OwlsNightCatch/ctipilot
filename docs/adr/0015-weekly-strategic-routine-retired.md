# 0015. The weekly strategic routine is retired and its entries are deleted

- **Status:** accepted
- **Date:** 2026-08-27
- **Deciders:** operator

## Context

A weekly run wrote strategic summaries over the week's entries. It had its own prompt, research domains, pages and dedup logic, and its own defects: the audits of its weeks 32 and 33 filed 17 and 51 wrong citations, all of them facts it had restated without reading the source.

## Decision

There are two routines, the intel run and the quality audit. The policy watch moved into the intel run, the ATT&CK version check into the audit. On 2026-08-29 the operator also had the 393 strategic entries deleted, together with the fields and kinds that described them. The 21 weekly run records stay, because they document fires that happened.

## Consequences

One entry shape, one brief, less to maintain. Nobody writes a synthesis across weeks. A reader who wants one uses the entity pages, the timeline or the graph. Relations that rested only on a deleted entry were removed too.

## Alternatives rejected

- Keep the weekly run and fix its sourcing: the operator wanted two routines and no third product.
- Keep the old entries as an archive (v4.0, for two days): every field and render path for them could only ever serve history.

## Reopen when

Not on record. Proposed at backfill: when readers ask for a periodic assessment that the threat model does not answer.

## Links

CHANGELOG 4.0, 4.7 · `.claude/memory/entry-lifecycle-v4.md` · [0006](0006-the-brief-is-rendered.md)
