# Lane C: triage

Read `work/architecture-challenge-2026-12-26/spawn.common.md` first. Your report file is `work/architecture-challenge-2026-12-26/lanes/C.md`.

## Standard

CVSS 4.0 (the specification document on first.org), EPSS (first.org/epss), the CISA KEV catalogue, and CISA's SSVC decision model (the CISA SSVC guide and the CERT/CC SSVC documentation). Also the plain test of whether two analysts would decide the same way. Read the source texts.

## Questions

1. Is the inclusion gate one rule that an outsider can apply, or a set of cases grown over time? Replay 30 past candidates, half published and half dropped, through the gate text alone, and count the disagreements with the fire.
2. **Drop regret.** `state/cve_history.jsonl` holds every CVE that was dropped and came back. For each return: what did the gate lack on the day of the drop, and was the information public then?
3. **False inclusion.** Sample 30 entries below `high`. For each: would a responder at the organization do anything different after reading it? Count the ones where the honest answer is no.
4. Do the lead rules, the drop reasons and the priority fit the decision points of SSVC (exploitation, automatable, technical impact, mission and well-being)? Where they differ, which is better for this reader, and why?
5. Is every triage decision recorded with its reason, visible to a reader, and reversible on a new fact? Where is it not?
6. How many candidates does an agent judge that a rule could settle, and how many does a rule settle that need judgment?

## Where to look

- The gate: PD-11 and the priority rules in `prompts/cti-run.md` (`python3 tools/prompt_section.py cti-run --list`). Count its clauses, exceptions and dated additions, and trace each to `prompts/CHANGELOG.md` to see how it grew.
- Candidates and drops: the findings files and drop lines under `work/<run-id>/` for fires since 2026-12-01, the run records' drop sections, `python3 tools/vuln.py stream --review --since 2026-12-01`, `python3 tools/vuln.py history <CVE>`.
- Decision records 0017, 0027, 0028, 0046, 0047, 0049, 0050. Yesterday's review found 9 of 39 critical or high entries were dropped first (`docs/audits/2026-12-25-platform-review.md` § 2.1). Use it, do not redo it.

## Method hints

- Question 1: sample with a fixed seed and state it. For each candidate write a fact card with only what the fire knew on that day (from the research findings, not from the entry or the drop line). Give the gate text and the 30 cards to a cold sub-agent (`sonnet` or `opus`) that sees neither the outcome nor this brief, and let it decide publish or drop with a priority. Better: two cold sub-agents, so you also get the agreement between two readers of the same rule. Report the disagreement counts and which clause each disagreement turned on.
- Question 3: sample 30 non-legacy entries with priority below `high` since 2026-11-01, fixed seed. Judge against the profile as shipped. Say plainly that this is judgment and give the three clearest cases on each side.
- Question 4: build the table decision point by decision point. For ten published vulnerability entries, compute the SSVC outcome from the facts in the entry and compare it with the priority given.
- Question 6: count from the stream review and the drop lines. A rule could settle a candidate when the facts that decided it were all in public records at that time.
