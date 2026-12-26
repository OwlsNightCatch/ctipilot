# Lane K: the outside view

Read `work/architecture-challenge-2026-12-26/spawn.common.md` first. Your report file is `work/architecture-challenge-2026-12-26/lanes/K.md`.

## Standard

What the best public threat-intelligence products gave their readers for the same events. This lane measures by comparison, not by a written standard.

## Task

Read what the best public threat-intelligence products publish: the advisories of two national CERTs, two vendor threat-research blogs, and the open platforms OpenCTI, MISP and OpenCVE. For the same three events of the last month, compare what each gave its reader with what this platform gave: speed, depth, what to do, machine-readable output.

1. What does a reader get there and lack here?
2. What does this platform give that none of them does, and is that the thing it should be built around?

## Method

- Pick three events with `discovered_at` since 2026-11-26 from the store that were widely covered and differ in kind: one exploited edge or infrastructure vulnerability at `priority: critical` or `high`, one actor or campaign report, and one incident or supply-chain event. List the candidates with `ls entries/2026-12-*` and the frontmatter, and say why you chose these three.
- Comparators: two national CERTs that publish in depth (choose from CISA, NCSC UK, BSI or CERT-Bund, CERT-FR or ANSSI, NCSC.ch, and say why), two vendor threat-research blogs that covered the events (for example Google Threat Intelligence, Microsoft Threat Intelligence, Cisco Talos, Unit 42, and say why), and the open platforms: OpenCTI (what its data model and public demo or documentation would hold for the event), MISP (the event model and public feeds), and OpenCVE (what its CVE page and subscription give for the CVE of event one).
- For each event and each comparator, one row: first publication time (UTC), hours before or after this platform's `discovered_at`, depth (root cause, affected and fixed versions, exploitation detail, detection guidance, attribution with confidence), what to do (mitigation steps, their specificity), machine-readable output (CSAF, STIX, MISP event, feed, API), and updates over time.
- For this platform: the entry file, its changelog, and what the site and data files gave (`site/` exports, https://ctipilot.ch/ is public).
- Read pages with `JINA_API_KEYS= JINA_API_KEY= python3 tools/fetch_source.py extract <URL>` or WebFetch. If a host is blocked, name it and take another comparator.
- Search by CVE id, product class or actor name as public reporting names it. Never send the organization's or the operator's name to a search.

## What to deliver

- The three comparison tables.
- A short list: what a reader gets there and lacks here, each item with the page that shows it, whether a decision record sets it aside on purpose (for example no IOCs, 0001), and whether it would serve this platform's readers.
- A short list: what this platform gave that no comparator did (candidates: one entry per finding with a changelog, relevance to one constituency, triage discriminators, the run record's transparency, the computed layer over configured products). For each, the evidence from the three events that it really did, not that it is designed to.
- Your answer to the last question, as a judgment with reasons: what should this platform be built around?
