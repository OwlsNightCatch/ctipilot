---
name: revised-pages
description: Open when a cited page no longer says what an entry says, when you update an entry that cites living pages, or before you rely on a page date.
type: feedback
area: pipeline
---

# Pages that change after we cite them

## Rules

- **When a quote no longer matches its page, read what the page says now before you touch the quote.** Why: it is usually news. On 2026-09-29 the cited-page backfill caught 15 entries. Two were the pipeline's own quoting errors. The rest were publisher revisions, and four of those carried developments the entries had missed: PaperCut's QA'd maintenance releases replacing the emergency patches (19 days unnoticed on a critical entry), Check Point widening a CVE to every Management Server, VenariX attributing Metabase victims to Dire Wolf, and ENISA's post-launch FAQ.
- **When you edit a published entry, re-check every `evidence[]` quote that stays, not only the new ones.** Why: on an updated entry `quote-literal` searches only the quotes this fire added.
- **Write a changed page as "the advisory as read on <date> says X, press says Y", not as the entry's error, and give each clause to the source that carries it.** Why: on 2026-10-03 Fortinet had revised its FortiMail page silently, with a timeline still listing only the initial publication, and the relays (BleepingComputer, NCSC-CH) repeated the earlier text. A page's own revision history is not evidence that it has not changed.
- **When you update a covered entry, re-read the pages its exploitation claims rest on, and search the live page for every quote of that source across the sibling entries.** Why: a page can retract or silently drop what an entry leans on. Unit 42's PHP2Shell brief withdrew its confirmed-intrusion report two days after a covered entry had rested on it, and dropped a "has seen proof of concept" line that a second entry still quoted. The gate reads only the entries a fire modifies.
- **Before the first verifier spawn on an entry whose record changes its state (exploited, fixed, root cause named, proof of concept public), search the whole file for present-tense status words and date or update each hit.** The words: `no exploitation`, `not reported`, `no fix`, `no patch`, `no workaround`, `withheld`, `not yet`, `has not`, `so far`, `currently`, `until … publishes`. Look in title, headline, summary, sourcing note, actions, `cves[]`, the main analysis and every section. Why: in the 2026-09-29 audit a correction fixed the summary, and later passes found the old state in the analysis, then the sourcing note, then the takeaway. `status-as-of` reads only text the fire wrote.
- **Re-read vendor timelines (Palo Alto JSON, advisory tables) just before the commit, and update every entry that carries a moving fix list in one pass.** Why: on 2026-10-29 PAN-OS ETAs were removed at 05:20Z and 05:30Z while the verifier loop ran, which made three entries stale and cost an extra update record and two iterations.
- **When you name a fix, re-read the vendor's announcement listing for newer builds.** Why: Ahsay's 2026-10-27 hotfixes and v10.3.6.14 appeared after the builds the entry named.
- **Read the page's own `datePublished` or `dateModified`, or its case timeline, before a developing-window or lookback argument rests on a date.** Why: on 2026-10-05 `extract` fell back to the `jina` reader, which returned "Published Time: 2 Oct 2026" for a DIVD page whose JSON-LD `dateModified` was 2026-10-01T14:19+02:00 (a Jekyll site, rebuilt on every push). The lookback update built on it was verified wrong and reverted.

## Facts

- AFP wire text survives on syndication hosts when the AFP URL is dead (Khaleej Times carries the byline). An AFP URL cited since 2026-10-12 was a 404 on 2026-11-03.

## Recorded elsewhere

- [cti-run.md](../prompts/cti-run.md), Phase 4, updating an existing entry: re-read the primary and every page the update cites, then move the entry to the current state.
- [quality-audit.md](../prompts/quality-audit.md): the revision watch and the bounds of what it reads.
