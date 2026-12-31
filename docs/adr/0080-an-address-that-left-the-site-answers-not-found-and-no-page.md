# 0080. An address that left the site answers not found, and no page redirects

- **Status:** accepted
- **Date:** 2026-12-27
- **Deciders:** operator

## Context

A static site cannot answer with a redirect, so every old address was a small file that sent the reader on: `/live/`, `/cves/`, the page of a merged name, the page of a CVE that is only named, the old lists. The build wrote 5,186 such files beside 6,370 real pages. The build session's default was to keep them. The operator ordered: "Clean this up to, I not want any redirects and a clean page setuo without legacy."

## Decision

The build writes no file that sends a reader on. A function of the build stops it when a page holds a refresh tag or a script that changes the address. A link inside the site leads to a page that exists: a CVE without a page of its own leads to the search of the vulnerabilities page, a name without a page to its line on the list of names. The build warns about a link to a page that is not there, in pages, data files, feeds, the sitemap and `llms.txt`. An old address answers with the not-found page, which offers the search and the main pages.

## Consequences

5,186 files fewer, and nothing in the build knows a former layout of the site. A bookmark or an outside link to an old address ends on the not-found page, and a search engine drops the address. A finding keeps its address for its whole life, so links to findings are not touched. An entry folded into another one no longer sends its old address on.

## Alternatives rejected

- Keep the redirect files: the operator ordered them out.
- Redirect by script from the not-found page: that is a table of old addresses in another place, and it needs a script to read a page.

## Reopen when

The host can answer with a real redirect, or the not-found page is among the most opened pages for longer than a month after the change.

## Links

`site/build.py` (`redirects`, `dead_links`, `_entity_url`) · `site/test_build.py` · operator decision D31 of the platform review of 2026-12-27 · [0079](0079-the-site-is-built-from-one-set-of-components-under-a-strict.md)
