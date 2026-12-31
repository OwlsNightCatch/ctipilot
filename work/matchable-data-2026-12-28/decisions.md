# Decision log: matchable data

One reason per decision, and the alternative that was rejected. Operator decisions
are quoted. Everything else is the coordinator's. The plan is `plan.md`.

## Operator decisions after the task was given

- **2026-12-28, size budget.** Asked: "May the plan budget for 12 months and leave
  the site's own growth to a separate task?" Answer: "Yes, 12 months". The
  measurement shows that the site passes 1 GB within 24 months with or without
  this change, so no design of the task gives 24 months.
- **2026-12-28, pause**, lifted on 2026-12-31 ("Continue now").

## Numbers, agreed with the local runner session on 2026-12-31

`main` took prompt v4.170 and record 0082 (the weekly audit), so the detection
stream is v4.171 and the facts record is 0084. This branch keeps records 0083 to
0086 and prompt versions v4.171 to v4.173 (0085 for structured versions and product
summaries, asked for on 2026-12-31 after its review, 0086 for the providers). The
branch `claude/local-runner-host-neutral` takes 0087, 0088 and v4.174, once its
session confirms the move from 0086 and 0087. `tools/adr.py check` fails on a gap in the numbers,
so this branch has to reach `main` first. If 0085, v4.172 or v4.173 are not built
when it is pushed, the other session has to be told, and it moves down.

## Coordinator decisions, 2026-12-31

### Part 1

**D1. The facts stand in a store of their own, `state/cve_facts/`, beside the
rows.** One line per CVE, in `<YYYY>/<YYYY-MM-DD>.jsonl` by the day of its row
(`older/<YYYY-MM>.jsonl` like the rows). Reason: with the facts inside the row the
file of a patch day is 5 to 6 MiB, and a row file above 4 MiB stops every write of
that fire. Beside, the file the rules read stays at 1 MiB, no row changes its
shape, and a line is one unit for the merge. The 200 MB mark of ADR 0074 keeps its
meaning for the rows. Rejected: the facts as keys of the row (less code, one
reader and one merger, but the limit of the row file must rise before the first
patch day, every rule evaluation reads 3.6 times the bytes, and the merge needs
field rules for nested facts). Rejected: a folder inside `state/cves/` (every
reader that walks that folder would have to learn to skip it).

**D2. No day constant. A facts line is written when new code creates a row, and a
row that has a line keeps it current.** Reason: the day the change lands is not in
this session's hands, and a constant that is wrong makes the published first day
false. The rule gives the same answer on both sides of a merge, because lines are
only ever added. The published first day is the earliest `seen` of a row with a
line. Rejected: `FACTS_DAY` in the code (`report.gap-vuln.md` § 14).

**D3. Every row written by new code has a line, also when no source states
anything.** `unstated` names what is missing (`cvss`, `affected`). Reason: the
task wants an explicit status, and a consumer tells "nothing stated" from "row
from before" by the line.

**D4. No date on a score.** The record gives none, only the date its container
was last changed, and storing that would rewrite three times as many lines.
Rejected: the container's date as `at`.

**D5. The cut is 50 products a record, 50 ranges and 50 CPE names a product.** It
touches 0.24% of records and bounds the longest line at 16 KB. A cut product list
is marked on the line, and a cut range list sets `ranges_complete: false`.
Rejected: a byte cap per line (harder to explain to a consumer), tighter counts
(they save two percent).

**D6. `ranges_complete` is false when** the product has no `versions[]`, when
`defaultStatus` is `affected`, when an entry has `changes[]`, the status `unknown`
or a version that is words or empty, and when the list was cut. A missing or
`unknown` default with clear ranges is complete: the key says that the stated
ranges were captured, never that everything outside is safe. The record's
`defaultStatus` is kept as `default`, so that a consumer sees what the record says
about the rest.

**D7. No new status word for exploitation.** The sources make two statements
(exploited, a public exploit is known), and the row carries both today. The line
adds `kev {added, due, ransomware}` and `links` with the addresses a source
states. "Assessed, no exploitation known" gets no key: it can be read from the
row, and only one source gives it.

**D8. A status that becomes weaker writes one history event, `weaker`,** with the
reason `kev-removed`, `cisa-not-active` or `no-public-exploit`. The implementer
must show that a fire that started on the old code and merges afterwards does not
fail on it.

**D9. Left out:** an address built from an EUVD id, a converted CPE name,
`cpeApplicability`, `unaffected` entries, EPSS. Each is either built and not
stated, or a second reading of the same statement.

### Parts 2 and 3

**D10. Ranges of an entry are three keys inside each `cves[]` row:**
`affected_ranges[]` (`product`, `introduced`, `fixed` or `last_affected`, optional
`scheme`), `fixed_versions[]`, `ranges_complete`. Versions are quoted text, and the
gate fails a YAML number. One verifier claim per row. Rejected: a claim per range
(it multiplies claims where ADR 0043 found the most defects).

**D11. "Only new entries" is a version constant in the tools, not a date.** Shape
checks fire wherever the new keys or a fence appear, since no entry on file has
them. Must-rules apply to entries of a fire whose prompt version is at least the
one that introduced them. Rejected: a date (a fire on the old prompt during the
push would fail), `schema: 2` on entries.

**D12. A product summary keeps its place and gets `summary_source`,** the address
of the vendor's product page or documentation it rests on, so that the verifier
can open it. The closing "(Publisher, date)" stays, as the six summaries on file
have it. The research worker returns the text with its passage, and the main agent
writes it. Rejected: the product page in the entry's `sources[]` (a source without
a claim in the body), a new spawn or agent.

### Part 5

**D13. The Detection part of a new entry is a list of `<Class>: <sign>`,** the
class from twelve `telemetry_classes` in `site/taxonomy.yaml`
(`report.gap-gate.md`, design, Part 5).

**D14. Code stands in a fenced block under its item,** indented into the item,
without an empty line before or inside it, one block per item at most. The fence
line says the format and the origin: `<format> derived`, or `<format> source
license=<id>`. Rejected: a frontmatter field (the parser drops blank and comment
lines of block text, and the fact would stand twice).

**D15. Formats: `sigma` and `commands` as shipped.** Any other format or query
language appears only when an instance's `detection.formats` names it. The rule
against indicators and against exploit code holds for every format. `commands`
check for signs of the behaviour, never for whether a product is installed
(operator decision 3). Reason: the operator's default is "a Sigma rule where the
sources support one, else the steps of a manual check", and the public repo names
no product's language.

**D16. "Checked" is not stored.** A `sigma` block that fails the structural check
fails the gate, so every published one has passed. The site says "structure
checked, not tested on live data" for `sigma` and "not checked, not tested" for
every other format.

**D17. An indicator in code is a verifier finding of the blocking kind,** and the
gate runs a strict indicator scan over every block. The ledger gives each block a
claim of its own.

**D18. The structure of the items is exported in `data/hunts.json` only**
(`detection_items[]` beside the unchanged `detection` text). Everywhere else the
text goes out as it is, with its code. Reason: an old Detection text must stay
byte identical, or export ids move for the whole store. This is less than the
task's "wherever the Detection line is exported", and the final report says so.

### Part 4

**D19. A provider is asked by S5 by default,** and by another agent only when the
config lists that role and the brief names the provider.

**D20. The composer writes the `tools:` line of an agent definition** from the
base list plus `mcp__<server>__*` for each provider of that role. With an empty
list the line is byte identical. Reason: a pinned list must name MCP tools
(`report.mcp-docs.md`). Rejected: a hand edit in the instance (it conflicts on
every pull), `mcpServers` in the frontmatter (for servers the main session does
not have).

**D21. The verifier reads the drop file, not the provider,** unless an instance
lists `verification`. The worker writes answers under `work/<run-id>/providers/`,
and the main agent copies what an entry cites to
`intel/<date>/provider-<id>-<ref>.md`. Reason: the existing contract, the
`closed-source` check and the verifier work unchanged.

### Part 6

**D22. The facts are published in parts of their own, `data/vulns/facts/`,**
listed in `index.json` with a sha256 like every part. Reason: the page loads the
day parts into memory and empties its store above 60 MiB, and 90 days with the
facts inside are 74 MiB. The task leaned to the existing parts "unless the
measurement says otherwise", and it does.

**D23. One new data file, `data/entries.json`:** every entry with its id, CVE ids
and `product:` keys, and one map of product names and summaries. Reason: no
existing file lists every entry, and 263 findings without a CVE name a product.
Rejected: saying in the contract that such a finding is matchable for 35 days.

**D24. Schemas are plain JSON Schema files under `site/schemas/`, checked by a
small function in the test suite.** No new package (ADR 0039).

**D25. The existing TLP marking of the STIX export stays.** The change is
additive, and operator decision 1 forbids a new field, not an old one.

## After the review of the facts stream, 2026-12-31

Source: `review.facts.md`. The store itself held (old rows get no line, a second
read writes nothing, a spoiled facts file never costs a row). Four must-fix items
and these decisions:

- **D26. A cut list says how much was left out.** A product carries `cpe_cut` and
  `ranges_cut` with the number of names and ranges left out. Nothing backfills, so
  the mark has to exist before the first line is written.
- **D27. A range with `changes[]` is never dropped.** Where the changes only repeat
  the fix, the range counts as clear. Otherwise the range is kept from its own
  bounds and `ranges_complete` is false. The first build dropped every such range
  (7.5% of the records lost one).
- **D28. A line that failed to write is retried and visible.** The store's first
  day is the earliest `seen` of a row that has a line. A row first seen on or
  after it without a line gets one at its next rebuild, and `vuln.py check` lists
  such rows. This keeps D2: no day constant in the code.
- **D29. The reopen mark of the store is 350 MB**, not 300. The review counts
  279 MB at 12 months against the 259 MB of the first record, and D27 adds ranges.
  One file stays at 16 MiB.
- **D30. Record 0084 amends 0050 in one point:** the history also holds a `weaker`
  event for a CVE no rule raised. The site and `vuln.py history` get words for
  such a line that claim no finding and no decision. The facts implementer takes
  `site/cve_history.py` for this one point.

## After the build of the site side of Detection, 2026-12-31

Source: `done.detect-site.md`. The four site suites pass, a second build writes
nothing, and no page or export of an entry on file changes but for the version
token of the stylesheet. Open points and what I decide:

- **D31. The key test learns an optional key.** `site/data_keys.json` names
  `detection_items` as optional, so that the first published entry in the list
  form does not break the test. The site implementer does it.
- **D32. The gate refuses in code what the build stops on.** The `detection-code`
  check runs the build's own stop patterns (a key-shaped string, a placeholder, an
  em dash, a refresh attribute) over each block, from one shared place. The
  detection implementer does it, after the stream that edits `tools/check_run.py`
  now has finished.
- **D33. The feed says the same about a block as the page:** one plain line with
  the format, the origin and the test status under each block. The page of a name
  shows items with their code, like the finding page.

## After the review of structured versions and product summaries, 2026-12-31

Source: `review.entry-facts.md`. Nothing on file moves (81,210 claims over 277
runs, 1,358 entries byte identical), and 86 real version strings pass the shape
check. Four must-fix items and these decisions:

- **D34. A range needs a start that the page states.** `introduced: "0"` only
  where the page gives the bound for the product without naming a branch ("all
  versions before X"). A bound for a branch whose start the page does not state
  gives no range: its fix goes into `fixed_versions`, and `ranges_complete` is
  false. A start is never computed and never written as a pattern ("11.x"). 399
  of 1,595 `affected` texts on file are of this kind, so a matcher will often get
  fixed versions without ranges, and the contract page says what to do then.
- **D35. A summary is written only for a product of this fire's new entries that
  had none.** The gate refuses any other change of a `summary` by a fire, and the
  ledger gives the verifier every summary the fire wrote.
- **D36. An unquoted version fails in the worker's file too,** and the digest
  hands versions on as text.
- **D37. Decision record 0085** for the structured versions of an entry and the
  summaries of products. The providers record becomes 0086.
- The reviewer's should-fix items are taken: a date-like unquoted version fails,
  a CVE row that a later update adds to a new entry owes the keys, ranges that
  contradict the row's own `affected` text are the verifier's finding, and the
  note of products without a summary lists all of them.

## After the review of the facts on the site, 2026-12-31

Source: `review.site-rows.md`. The stream lands: no must-fix. Row parts are byte
identical, every line of a real store of 3,532 lines stands in exactly one part,
every sha256 is right, a second build writes nothing, hostile text stays text.

- **D38. The site publishes every facts part of the store,** not only those of the
  rows it lists. The review found that the site held facts for the rows of its
  window only (about 90 days), so a matcher would have had three months. The
  budget of 100 MiB at 12 months, which the operator agreed, covers a year of
  facts (about 70 MiB and 430 to 470 files by the review's count). Row parts keep
  their window and their bytes. The page shows facts for a CVE whose row it lists.
- A damaged line never reads as "no facts on file" and never moves the first day.
  The site removes direction marks and zero-width characters from a text of a
  facts line, so its copy can differ from the store's by those characters.

## D38 withdrawn, 2026-12-31

- **D39 replaces D38. The site publishes the facts of the days whose rows it
  lists, as first built.** D38 was the coordinator's error: the review's "about
  70 MiB" was the size of the listed window, not of a year of all facts. All
  facts of the store are 261 MiB after 12 months by the implementer's count and
  by record 0084, and the 100 MiB the operator agreed would be reached on day
  140. The code for "all facts on the site" stays behind one setting, off by
  default, so the choice is the operator's and needs no new code. The index says
  as data from which day the site's facts are complete and names the repo's store
  (`state/cve_facts/`) as the complete set.


## After the review of the providers stream, 2026-12-31

Source: `review.providers.md`. Sound: the agent definitions and all managed blocks
are byte identical with an empty list, a filled list composes the same twice and
returns to its bytes on removal, no value breaks out of a block or the `tools:`
line, and the change in `tools/fork_sync.py` held in 14 scratch pulls.

- **D40. A provider file is known by what a fire writes into it, not by its
  name.** The first build reserved the prefix `provider-` under `intel/`, so a
  deployment without a provider would have skipped an operator's own drop of that
  name without a warning.
- **D41. With an empty list a fire reads no word about providers.** The first
  build added 135 words to the run prompt, 48 to the audit's and 124 to the S5
  mission as static text. They move into the composed blocks.
- The verifier asks a provider only where the provider lists it. Nothing tells a
  pinned subagent that tool search finds the tools, since the documentation
  leaves that untested. A slow provider is bounded by the runtime's own timeout
  per server, which the deployment guide names. `--check` fails on a tool added
  by hand to an agent's `tools:` line.

## After the review of Detection on the site, 2026-12-31

Source: `review.detect-site.md`. Does not land as it was: two must-fix, both small.
Old output holds (1,358 entries, no feed, STIX, MISP, CSV, `alerts.json` or
`briefbook.json` byte moved), hostile text is escaped everywhere, the cut keeps
blocks whole, a second build writes nothing.

- **D42. The entry card says the same about a code block as the page.** The card
  is the whole daily feed, half of every item of the item feeds and the `html` of
  `briefbook.json`, and it showed a block without its format, origin and test
  status. Only entries in the list form change.
- **D43. The gate scans what the build scans.** The build removes control
  characters and direction overrides before it looks for a key or a refresh
  attribute, and the gate looked at the text as written, so such a character
  inside a pattern passed the gate and stopped the build. A control character or
  direction override in a new entry's text is refused, and the stripped text is
  scanned too.
- The site reads a label-shaped text inside a fence as text, like the gate (the
  review's S1, a real second reading). The other should-fix items are taken.

## After the review of the data files and the matching contract, 2026-12-31

Source: `review.site-data.md`. The reviewer wrote a matcher of 58 lines from
`docs/matching.md` alone and decided 30 inventory rows against 411 real facts
lines and four scratch entries: every case came out as the page says. Lands after
three small fixes, each a place where the page promised what the data does not
hold.

- **D44. A single version that is a range in words makes its product
  incomplete.** About 3% of the items of `versions[]` are a range in one text
  ("3.1.9-3.6.3") on products marked complete, and a matcher that follows the
  page answered "miss" for an affected version. The item stays as the record
  writes it, and the product gets `ranges_complete: false`. The rule may err only
  towards `false`.
- **D45. `data/entries.json` says which entries no audit has verified.** 306 of
  1,358 entries are migrated ones that the site labels "not re-verified". The
  record carries the existing key `legacy_unverified`, and the page no longer
  calls every entry verified.
- **D46. A folded product record gives its target's id.** The page said that two
  records with one name give no id, and a folded record and its target share a
  name, so 15 real products got none. Follow `merged_into` first, then count.
- The page says how two products of one line that disagree are combined (the
  stronger result stands: hit before follow-up before miss), that `default:
  affected` gives a follow-up and never a hit, because unaffected ranges are not
  on a line, and that an entry without a CVE row is a follow-up.
