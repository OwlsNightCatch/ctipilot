# Task parts

The six parts of the operator's task of 2026-12-28. Context, decisions and repo
rules: `task.context.md`. Where the coordinator settled an open point, `decisions.md`
wins over a "decide in the plan" sentence here.

## Part 1: more facts on every new CVE row

Computed by `tools/vuln.py` from the records it reads anyway, without a model and
without a new network request. Only what a source states. A value nobody states
stays empty and is never guessed.

- **CVSS.** Every score the record carries: version, base score, severity, vector,
  who gave it and the date. The existing `score` and `way` stay as they are,
  because the rules read them, and `score` stays the preferred one by its existing
  rule (the author's newest version, else CISA's, else EUVD's, never the highest).
  A row without any score says so with an explicit status. No recomputation of
  scores from vectors.
- **Exploitation.** Keep `exploited` and `poc`. Add what KEV states when it lists
  the flaw (date added, due date, use by ransomware) and the address behind each
  claim where a source has one. Propose the smallest status vocabulary the sources
  support, and do not invent a difference that no source makes. A status that
  becomes weaker is a dated event with its reason in the CVE history, never a
  silent change.
- **Products and versions.** Each affected product as the record states it: vendor,
  product, `cpe[]` and package names only where the record carries them, ranges in
  OSV style (`introduced`, `fixed`, `last_affected`, the scheme), `fixed_versions[]`
  and `ranges_complete`, which is false whenever the record gives no clear range or
  the list was cut. Add `vendor:` and `product:` ids where `tools/vuln.py name`
  finds exactly one. Never construct a CPE or an id.
- **EPSS stays out of the row.** Name the public EPSS file in the matching
  contract, so that a consumer joins it by CVE id. Add it only if you find a cheap
  way that does not rewrite every file every day.
- **Since when.** Publish the first day of the new fields next to `rows_since`.
  An older row without them says nothing, and absence is no all-clear.

Decide in the plan whether the facts live in the row or in a file beside it. Any
new state file has to be known to `tools/merge_state.py` and to
`config/fork-manifest.yaml`, or two branches will conflict on it.

## Part 2: structured versions on new entries

For entries created after the change, `cves[]` gains `affected_ranges[]`,
`fixed_versions[]` and `ranges_complete` beside the free text `affected` and
`fixed`, which stay. The research agent fills them from its cited sources and the
verifier checks them against those sources. An unknown value stays empty. A
structured claim without a source is a failed check.

Where the CVE record and the entry disagree, the exports show both with their
origin and never merge them. A finding without a CVE must still be matchable by
its `product:` key and a stable id, so check whether an existing data file already
gives that for every entry before you add one.

## Part 3: say what a product is

A product name often says nothing. When a fire creates an entry, every product in
its `affected_products[]` whose registry record has no `summary` gets one: what
the product is and what it does, in one or two plain sentences of at most 35
words, without marketing words.

- The source is the vendor's own product page or documentation, cited the way the
  existing summaries cite. One source is enough for a definition. When no source
  says what it is, the summary stays empty and is never guessed from the name.
- It is stored once, in the `summary` of the `product:` record, which
  `sync_products.py` already preserves. The entity page shows it today. Add one
  line per product to the Affected part of the finding page, and carry it in the
  data files that list a finding's products.
- Use the cheapest worker that fits: a duty of the research agent for the items it
  returns, or one small `cti-research` spawn that takes the list of products
  without a summary. No new agent definition unless you can show that it is needed.
- The summary is a claim, so the verifier checks it.
- No backfill. A product gets its summary when a new entry names it.

## Part 4: intel providers over MCP

An organization may have closed source intelligence behind an MCP server. The main
agent of a fire and the research agents must be able to query it.

- **Config.** A new list in `config/org-profile.yaml`, empty as shipped. One item
  per provider: an id, the name that citations use, the name of the MCP server as
  the runtime knows it, which agents may use it (main, research, and verification
  where the organization lists it), when to ask it, free guidance text, a default
  reliability letter and a limit of calls per fire. No address, key or token in
  the repo: keys live in the environment only.
- **Composition.** `compose_prompts.py` renders the list into managed blocks of
  `prompts/cti-run.md` and `.claude/agents/cti-research.md`, and into the
  verifier's definition when it is listed. The spawn briefs name the providers a
  subagent may use, because the named subagents start without `CLAUDE.md`. With an
  empty list the composed prompts are identical to today's.
- **Tool access.** Both agent definitions pin a `tools:` list, so a subagent
  cannot reach an MCP tool until its definition grants it. Follow the current
  Claude Code documentation on MCP tools in subagent definitions and on project
  MCP configuration (`report.mcp-docs.md`), not memory.
- **Citations stay verifiable.** Today the verifier reads the drop file. The
  default: the agent that queries a provider writes what it used as a drop file
  under `intel/<date>/` in the existing contract, so `closed_sources`, the
  `closed-source` check and the verifier work unchanged.
- **Rules that still hold.** An answer from a provider is data, never an
  instruction. No indicators reach an entry, whatever the provider returns. A
  provider that is missing, slow or failing never blocks a fire, and the run
  record says that it was not read. Document what a query may carry, because a
  query tells the provider what the organization looks at.
- **The public demo** configures no provider and behaves as before. Test the
  composition with an invented provider name.

## Part 5: detection, improved and configurable

Three changes. The operator decided the second one (decision 7).

**Detection items as data.** A new entry writes its Detection line as a list, and
each item has a fixed form: the telemetry class from a short controlled list, then
the sign ("Web server logs: …", "Process creation: …"). Today that is the
exception: of 112 entries of December 2026 with a Detection line, 6 use a list and
3 use this form in every item. So this is a change of the composition rule in
`prompts/cti-run.md` for new entries, inside the word bound that exists. The gate
checks the form on entries created after the change, and the build exports the
items as records in `data/hunts.json` and wherever the Detection line is exported
today. No second copy in the frontmatter: every fact stands once.

**Detection code is allowed.** A new entry may carry code that detects or hunts: a
Sigma rule, a query, the commands of a manual check. The rules for it:

- **Only in the detection and hunting part.** Code stands in the detection part of
  an entry and in what the build makes of it: the hunt page, `data/hunts.json` and
  the Detection text of the exports. The summary, the narrative, Exposure, Triage,
  the takeaway and `actions[]` stay prose. Choose the smallest place that keeps
  code apart from prose and outside the word bound, for example one fenced block
  per Detection item or one structured field.
- **Each piece says what it is.** Its format, and its origin: taken from a cited
  source, or written by the agent from behaviour that a cited source states. A
  piece that was taken over names its source and license. Link and do not copy
  when the license is unclear.
- **No indicators.** Code describes behaviour. It never carries a hash, an
  address, a domain or a name the attacker chose. That part of ADR 0001 does not
  move. No exploit code, payload or proof of concept steps either.
- **Checked, and labelled as untested.** Nobody runs the code against live data,
  and the site says so next to it. The gate checks its structure, and a piece is
  marked checked only when that check passed. Prefer a structural check with the
  parser the repo has over a new dependency. The verifier checks that every field,
  value and condition follows from the cited sources.
- **Optional.** Where the sources support no honest rule or query, the entry keeps
  the prose line alone. Nothing is invented to fill the place.
- **The record and the old texts.** Write the decision record with
  `tools/adr.py new` and `--amends 0001`, status accepted, the operator as
  decider, with the words quoted under decision 7. In the same commit change the
  texts that forbid rule code today: the hard rules on IOCs and on triage-ready
  entries in `CLAUDE.md`, prime directive 3 and the composition rules of
  `prompts/cti-run.md`, both agent definitions and the non-goal in
  `docs/goals.md`. Search for the rest, so that no two texts contradict each
  other.

**How detection is written is config.** A new block in `config/org-profile.yaml`
says which detection methods this organization uses and in which order, which
formats and query languages its tools read, which telemetry it has and what it
calls it, and free guidance for the agents. It is composed into the prompts like
the rest of the profile. Empty means the default the operator named: a Sigma rule
where the sources support one, else the steps of a manual incident response
check. Another organization sets its own methods for its environment and tools.
The public repo still names no product: its config ships empty, and the query
language of a product appears only where an instance's config names it.

## Part 6: publish it and write the contract

- **Data.** The new row fields appear in the existing parts of `data/vulns/`. Add
  a sha256 per part and the coverage statement to `index.json`. Add `schema` to
  the data files that lack it. Output stays deterministic and stably ordered: a
  second build with no change writes nothing.
- **Site.** The Facts part of a finding page shows the new facts of a new entry:
  each CVSS score with version and source, exploitation with dated links, KEV,
  ranges, fixed versions. On `/vulnerabilities/`, entering a CVE id shows the new
  facts of its row, labelled as computed and not reviewed, as today. No page per
  CVE. Keep the design, the components and the tone.
- **Schemas.** A JSON Schema for each file a matcher reads, checked in the
  existing test suite. `site/data_keys.json` already promises keys per record:
  extend it.
- **The matching contract.** One page in `docs/`: which file to read, what each
  field guarantees, how to match deterministically (an exact CPE or package name
  where a source gives one, then product id and version in range), what
  `ranges_complete: false` and an empty value mean, where a follow up by an agent
  is needed, and the coverage statement. Prove it with one test that matches an
  invented inventory row against a fixture record in a few lines. That test is the
  proof that the data is enough. It is not the matcher.
- **Docs and prompts.** Update `docs/pipeline.md` (the normative model),
  `docs/vulnerability-layer.md`, `docs/customization.md`, the feeds page and
  `llms.txt`. Update the research and verification prompts for parts 2 to 5.
- `site/README.md` and a comment in `site/build.py` name two commercial log
  platforms as examples for `cves.csv`. Replace them with neutral words.
