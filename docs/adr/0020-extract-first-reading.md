# 0020. Read pages with extract first, and WebFetch only where the container is walled out

- **Status:** accepted
- **Date:** 2026-09-30
- **Deciders:** operator

## Context

Three readers exist. `WebFetch` summarises with a smaller model and drops details. The jina reader costs credit per page, and in July the key pool ran dry in the middle of a fire. A direct read with trafilatura returned clean text for 18 of 20 representative sites. But cisa.gov refuses the container's network, and `WebFetch` runs outside it and reads that site well.

## Decision

The order is: feed, then `python3 tools/fetch_source.py extract <URL>`, then a structured recipe for the publisher, then `WebFetch` where the container is walled out, and the jina reader last. A page that only `WebFetch` can read is quoted word for word, and nothing is concluded from what its summary leaves out. An empty reader pool is a normal state, not an incident.

## Consequences

Most reads are free, complete and cached for the verifier. Sites change their defences, so each source needs a recipe and a health check. Some publishers stay unreadable (9 of 389 on 2026-12-25).

## Alternatives rejected

- jina as a general reader (v3.8): routine reads burned the credit that hard sites needed.
- `WebFetch` for article bodies: it loses details that a responder needs.
- Never `WebFetch` for cisa.gov (until v4.17): the rule left working pages unread.

## Reopen when

Proposed at backfill: when `extract` fails on more than a tenth of the registered sources in one health check.

## Links

CHANGELOG 3.8, 3.25, 3.33, 4.18 · `.claude/agents/cti-research.md` "Fetch tooling reference" · `.claude/memory/source-fetch-blocks.md` · `state/source_health.json`
