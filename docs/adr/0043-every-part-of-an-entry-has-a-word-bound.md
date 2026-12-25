# 0043. Every part of an entry has a word bound

- **Status:** accepted
- **Date:** 2026-12-25
- **Deciders:** operator (request), session_01L6RbRT2QeEauGKTr7kDpoJ (bounds)

## Context

The operator asked for short entries on 2026-08-28 and again on 2026-12-25 ("No large walls of text", "the absolute essentials"). The prompts said so, and the text grew. The one bound of 550 words became a target: entries of 500 to 550 words went from 3 to 16% a month to 49% in October. Update sections, actions and labelled lines had no word bound. The verifier only asked for more: 67 of 82 new entries grew between the first and the last pass. In a sample of 120 narrative sentences half changed no decision. Fields that repeat the entry held 26% of the first-pass claims and 39% of the defects.

## Decision

Each part has its own bound in reader words, citations not counted. The numbers stand in `prompts/cti-run.md` Phase 4 and `tools/word_budget.py`. The main analysis gets 100 words for `routine`, 220 for `notable` and 280 for `high` and `critical`, more for an attack in several stages. A sentence stays when it changes what a responder does, checks or concludes. A fact leaves the prose only when a field holds it completely. "No workaround", "this update is not enough", whether data left is open, and a condition that limits who is affected always stay. On entries first published from v4.159 on the gate notes a part above its bound, WARNs above 1.25 times the bound and never FAILs. The margin exists only for the facts that always stay. The verifier asks for a missing fact only when it changes a decision or a detection, and names a dropped condition. The audit shortens critical and high entries of its week that exceed 1.5 times a bound, by cuts alone: at most 10 an audit, critical before high, longest first relative to the bound. No other old entry changes, and the site folds long ones.

## Consequences

Ten entries rewritten by hand kept their decisions in 40% of the words. A second reader found that eight of the ten had lost a fact that matters, mostly one clause. That is where the raised bounds and the rules on what never goes come from. Fewer claims should also cost less to verify. A tight bound tempts a writer to drop a condition, which is a worse defect than length.

## Alternatives rejected

- One bound for the whole entry (550 words): it became the target.
- "Be concise" without numbers: four months without effect.
- A list of banned phrases: it treats the wording, not the content.
- The first proposal (200 and 250 words, Detection 80, section 60): the second reader found it 10 to 40% too tight for the facts that matter.
- A FAIL at 1.5 times the bound from the start: no multi-stage campaign and no large advisory had been rewritten, and a hard stop there would cut facts.
- Citations counted: a tight bound would push out sources.
- Rewriting the store: each reworded sentence is a new claim to verify.

## Reopen when

The next platform review decides about a FAIL, after rewrites of a multi-stage campaign and a large advisory have tested the bounds. It lowers a bound that more than a third of the new entries come within 10% of, because it is a target again. `tools/fire_review.py` prints the share of new entries within 10% below the bound of the main analysis, in the margin and past it. It raises one when dropped conditions (F3 or F8) grow per entry.

## Links

CHANGELOG 4.159 · `prompts/cti-run.md` Phase 4 "The actionability contract" · `tools/word_budget.py` · `docs/pipeline.md` "The word budget" · `work/platform-review-2026-12-25/wave3/U2.md`, `U2R.md`, `rulings.md` · [0008](0008-triage-ready-vendor-neutral-entries.md) · [0017](0017-volume-follows-relevance.md)
