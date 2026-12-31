# Matchable data: final report

Task of 2026-12-28, closed 2026-12-31. Branch `claude/steady-heron-r7m2`, 33 commits
ahead of `main` (`6626fbbfc`, merged), nothing pushed. Decisions: `decisions.md`
(D1 to D46). Every stream has a brief (`spawn.*.md`), a report of its implementer
(`done.*.md`) and an independent review (`review.*.md`) in this folder.

## What changed, by part

**Part 1, the facts of a CVE.** A store beside the rows, `state/cve_facts/`, one
line per CVE in a file with the name of its row's file. A line holds every score,
the KEV listing, the links, and each product with its ids, CPE names, package,
ranges, single versions, fixed versions and `ranges_complete`. It is written when
a row is new on file and kept current. Lists are cut at 50 with the number cut.
A product one of whose single versions may be a range in words is never complete.
`tools/vuln_facts.py` (new), `tools/vuln*.py`, `tools/merge_state.py`,
`tools/publish_run.py`. Record 0084.

**Parts 2 and 3, versions as data and what a product is.** The `cves[]` rows of a
new entry carry `affected_ranges[]`, `fixed_versions[]` and `ranges_complete`,
transcribed from the cited pages and verified with the entry. A range needs a
start the page states. A fire writes `summary` and `summary_source` for a product
of its own new entries that had none. Prompt v4.172, record 0085.

**Part 4, intel providers.** `intel_providers` in `config/org-profile.yaml`, empty
as shipped. The composer writes the instructions and the `tools:` line of the
agents, a fire writes the answer into a drop file the verifier can read, and the
run record says which provider was read. With an empty list the prompts hold no
word about providers. Prompt v4.173, record 0086.

**Part 5, detection.** A new entry writes `**Detection:**` as a list of
`- <Class>: <sign>` items over 12 telemetry classes. Code stands only in a fenced
block under such an item, with its format and origin on the fence line. The gate
refuses indicators in it, anything the build would stop or warn on, a second
Detection part, and control or zero-width characters. The site shows each block
with a line on format, origin and test status, on the page, the card and the
feeds, and `data/hunts.json` carries `detection_items[]`. Prompt v4.171, record
0083 (rests on operator decision 7).

**Part 6, the site.** Facts parts under `data/vulns/facts/` with `sha256` in the
index and a `coverage` block. `data/entries.json`, one record per entry with its
products by id. `schema: 1` on 12 data files. Five JSON Schemas under
`data/schemas/`, checked with the standard library. The finding page shows
versions as data. `docs/matching.md` is the contract for a consumer, proven by one
test that matches an invented inventory with nothing but its rules.

## What was left out, and why

- TLP, connectors, presence checks, a matcher, an alert: operator decisions 1 to 3
  and the task.
- Any backfill. No file under `entries/`, `runs/`, `retros/`, `entities/` or
  `state/` differs from `main`.
- A date on a score, a converted CPE name, a built address or package URL,
  `cpeApplicability`, `unaffected` entries, EPSS in a file: only what a source
  states is stored.
- Detection items as structure in STIX, MISP, feeds and alerts: the text with its
  code goes everywhere, the structure stands in `data/hunts.json` only.
- Every facts line on the site: 261 MiB in 12 months. The site holds the lines of
  the rows it lists, the repository holds all (`FACTS_ON_SITE` is the switch).
- Products of other parties in a CVE record (3.3% of records).

Deviations from the draft: facts beside the rows and not in them, facts in parts
of their own on the site, no score date, one new data file, item structure in one
file only.

## What is open

1. **The push.** This session cannot push (the key is hidden from its sandbox).
   Push `claude/steady-heron-r7m2`. It must reach `main` before
   `claude/local-runner-host-neutral`, which holds records 0087 and 0088 and
   prompt v4.174.
2. **Watch the next fire and the next CVE watch.** No phase was pushed, so none
   was watched. The first watch after the merge creates `state/cve_facts/`. The
   first new entry with a CVE shows whether fires write ranges, the Detection list
   and summaries as the prompts ask.
3. **Layout by hand.** No browser starts in the sandbox: the Detection block, the
   versions part of the finding page, the facts on `/vulnerabilities/` and
   `/about/docs/matching/` at 390 and 1440 px.
4. **Providers were never called.** Tested on an invented provider. The call
   limit and the query rule are prompt rules, no tool enforces them.
5. **Known limits.** An owed facts line is retried only when its record is read
   again (`vuln.py check` lists owed lines). 47 records in thirty days (0.22%)
   lose a range that has `changes[]`. A built-in tool added by hand to the
   research agent's `tools:` line is not caught by `compose_prompts.py --check`.
   The strict scan of detection code refuses host-shaped names, cloud service
   names among them.
6. **For the operator to know.** An indicator in an entry's prose is now a
   blocking finding of the verifier. 31 claims in 11 existing entries are always
   read by audits. A wrong product summary on file is reported in the run record
   and the gate fails a run that changes one. `sync_products.py --check` reports
   form-only drift from `main` on three product records, untouched here.
7. Names of open-source platforms stay in older decision records, in
   `docs/vulnerability-layer.md` and in `prompts/architecture-challenge.md`:
   accepted records are not rewritten, and one of them is a configured source.

## Pushed, and how fires went

Nothing was pushed. No fire ran on this work.

## Decision records

| Record | Subject | Status |
|---|---|---|
| 0083 | Detection code is allowed in the detection part of an entry (amends 0001, 0008) | accepted |
| 0084 | The facts of a CVE stand in a store beside the rows, and the site's facts parts (amends 0050) | accepted |
| 0085 | New entries carry their versions as data, a fire says what a product is, and the machine files | accepted |
| 0086 | An intel provider is named in the profile and asked over MCP | accepted |

## Coverage

| | |
|---|---|
| Sources of the rows | 6: the CVE list, CISA KEV, EPSS (read, not stored), EUVD, Microsoft and GitHub advisories |
| First day of rows | 2026-11-27 |
| Rows on file | 25,977 |
| Rows with a facts line | 0. The store starts with the first watch or fire after the merge. No row from before gets one |
| Entries with structured ranges | 0 of 1,358. They start with the first new entry at v4.172 or later |
| Entries no audit has verified | 306 of 1,358, marked `legacy_unverified` |
| Products with a description | 6 of 1,139 |
| Products with a CPE name, a package URL | 22, 3 |
| Measured on one week of records (2,995 lines, 4,397 products) | 6% with a product id, 23% a CPE name, 18% a package name |
| Records with every product complete, thirty days | 68.6% |

## Size

| | Before | After | 12 months | 24 months |
|---|---|---|---|---|
| Site | 294.7 MiB, 15,734 files | 296.6 MiB, 15,770 files | 803 MiB (684 to 864) | 1,246 MiB (1,008 to 1,368) |
| of it, facts parts | 0 | 0 until the store has lines | about 62 MiB once the 90-day window is full, then flat | the same |
| of it, `data/entries.json` | 0 | 1.3 MiB | about 3.5 MiB | about 6 MiB |
| `state/` | 12.7 MiB on 2026-12-28 | 14.7 MiB, all of the growth from `main` | | |
| `state/cves/` | 8.8 MiB | unchanged | 105 MB | 202 MB |
| `state/cve_facts/` | none | none | 274 MB | about 550 MB, past the 350 MB reopen mark at about month 15 |

The site's own growth (37 MiB a month) is most of the projection and is not part
of this task, by the operator's answer of 2026-12-28. The site was 284.1 MiB on
2026-12-28. The rise to 294.7 MiB came with the merge of `main`: each stream
measured the site before and after its own change.

## Gates, on the merged tree

`check_run.py --all`: 40 pass, 1 warning, 0 fail. The warning is `main`'s own (the
duration of audit run `2026-12-27T1406Z-audit`). Site build twice: the second
writes nothing, no warning. `site/test_build.py`, `test_components`,
`test_cve_pages` 288, `test_exports_guidance` 53. Tools: `test_check_run` 134,
`test_claim_ledger` 73, `test_entry_record` 46, `test_vuln` 136, `test_vuln_rows`
76, `test_vuln_feeds` 34, `test_vuln_known` 32, `test_publish_run` 38,
`test_fork_sync` 30, `test_run_record` 35, `test_filled_profile` 54,
`test_prompt_commands` 8, six smaller suites. Composition in sync, 86 decision
records with 0 problems.
