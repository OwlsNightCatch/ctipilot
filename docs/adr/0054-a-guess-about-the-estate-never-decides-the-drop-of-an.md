# 0054. A guess about the estate never decides the drop of an exploited flaw

- **Status:** accepted
- **Date:** 2026-12-26
- **Deciders:** operator (answer in the question dialog, 2026-12-26 17:28Z), session_01L6RbRRbWAfC8x5A71Fd9eU (design)

## Context

[0030](0030-attack-surface-from-configuration-only.md) says that a product that is not listed is unknown, never excluded. The public profile lists none, so no fire can know what the organization runs. Fires guessed all the same. Of 81 drop lines in December that name a CVE, 10 gave as a reason that no Swiss or constituency use was known. ServiceNow CVE-2026-138442 fell that way on 12-18 and came about 60 hours late.

[0028](0028-a-drop-names-its-precondition.md) covers flaws that give control without a login and says nothing about guesses. Its check ran in the final gate only, after the entries were written.

PD-11 says that doubt about relevance to the constituency resolves toward drop. The first rule below limits that sentence, so the operator was asked. The operator confirmed it on 2026-12-26.

## Decision

Two rules.

1. For a flaw with reported exploitation, "no known use here" is never the deciding reason for a drop. An unlisted product is unknown, never excluded. A configured scope rule (`scope:<rule-id>`) still is a reason. The drop line names another reason that holds alone, or the flaw goes through PD-11 as if the product were in use. The rule admits nothing by itself.
2. The check of drop reasons also runs in Phase 2, before the first entry is written: `python3 tools/check_run.py <run-id> --drops` reads `work/<run-id>/triage.json`. The final gate runs the same function again. Both warn and neither fails a run.

The text and the four tests of PD-11 stay as they are.

## Consequences

The composer sees a weak reason while the item can still be researched. Over the 382 `borderline-drop` lines of the 34 December run records the check questions 6, and 3 of the 6 were published later (Movable Type twice, ServiceNow). Some exploited flaws in products that nobody here runs will be published. The word patterns were written with these cases in view, so new wording may slip through. The check knows wordings, not meanings: "no constituency nexus" and "no constituency path" were added after a cold review found them on two KEV-listed flaws.

The Phase 2 check is only as good as the triage file. 13 of 31 December fires kept one with drops, so the prompt now asks for the file with a reason for each drop. A drop without a reason is named, and a missing file ends with exit 2.

The base rate stays in mind: about 92% of 379 dropped CVEs never got an entry ([0050](0050-a-dropped-cve-keeps-its-history-and-returns-on-a-new-fact.md)). Most drops are right.

## Alternatives rejected

- Rewrite PD-11 as four tests with "not when" lines: its trial asks new readers to agree with the fires on 26 of 30 items, while the finding says that the fires are wrong. One line ("no public-body customer") would also bring back a known miss.
- One list of product classes as the yardstick: it has 25 classes, so nearly every product falls in one and it separates nothing.
- Publish whenever no precondition is known: rejected in 0028, because it widens the gate.
- Fill the watchlist of the public profile: it is an example and names no organization.
- Fail the gate: a pattern over free text is right often enough to ask and not often enough to stop a fire.

## Reopen when

The audit finds an exploited flaw that was dropped on a guess about the estate after v4.163, or the operator finds that the entries this rule brought gave nobody work. Or most of the drops the check questions in a month turn out to be right.

## Links

Amends [0028](0028-a-drop-names-its-precondition.md) (when its check runs, and one more reason it refuses) · rests on [0030](0030-attack-surface-from-configuration-only.md) · [0017](0017-volume-follows-relevance.md) · [0029](0029-scope-exclusions-one-dimension.md) · CHANGELOG 4.163 · `prompts/cti-run.md` PD-11 and Phase 2 · `QUESTION_ESTATE_GUESS_DROPS` and `drop_problems` in `tools/check_run.py` · `docs/audits/2026-12-26-architecture-challenge.md` F2 · `work/platform-review-2026-12-26/impl/T4.md` items 4 and 5
