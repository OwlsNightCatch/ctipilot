# Verifier scope yield by reason (2026-12-17)

A measurement, not a pipeline step. It answers whether the post-fix and confirmation passes could drop claims that earlier passes of the same fire already verified, which is where most of an intel fire's verifier cost goes (2026-12-16: $41.53 of $74.41, 2026-12-17: $44.44 of $77.73, each full-scope pass about $7 to $9).

Data: every intel fire with scope files under `work/` from 2026-11 to 2026-12-17. A claim's prior verdicts are the `ok` rows earlier passes of the same fire wrote for its `claim_id`, and a `claim_id` changes when its text changes, so "verified twice" means two earlier passes read the same text and passed it. Counted findings are those without `(low confidence)`.

| Pass | Scope reason | Earlier `ok` rows | Claims | Counted findings | Yield |
|---|---|---|---|---|---|
| post-fix | changed | 0 | 1239 | 96 | 7.75% |
| post-fix | class-sweep | 1 | 898 | 24 | 2.67% |
| post-fix | class-sweep | 2 or more | 2238 | 28 | 1.25% |
| post-fix | remediated-entry | 1 | 1271 | 27 | 2.12% |
| post-fix | remediated-entry | 2 or more | 1336 | 15 | 1.12% |
| post-fix | random-sample | 2 or more | 286 | 0 | 0% |
| confirmation | every claim | 1 | 84 | 1 | 1.19% |
| confirmation | every claim | 2 or more | 452 | 2 | 0.44% |

Six of the nine counted confirmation findings carried no `claim_id`: they sat on text the ledger did not list, which the 2026-12-17 tail rows (`claim_ledger.py`, the clause after a sentence's last citation) now partly cover.

## What it shows

- Text a fix wrote is the richest scope by far (7.75%), which the `changed` reason and the fix-check pass already cover.
- Claims two passes verified still yield about 1.2% in the class sweep and the remediated-entry reason. The 43 findings are real truth defects, mostly F3 (20) and F11 (11): a hedge the page puts on the flaw ("could allow") stated flat, a dropped prerequisite, a source label carrying a revision date. Each pass reads with incomplete recall, and the repeat reads add recall.
- The random sample of twice-verified claims found nothing in 286 claims. Its claims are drawn without regard to class, which is why the class sweep is kept rather than replaced by a larger sample.
- Twice-verified claims in a confirmation pass yield 0.44%, the lowest rate measured. The confirmation pass is still kept whole: it is the second of the two independent cold passes the publish gate requires, and it reads every entry of the fire, which is where the unlisted-text findings come from.

## Decision

No scope cut. Dropping twice-verified claims from the post-fix sweep would have saved roughly a third of each post-fix pass and lost about 43 real findings over the period. The cost levers taken instead act on what each pass reads, not on which claims it answers for: the mention trim (about 55% less mention text in the scope files), challenge-shell and PDF fixes in `fetch_source.py` so passes stop detouring through raw html, and the tail rows above. A mechanical modality lint was tried against the same data (a flat claim whose passage says "could/may allow") and caught 1 of 67 modality findings, so it was not built.

## Yield by number of earlier verifications

The post-fix sweep's yield decays with the number of earlier `ok` rows, but stays above zero:

| Scope reason | 1 | 2 | 3 | 4 or more |
|---|---|---|---|---|
| class-sweep | 2.67% (898) | 2.09% (815) | 1.09% (642) | 0.51% (781) |
| remediated-entry | 2.12% (1271) | 1.35% (669) | 0.26% (391) | 1.81% (276) |

Claims three or more passes had verified made up about 116 claim reads a fire over the 18 fires with a post-fix pass, roughly $2 to $3 of verifier cost a fire at the measured cost per pass. They held 17 counted findings, about one a fire, all real: five hedges stated flat, three `actions[]` lines restating the body, an uncited KEV statement, a dropped prerequisite, a date the page does not give. Excluding them would trade about one real defect a fire for $2 to $3, which does not meet the same-quality bar, so they stay in scope.

Revisit when the yield on claims verified three or more times falls below about 0.3% over a week of fires.
