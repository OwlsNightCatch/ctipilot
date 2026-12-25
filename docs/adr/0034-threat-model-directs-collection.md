# 0034. The threat model directs collection, and never admits or excludes an item

- **Status:** accepted
- **Date:** 2026-12-25
- **Deciders:** operator (request), session_01L6RbRT2QeEauGKTr7kDpoJ (design)

## Context

[0031](0031-the-threat-map-ranks-and-never-excludes.md) gave the fires a ranked map from the entry store. The operator then asked for more: a threat model that is precise for the organization, takes requests for information, upcoming events and own scenarios, is filled by agents and by hand, and keeps improving. A map of past entries cannot say what somebody wants to know, or what happens next month.

## Decision

The threat model has five parts: the organization (from `config/org-profile.yaml` only), requirements (standing questions and requests with a deadline), events, scenarios, and the landscape ranked from the entries. The middle three are one file each under `threat-model/`. Agents add events and scenarios with a source, never requirements. No tool changes a word of an operator's record. Tools only append evidence, answers and changes. What a fire writes into a record is published, so it passes the verifier like entry text ([0024](0024-tools-set-the-verifier-scope.md)). A wrong answer is replaced or withdrawn with a reason, and the old one stays in the file. State follows from the dates in a record when it is read, so a missed fire makes nothing stale. A question is due again by elapsed time. A request is answered from entries and says only what they say. A finding below the inclusion gate is a lead, a title and a link without a claim. The model tells a fire what to look for. The model shows everything the repository holds, the attack surface included, to the fires and on the site ([0041](0041-the-threat-model-shows-everything.md)). A match is an argument and nothing more: it admits, lowers and excludes nothing, and PD-11 is unchanged. **Exit rule**, carried over from 0031: if after four audits neither the hit rate on targets nor the yield of the headline watch has improved, the audit proposes to take the digest out. If exposure rows do no better on targets than on other entries for three audits, the audit changes the rows.

## Consequences

Collection can follow what the organization asks, and an answer can be checked. The digest costs about 1,000 tokens a fire with records and less without. Relevance gets more parts to maintain. The gain is not proven: over four weeks the lists named 71% of the critical, high and home-incident entries beforehand, against 58% before. That gain comes from the rows for home incidents, which match such entries by construction. Without them it is 56%. The real improvement is fewer false matches (58% instead of 71% of all other entries). The rows were chosen on the same weeks, so the next four weeks are the first independent test. Actor names carried 2 of 59. Agents add only dates they read about. No finding in the replayed week named the January summit in Davos, so an operator must add such dates.

## Alternatives rejected

- A stored state such as "expired": wrong after every missed fire.
- Agents may write requirements: what the organization wants to know is its own decision.
- Evidence attached automatically on a match: four of seven proposals for one scenario did not fit it.
- A match on a product class alone: too broad.
- Agent text without a verifier pass, as first built: a cold review recorded an answer that no entry supported, and no tool could correct it.
- A stored hit rate or stored misses: both can be computed again.

## Reopen when

One of the two exit rules fires. `python3 tools/threat_model.py review` prints both measures. Baseline of the headline watch: 180 headlines, 5 findings, 1 entry record over 17 fires. 0031 counted hits outside the old map (actors 71%), which cannot be compared with the new lists.

## Links

CHANGELOG 4.158 · `threat-model/README.md` · `tools/threat_model.py`, `tools/threat_records.py`, `site/threat_landscape.py` · `work/platform-review-2026-12-25/wave2/T.md` · [0017](0017-volume-follows-relevance.md) · [0030](0030-attack-surface-from-configuration-only.md)
