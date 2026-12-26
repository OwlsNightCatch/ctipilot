# NNNN. For a flaw with reported exploitation, a guess about the estate never decides a drop, and the drop check runs before writing

- **Status:** proposed
- **Date:** 2026-12-26
- **Deciders:** operator (pending), architecture challenge 2026-12-26

## Context

[0030](0030-attack-surface-from-configuration-only.md) says that a product that is not listed is unknown, never excluded. The public profile lists none, so no fire can know what the organization runs. Fires guess all the same. Of 81 drop lines since 2026-12-01 that name a CVE, 10 give as a reason that no Swiss or constituency use is known, and 2 of the 10 were published later (lane A, F1). Movable Type CVE-2026-144980 fell on 12-23 with "exploitation reported by JPCERT/CC, but no known Swiss public-sector use" and got its entry a day later. About five December lines do this to a flaw with reported exploitation (cold review, R1, a word search).

[0028](0028-a-drop-names-its-precondition.md) covers flaws that give control without a login. It does not say how to judge exposure (lane C, section 3). Its warning also comes late, after the entries are written. Replayed on 9 items that were dropped first or are still missing, it warns at the first drop for 5, only at a later drop for 2, and never for 2 (lane B, finding 2).

The base rate limits the case: 32 of 379 dropped CVEs later got an entry, so about 92% of the drops stood ([0050](0050-a-dropped-cve-keeps-its-history-and-returns-on-a-new-fact.md), cold review R1).

**The operator must confirm this record.** PD-11 says that doubt about relevance to the constituency resolves toward drop, and the first rule below limits that sentence.

## Decision

Two rules. First, when a source reports exploitation of a flaw, "no known use here" is not the deciding reason for a drop. Only a configured scope rule may say that the organization does not run a product. The drop line names another reason that holds alone, or the item goes through PD-11 as if the product were in use. The rule admits nothing by itself. Second, the existing check of drop reasons runs in Phase 2, before the first entry is written, and again in the final gate. The text of PD-11 and its four tests stay as they are.

## Consequences

The composer sees a weak reason while the item can still be researched. Fires will publish some exploited flaws in niche products that nobody here runs. The volume is small, judged from the five lines. The check still misses reasons such as "same reasoning as" another item, and it does not cover incidents (lane B, finding 2).

## Alternatives rejected

- Rewrite PD-11 as four tests with "not when" lines: its test asks new readers to match the fire on 26 of 30 items, while the finding says that the fire is wrong, so it would write the disputed bar into the gate. One "not when" line ("no public-body customer") would also bring the Abacus miss back.
- One list of product classes as the yardstick for exposure: it has 25 classes, from CMS to laboratory systems. Nearly every product falls in one, so it separates nothing.
- Publish whenever no precondition is known: rejected in 0028, because it widens the gate.
- Fill the watchlist: the operator decided against it (lane C, P1).

## Reopen when

Proposed: the audit's item 16 finds an exploited flaw that was dropped on a guess about the estate, or the operator finds that entries under the first rule bring no work to anybody.

## Links

Amends [0028](0028-a-drop-names-its-precondition.md) · rests on [0030](0030-attack-surface-from-configuration-only.md) · [0017](0017-volume-follows-relevance.md) · `prompts/cti-run.md` PD-11 and Phase 2 item 8 · `_generic_critical_drops` in `tools/check_run.py` · `work/architecture-challenge-2026-12-26/findings.ranked.md` R1 · `lanes/cold.md` R1
