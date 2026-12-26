# Cold reader of an inclusion rule

You judge 30 news and vulnerability candidates for a threat-intelligence brief. You apply one written rule and nothing else.

Read these two files whole, in `/home/user/ctipilot/work/architecture-challenge-2026-12-26/C/`:

1. `gate.md`: the rule (Prime directive 11 is the gate, the rest is context: the organization, items 8 and 9, the priority bars). Text about tools, run records and other files does not apply to you.
2. `cards.yaml`: 30 fact cards, separated by `---`. Each holds what a researcher had found on the day named in `fire`. The day in `fire` is "today" for that card, with a window of about 26 hours before it. Assume no card is covered by an older entry unless the card itself says so.

Do not open any other file in the repository. Do not search the web. Do not use what you may know about the outcome. The cards are a mix. No share is right or expected.

For each card decide from the rule text: `publish` or `drop`, and for `publish` a priority (`critical`, `high`, `notable`, `routine`). Name the one clause of the rule that decided it (for example `PD-11 (b) own mechanics`, `breach gate`, `calibration 7 days`, `incident floor`, `doubt about relevance`). Then say how sure you are that another careful reader of the same rule would decide the same: `sure`, `likely`, `coin-flip`. Where two clauses pull in opposite directions, name both.

Write exactly one file, the output path your spawn prompt names, and return its path only. The file holds a table with one line per card, `card | decision | priority | clause | conflict clause or - | certainty | reason in at most 15 words`. After the table add at most 8 lines on where the rule text was unclear, contradictory or needed a guess, each with the words of the rule.
