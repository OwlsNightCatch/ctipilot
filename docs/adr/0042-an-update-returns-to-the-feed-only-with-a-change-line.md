# 0042. An update returns to the feed only with a change line

- **Status:** accepted
- **Date:** 2026-12-25
- **Deciders:** operator (request), session_01L6RbRT2QeEauGKTr7kDpoJ (design)

## Context

[0016](0016-one-entry-per-finding.md) lifts an entry to the top of the live brief with every update. In 30 days that made 201 update positions against 131 new entries, so updates filled 61% of the feed. By one reader's classification 110 of them (55%) changed what a defender does. The rest added detail or served the owners of one more vendor product. An update looked like a new entry and did not say what had changed. The operator wrote: "not all updates are relevant on the live feed".

## Decision

This record refines 0016 and does not supersede it: one entry, one changelog, no silent edit. Only its sentence "an update moves the entry back to the top" gets a condition. An `update` record may carry `change: {kind, line}`, with six kinds and a line of at most 25 words that says what changed and what the reader does differently. With it the entry returns to the feed. Without it the update is quiet: it shows in the entry's history, in a closed list under the feed and on `/changes/`. The tool requires the line on four moves and refuses a kind that the record's own diff does not support:

- **A CVE newly exploited.** A KEV listing of a flaw already called exploited is not one, nor is the first CVE id of an entry that already calls its flaw exploited. A second exploited flaw is.
- **The priority raised.**
- **A fix where there was none.** A first version in `cves[].fixed` counts, whatever the status says.
- **A new action or immediate action.** An action that replaces an old one counts as new when no old action shares 60% of its words. The line is then allowed at every priority. The tool requires it when the list also grew, or when no old action shares 40% of its words, so that an old action with a wider scope stays free. `tools/entry_record.py` holds both numbers.

A **moved target** allows the line at every priority and requires none: a task names another version, or a fix is withdrawn or replaced. Whoever acted on the old version may have to act again, but a few such moves are no news. A quiet `update` that moves a target gets a note.

The record's type is no way around the four moves. An `internal` record that makes one of the four moves FAILs, because no reader would learn of it. A `correction` or `improvement` that makes one gets a note and no warning: a change in the world is an `update`, but an entry that was wrong is rightly corrected.

Between what is required and what is supported, the composer asks whether a team that already worked the entry has to do, check or conclude something else. A notable or routine entry returns only on the four moves or a moved target, unless its regions hold the home region. The verifier checks the line like any claim. `updated_at` keeps its meaning. The site derives the state of older records from the fields they moved: the priority, a task, or `cves` when the summary also reports exploitation, a released fix or a proof of concept. No entry file changes.

## Consequences

On the 201 records the rule gives 86 returns, 57% fewer. That number rests on hand labels. The tool as built requires a line on 46 of the 201, all 46 useful, and allows one on 127, 95 of them useful. The rest is the composer's judgement. The reader sees the change first. 24 useful updates become quiet, 22 of them on notable entries, and stay one click away. The change line is one more claim that must be true, and the most read one. A decision that stands only in the update section is refused, so it has to reach an action or a labelled line.

## Alternatives rejected

- Every update returns (0016 as written): 61% of the feed, and 45% of those returns change nothing for most defenders.
- The four required moves alone: 46 returns, which keep only 42% of the useful updates.
- The tool alone, without judgement: 127 returns, 95 of them useful. It misses one in seven of the useful ones and lets detail through.
- No line for any new CVE id on an entry already tagged as exploited: it would no longer ask for a line on a second exploited flaw (Drupal, PAN-OS and Quantum CatDV in the 30 days).
- Kind `fix` for all notable entries: at most 16 more returns, 9 of them useful.
- The summary as the line: it describes the finding, not the difference.
- Moving `updated_at` only on a change line: the coverage index, the exports and the alerts use it as the date of the last development.
- Change lines written afterwards for old records: they would not have passed the verifier.

## Reopen when

An audit finds a quiet update that a team needed at once, or more than a third of the returned entries change nothing for a team that already worked them. The weekly audit judges both from the list of returned and quiet updates that `tools/fire_review.py` prints.

## Links

CHANGELOG 4.159 · `docs/pipeline.md` "The change line" · `prompts/cti-run.md` Phase 4 "Updating an existing entry" step 3a · `tools/entry_record.py` · `work/platform-review-2026-12-25/wave3/U1.md` section 2 · [0016](0016-one-entry-per-finding.md) · [0017](0017-volume-follows-relevance.md)
