# 0026. Unverified legacy entries stay, with a label

- **Status:** accepted
- **Date:** 2026-12-04
- **Deciders:** operator

## Context

478 entries from May to July 2026 came from the old daily briefs, before the verifier loop existed. When audits looked at them, most were wrong: 60 of 63 checked on 2026-10-11 needed a repair. Some carried attributions that no source had made. A cleanup program began in October. On 2026-12-04, 306 entries were still open and six repair waves were ready to start.

## Decision

The remaining legacy entries stay in the store with a visible "not re-verified" label and a `legacy_unverified` flag in every machine export. No repair wave runs, and no audit or review proposes one, until the operator asks. An agent treats a legacy claim as unverified and never builds on it without the primary source.

## Consequences

No tokens go into the old half of the store. Readers and agents can filter it. Wrong claims stay online under a label, and a lookup by CVE or actor can still return one.

## Alternatives rejected

- Repair all of them: the operator chose not to spend the tokens.
- Delete them: not discussed on record.
- Take a batch in every weekly audit: it overran the session limit ([0021](0021-one-audit-at-a-time-over-the-trailing-week.md)).

## Reopen when

The operator raises it.

## Links

CHANGELOG 4.19, 4.22, 4.66 · `state/legacy_review.json` · `.claude/memory/legacy-corpus.md` · `.claude/memory/operator-directive-2026-12-04-legacy-and-watchlist.md`
