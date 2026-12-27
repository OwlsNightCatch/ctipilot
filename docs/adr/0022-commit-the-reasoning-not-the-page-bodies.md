# 0022. Commit each fire's reasoning, and keep raw page bodies out of git

- **Status:** accepted, amended by 0077
- **Date:** 2026-12-02
- **Deciders:** operator (work directory), the v4.26 session (page bodies)

## Context

Until 2026-05-15 the working directory of a fire disappeared with its container. When a published brief held a claim that its source did not support, nobody could see what the agent had read. The operator asked for the whole `work/` directory in git. The raw pages then became a burden: about 15 MB of page text a week was committed, and all of it could be fetched again.

## Decision

`work/<run-id>/` is committed with its fire: findings, briefs, scopes, verdicts, gate log and checkpoints. Raw page bodies stay in a shared cache for the fire (`quote-bodies/`, `bodies/`) and are ignored by git. A manifest, `bodies.tsv`, records each page's address, reader, size, text hash and time.

## Consequences

A later audit can rebuild what each agent decided and can tell whether a page has changed since. It cannot read the old page itself, so a check that needs the text must fetch it again and may find another version. A new kind of evidence file must be named in `.gitignore`, or a wildcard hides it. That has happened at least four times (the KEV window, the gate log, the sweep gaps and the hedge list).

## Alternatives rejected

- Commit nothing: no trail when an entry turns out wrong.
- Commit every page: it adds gigabytes a year without new evidence, and it republishes other people's articles. The second point is the author's, not on record.

## Reopen when

Proposed at backfill: when an audit cannot settle a dispute because the cited page has changed.

## Links

CHANGELOG 2.59, 4.26, 4.123, 4.154 · `.gitignore` · `python3 tools/fetch_source.py --run <run-id> manifest`
