# Task context: make CTIPilot hold its data so that machines can match it

The operator's task of 2026-12-28, as every subagent of this change needs it. The
parts are in `task.parts.md`. The coordinator's decisions are in `decisions.md`.

## The goal

A later and separate project will match an organization's internal inventory against
CTIPilot and alert on a match. That match has to be deterministic first: a product, a
version and a range that either fit or do not. Agents come second, only for what the
deterministic match cannot settle.

That project is not part of this task. This task makes CTIPilot hold the information
in a form that makes it possible. Nothing here builds a matcher, an alert or a
connector.

Keep it small. Extend a file, field, tool or page that exists before you add a new
one. When two designs reach the goal, take the one with less code and fewer new
concepts, and report what you left out. A feature that nobody asked for in the task
is out of scope.

## Decisions the operator already took

1. **No TLP.** No `tlp` field, no publish guard, no marking by field. The site as a
   whole is to be access restricted, and that is the job of the host.
2. **No connectors.** The site and the repo call nothing. Everything lives in this
   repo, and other systems act when new data lands in it. No watchlist import, no
   enrichment or exposure provider, no webhook, no file drop.
3. **No presence checks.** No `presence_checks[]` or anything that says how to find
   a product on a host.
4. **Only from now on.** New fields appear on CVE rows and entries created after the
   change lands. No backfill. No file under `entries/`, `runs/` or `retros/` that
   exists today changes because of this task, and no existing CVE row is rewritten
   for it.
5. **Tool neutral in the public repo.** No commercial product, vendor schema or
   query language in code, docs, examples, tests or commit messages. Open standards
   only: CVE Record Format 5, CVSS vectors, CPE, PURL, SSVC, OSV style ranges, STIX,
   CSAF, Sigma. An organization's own instance may name its tools in its own config.
6. **Additive.** No existing key, file or URL is renamed or removed.
7. **Detection code is allowed, in the detection and hunting part only.** The
   operator, on 2026-12-28: "Code for detections is allowed, especially certain
   queries or similar. Allow this only for the detection / hunting part".
8. **The coordinator pushes when he sees fit.** The operator, on the same day: "The
   coordinator can push himself when he sees fit without my oversight, this repo is
   autonomously".
9. **The earlier draft of this task was a suggestion.** Include what serves the
   goal and leave the rest out.

## What exists today

Checked against commit `1d1d9d0` of 2026-12-28. Confirm each line before you build
on it.

- **The pipeline.** A scheduled routine reads `prompts/cti-run.md`. Its main agent
  spawns `cti-research` subagents for the domains S1 to S4, plus S5 (closed source
  drops under `intel/`), S6 (computed advisories) and S8 (the vulnerability stream).
  It writes one Markdown entry per finding, and `cti-verification` subagents check
  every claim against its source. `site/build.py` builds a static site on every
  push to `main`. A weekly audit corrects and improves.
- **Every CVE is already a row.** `tools/vuln.py` reads six public sources (the CVE
  list, CISA KEV, EPSS, ENISA EUVD, Microsoft, GitHub advisories) without a model
  and keeps one row per CVE in `state/cves/`, as JSON lines by day of publication.
  Rows start with CVEs published on 2026-11-27. At the commit above: 23,543 rows,
  8 MB, about 340 bytes a row, about 700 new rows a day.
- **A row holds** vendor and product as the record writes them, one score as
  `[number, version, by]`, `way` (three letters of the vector), `exploited {by,
  since}`, `poc`, CISA's `auto` and `impact`, the advisory address and the sources.
  It holds no vector, no second score, no CPE and no version range.
- **The rows are published.** `data/vulns/` carries them in parts under 4 MiB with
  `schema: 1`: `index.json` (sources, holes, rules, counts, the list of parts),
  `decided.json`, `day/<date>.json` for 90 days, `older.json`, `on-file.json`.
  The page `/vulnerabilities/` loads them and filters by text.
- **The estate layer already matches deterministically.** `tools/vuln_engine.py`
  reads version ranges from CVE records and answers `affected`, `fixed-installed`,
  `not-affected` or `cannot-tell` for the products of `attack_surface` in
  `config/org-profile.yaml`. It has version schemes, a second reader and tested
  cases under `tools/fixtures/vuln/`. Reuse its reading of ranges. Do not write a
  second parser.
- **Names.** `config/product-names.yaml` gives one id per product and vendor
  (`product:<slug>`, `vendor:<slug>`) and CPE and PURL names without versions for
  the products it knows. The docs say they are never used to match, because authors
  of CVE records spell CPE names in their own ways.
- **Config reaches the agents through composition.** `tools/compose_prompts.py`
  renders `config/org-profile.yaml` into the `ORG-PROFILE` blocks of
  `prompts/cti-run.md`, `prompts/verification.md` and both agent definitions.
  Nobody edits those blocks by hand.
- **Closed source intelligence arrives as files.** A script of the operator drops
  documents under `intel/<date>/`. Entries cite them in `closed_sources` without a
  link, and the verifier reads the drop file as ground truth (`intel/README.md`).
- **Detection is prose.** Each entry has a `**Detection:**` line: the telemetry
  class first, a platform anchor as an example, then the sign to look for.
  `data/hunts.json` carries it as Markdown. Rule code is forbidden in entries
  (prime directive 3 of `prompts/cti-run.md`, ADR 0001), and `docs/goals.md` lists
  detection rules as a non-goal. Decision 7 changes this for the detection part.
- **Products have no description.** `product:` records in `entities/registry.yaml`
  come from `tools/sync_products.py`. Their `summary` is optional, and 6 of 1,120
  have one.
- **The site** is 284.1 MiB in 15,149 files. The build warns above 700 MiB
  (`SITE_SIZE_WARN_MIB`).

## Where the earlier draft of the task was wrong

| Claim | What the repo shows |
|---|---|
| No schema version in the JSON files | Entries and `data/vulns/*` carry `schema: 1`. `cves.json`, `alerts.json`, `hunts.json` and the other files under `data/` carry none. Use the key `schema`, which exists, and not a new `schema_version` |
| No vendor field, no CPE | Rows have `vendor` and `product`. The naming table has CPE and PURL for known products. Missing: CPE and ranges per CVE, as the record states them |
| No per-CVE export outside the findings | `data/vulns/` covers every row |
| No EPSS | EPSS is read on every fire and kept out of the rows on purpose: it changes for every CVE every day, so every file would change every day (`docs/pipeline.md`, Vulnerability rows) |
| A page per CVE | Rejected already: about 700 a day would pass the size limit of the site in seven weeks (`docs/vulnerability-layer.md`, Not built, and why) |
| TLP on every file | Contradicts a hard rule of `CLAUDE.md` |
| Structured Sigma or YARA rules per finding | Banned today by ADR 0001 and a stated non-goal. The operator has now allowed detection code in the detection and hunting part (decision 7, part 5) |

True as stated: CVSS is one score without a vector, exploitation in `cves.json` is
a flag, affected and fixed versions of an entry are free text, detection content is
Markdown only.

## Repo rules that bind this change

- **Fires keep running** on `main` several times a day. Run no command that writes
  pipeline state (`vuln.py stream`, `watch`, `update`, `close`, anything under
  `tools/publish_run.py`). Use scratch folders (`$TMPDIR`), fixtures and `replay`.
- **No file under `entries/`, `runs/` or `retros/` changes.** No existing row under
  `state/cves/` is rewritten.
- **Prompts and agent definitions:** banner bump, `prompts/CHANGELOG.md` entry and
  the edit in one commit, `cti-run.md` and `quality-audit.md` in lockstep
  (`.claude/rules/prompt-editing.md`).
- **Decisions:** read the record before you change what it covers. A change that
  creates or reverses one writes a new record with `tools/adr.py`. Relevant: 0001,
  0008, 0030, 0044, 0045, 0048, 0056, 0062, 0071 to 0074, 0079, 0081.
- **Config:** a new key ships empty, and empty means the behaviour of today. Never
  edit an `ORG-PROFILE` block by hand: `python3 tools/compose_prompts.py --write`
  and commit the composed files in the same commit. A new top level path needs a
  line in `config/fork-manifest.yaml`.
- **Gates:** `python3 tools/check_run.py --all` ends with 0 warnings and 0
  failures, and the build is free of warnings. No site identity literal in
  `site/build.py` (identity comes from `config/branding.yaml`).
- **No IOCs** in entries, and no internal data, credentials or hostnames in
  commits, logs or work files.
- **Sources:** respect the rate limits and terms of every public source, cache,
  use conditional requests, and add the attribution a source asks for.
- **Large shared files** (`site/build.py` 12,667 lines, `tools/check_run.py` 8,411,
  `prompts/cti-run.md` 1,000, `docs/pipeline.md` 1,958, `tools/compose_prompts.py`
  2,136): read them by section and by search, never whole.
- **Writing style of the repo:** plain short sentences, no em dash anywhere a
  reader sees it, no commercial product names.
- **Git:** never check out or push `main`, never `git add -A`. A subagent commits
  only when its brief says so.

## Definition of done (of the whole change)

- Every existing feed still validates, with unchanged URLs and keys.
- A CVE row first read after the change carries the new facts or an explicit
  status for what no source states. Rows from before are unchanged, and
  `index.json` names the first day.
- `git diff` shows no change to an entry, run record or retrospective that
  existed before the change.
- With the new config keys empty, the composed prompts differ from today's only by
  the deliberate prompt edits, and a fire changes only in what the task asks for.
- A new entry has structured ranges where its sources state them, a description
  for each of its products where a source gives one, and Detection items in the
  fixed form. Code stands in its detection part and nowhere else.
- The contract page exists and its matching test passes on fixtures.
- Site and repo stay inside the budget of the plan, measured after the change.
- These pass: `python3 tools/check_run.py --all`, `python3 site/build.py` twice
  with no write on the second run, `python3 site/test_build.py`,
  `python3 tools/compose_prompts.py --check`,
  `python3 tools/test_prompt_commands.py`, the `tools/test_vuln*.py` files,
  `python3 tools/test_fork_sync.py` and `python3 tools/adr.py check`.
- No commercial product is named anywhere in the change.
