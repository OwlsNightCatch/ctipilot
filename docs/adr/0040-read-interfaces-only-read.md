# 0040. Consumers query the store directly, and an outside yardstick checks for misses

- **Status:** accepted
- **Date:** 2026-12-25
- **Deciders:** session_01L6RbRT2QeEauGKTr7kDpoJ (platform review)

## Context

A triage agent with one alert needs two or three entries. The files on the site answer a different question: `briefbook.json` holds 35 days in about 1.3 million tokens. The tool for dedup needs a run and prints no guidance. The audit also judged completeness only with its own sweeps, so nobody knew how the store compares with an independent source.

## Decision

Two tools read and write nothing. `tools/lookup.py` takes a CVE, technique, name or words, reads the entry files directly and prints the matching entries' guidance lines, newest first. It uses the site's own functions, so shell and site agree. `tools/recall_check.py` compares the store with what two European authorities call serious: NCSC-NL advisories marked high for likelihood and impact, and every CERT-EU advisory. The weekly audit gives each open row a decision. A label from outside is a lead, never a target.

## Consequences

A lookup costs a few hundred tokens per entry (median 380) and covers the whole store. It works in any fork without the site. An answer without a match says that it is no all-clear. The first recall check (2026-12-11 to 12-25) found all 9 advisories covered by CVE, and one that we had rated lower. The yardstick covers vulnerabilities only, not incidents or campaigns. If the site renames a function, a test of the lookup fails.

## Alternatives rejected

- One flag per kind of query: the caller would have to know whether a word is a product or an actor.
- A second parser for the labelled lines: two readings would drift apart.
- A server for agents: only when a consumer asks for it.
- KEV as the only outside check: it follows exploitation seen in the United States.
- Count an advisory as covered because an entry names the product: the CVE decides, and the product is only a hint.

## Reopen when

A consumer needs what the lookup cannot give, or four weekly recall checks find nothing. Then another yardstick is no gain either.

## Links

CHANGELOG 4.158 · `tools/lookup.py` · `tools/recall_check.py` · `prompts/quality-audit.md` Phase 3 item 11 · `work/platform-review-2026-12-25/wave2/N.md` · [0008](0008-triage-ready-vendor-neutral-entries.md)
