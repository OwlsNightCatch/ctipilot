# 0069. Google News and vendor advisories feed a personal, non-commercial site

- **Status:** accepted
- **Date:** 2026-12-27
- **Deciders:** operator (decision D9 of 2026-12-27), platform review session of 2026-12-27 (design)

## Context

The search for local press reads the RSS search of Google News ([0064](0064-incident-press-search-stays-on-one-news-engine.md)). Its terms allow personal, non-commercial use in a feed reader, and 0064 left the judgement to the operator. The operator decided on 2026-12-27: "Still iuse the google news feed as this is a personal project and non-commercial (MIT, no advertisement on the site, ...)". The same day the operator ordered that Microsoft, ENISA and GitHub feed the stream of vulnerabilities, so the older question whether vendor advisories may feed the public site came due as well.

## Decision

Google News stays the search engine for local press, because this is a personal project without commercial use. Its results are leads and are never cited. Advisories of Microsoft, ENISA and GitHub may feed the public site by the same reasoning. The second sentence is the build session's reading of the operator's words, and the operator may overrule it. An organization's own instance is not a personal project, so it judges these terms itself.

## Consequences

Nothing changes in the tools. The question is settled for this deployment only, and `docs/private-deployment.md` tells an instance so. "Personal feed reader" in Google's terms is narrower than "non-commercial", and the operator decided with that on file.

## Alternatives rejected

- Give up the search for local press: it was the first source for 7 of about 20 Swiss incident entries, and 0064 found no engine to replace it.
- Hold the vendor data back until each publisher agrees: the stream the operator ordered would lack its sources.
- Extend the reasoning to every fork: it does not hold for an organization.

## Reopen when

The project earns money or carries advertising, a publisher objects, or the terms change.

## Links

Extends [0064](0064-incident-press-search-stays-on-one-news-engine.md), whose decision stays · CHANGELOG 4.165 · `docs/private-deployment.md` "Make the threat model your own" · `work/platform-review-2026-12-27/decisions.md` D9 and Q11
