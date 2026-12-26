# 0064. Incident press search stays on one news engine

- **Status:** accepted
- **Date:** 2026-12-26
- **Deciders:** operator (order to build the findings of the architecture challenge, 2026-12-26), session_01L6RbRRbWAfC8x5A71Fd9eU (design)

## Context

The search for press reports about home incidents rests on one engine: `fetch_source.py news-search` reads the RSS search of Google News. It was the first source for 7 of about 20 Swiss incident entries. When it fails, no tool searches in its place. On 2026-12-10 almost every query got a 503, and the agents fell back to a web search that does not show local press of the same day. In a first trial Bing showed 3 of those 7 finds, so the architecture challenge proposed a second engine for that case, if its dates and its terms check out. The proposal is likely to come back, so the trial is recorded here.

## Decision

No second engine is built in. Bing News RSS was tried on 2026-12-26 with five press queries:

- **Dates.** None of 49 articles carried the time that its own page states. 46 were early by 7 or 8 hours although labelled GMT, mixed within one feed, so no correction is exact. A daily fire would drop fresh articles as out of window.
- **Terms.** The feed allows private, non-commercial use inside a feed reader only.
- **Volume.** 14 items a query, against 44 to 100 from Google News.

The document API of GDELT refused three calls and timed out on one, so its results are unknown.

## Consequences

The single point of failure stays. `news-search` makes three tries, and the source list and the CERT pages carry the rest. Google's feed states a similar restriction on its use. That is not new, nothing was changed, and it is for the operator to judge.

## Alternatives rejected

- Bing as the last fallback, with its dates ignored: a fire could not tell a fresh article from an old one without opening each.
- Correct the dates by 7 or 8 hours: both offsets stand in the same feed.
- GDELT without a trial that answered: nobody knows what it returns.
- A paid news API: not examined.

## Reopen when

`news-search` fails on all tries in two fires within a month, the operator decides against the present feed, or an engine offers correct times under terms that fit.

## Links

[0020](0020-extract-first-reading.md) · CHANGELOG 4.163 · `news_search` in `tools/fetch_source.py` · `docs/audits/2026-12-26-architecture-challenge.md` F12 · `work/platform-review-2026-12-26/impl/T2.md` "A second news engine"
