# 0063. Fetched pages carry two marks that are printed and never cached

- **Status:** accepted
- **Date:** 2026-12-26
- **Deciders:** operator (order to build the findings of the architecture challenge, 2026-12-26), session_01L6RbRRbWAfC8x5A71Fd9eU (design)

## Context

[0038](0038-the-trust-boundary-of-a-fire.md) tells an agent that the content of a page is data. Nothing showed the agent that a page speaks to it, or that nobody here knows the publisher. A made-up page with text addressed to the agent passed the extractor word for word. And 39 of 139 entries since 2026-11-26 had a primary host that belongs to no source, by a count by domain. Most of these are real vendors and victims. A forged advisory names itself, because its title and site name come from its own metadata.

## Decision

`fetch_source.py extract` and `jina` with `--run`, and every `--grep` view, print two lines first in the page header. `host_known` says whether the host belongs to a source in `sources/sources.json`. `addresses_ai` says whether the text holds wording that speaks to an AI, and quotes it. Both inform and block nothing. A `no` on `addresses_ai` proves nothing.

The marks are printed at each read and never written into the page cache. The page's hash, the revision watch and the quote checks compare the cached text across runs, so a change of the source list must not look like a changed page.

## Consequences

The clumsy case becomes visible at the moment of reading, for 108 to 190 characters a page. Of 166 cited pages with text one was marked, a page with real instructions for AI agents, and there was no false alarm. The patterns are easy to evade. An article that quotes an injection will be marked. A redirect to another host is not seen.

## Alternatives rejected

- Block or skip a marked page: an article about an injection would be lost, and an evasion costs an attacker one word.
- Refuse unknown hosts: a third of the entries rest on a vendor or a victim that is no registered source.
- Store the marks with the cached page: they would count as the page's own text and go stale.

## Reopen when

An agent reports a page that addressed it and carried no mark, marks come up on more than one page in twenty, or a primary source proves forged.

## Links

Adds to [0038](0038-the-trust-boundary-of-a-fire.md), whose rule stays the control · [0020](0020-extract-first-reading.md) · [0024](0024-tools-set-the-verifier-scope.md) · CHANGELOG 4.163 · `tools/fetch_source.py` "Two marks in the header of a fetched page" · `tools/test_fetch_source_marks.py` · `docs/audits/2026-12-26-architecture-challenge.md` F5 · `work/platform-review-2026-12-26/impl/T2.md`
