# Plan: matchable data

Written 2026-12-31 from the six step 1 reports in this folder and the measurement
`docs/measurements/2026-12-28-matchable-data-size.md`. The reasons and the rejected
alternatives are in `decisions.md`. Reports are cited as `report.<name>.md § n`.

## The two sections of the task, confirmed or corrected

"What exists today" holds at `f218f53`, with these corrections:

- A row file above 4 MiB is refused, and then that fire writes no row at all
  (`tools/vuln_rows.py`, `report.gap-vuln.md` § 13).
- The site publishes a fixed list of row keys (`site/cve_stream.py` `_KEPT`), so a
  new row key is not published by itself.
- `rows_since` is not a constant. It follows the 90 days the site lists and moves
  from 2027-02-25.
- Rows are rewritten every day for their own reasons (a new score, a KEV listing).
- `tools/vuln_engine.py` has no reusable range reader. Its reading is inline and
  needs an installed version.
- Part 3 already happens in part: the fire of 2026-12-28 wrote five product
  summaries and its verifier read them. They cite a page the entry cites.
- The ban on rule code stands in two accepted records (0001, 0008), in
  `tools/compose_prompts.py` and in 16 texts (`report.gap-prompts.md` § 4a). The
  gate has no check for it.
- No data file lists every entry with its `product:` keys. 263 findings without a
  CVE name a product.
- No JSON Schema validator is installed, and no test proves that a second build
  writes nothing.

"Where the earlier draft was wrong" holds as written.

## Coverage, in words a consumer can rely on

Six public sources feed one row per CVE: the CVE list, CISA KEV, EPSS (read, not
stored), ENISA EUVD, Microsoft and GitHub advisories. Rows start with CVEs
published on 2026-11-27. Older CVEs get a row only when they change after that day.
A missing row is no all-clear. The facts of this change exist only for rows first
written after it lands. The full statement, with the holes of each source, is in
`report.gap-vuln.md` § 10 and goes to the contract page.

## The design in short

1. **Part 1.** The new facts stand in a second store beside the rows:
   `state/cve_facts/<YYYY>/<YYYY-MM-DD>.jsonl`, one line per CVE, by the same day
   as its row. A line is written when new code creates a row, and from then on it
   is kept current. Rows keep their shape and their files.
2. **Part 6, rows.** The site publishes the facts in parts of their own under
   `data/vulns/facts/`, listed in `index.json` with a sha256. The page loads one
   only when a reader enters a CVE id.
3. **Part 2.** Three keys in each `cves[]` row of a new entry, with the range keys
   of Part 1.
4. **Part 3.** `summary` stays on the `product:` record and gets `summary_source`,
   the address of the page it rests on.
5. **Part 5.** The Detection part of a new entry is a list of `<Class>: <sign>`.
   Code stands in a fenced block under its item. One parser serves the gate, the
   ledger and the site.
6. **Part 4.** `intel_providers` in the profile, composed into the prompts and
   into the `tools:` line of the agents a provider lists. Cited answers become
   drop files under `intel/<date>/`.
7. **Part 6, the rest.** One new file `data/entries.json`, `schema: 1` on the data
   files with an object at the top, schemas under `site/schemas/`, the contract
   page with its test.

## Streams, owners and order

Two streams at most run at the same time, with disjoint files, in this checkout.
Each stream gets a fresh reviewer. The coordinator commits by path after the
review.

| Wave | Stream | Part | Owns | Decision record |
|---|---|---|---|---|
| 1 | `facts` | 1 | `tools/vuln*.py`, `tools/merge_state.py`, `tools/fixtures/vuln/`, their tests, `docs/vulnerability-layer.md`, `docs/pipeline.md` § Vulnerability rows | 0082 |
| 1 | `detect` | 5, prompt and gate side | `prompts/`, `.claude/agents/`, `CLAUDE.md`, `docs/goals.md`, `tools/word_budget.py`, `tools/check_run.py`, `tools/claim_ledger.py`, `tools/compose_prompts.py`, `config/org-profile.yaml`, `site/taxonomy.yaml`, `site/content_model.py` | 0083, amends 0001 and 0008 |
| 2 | `detect-site` | 5, site side | `site/build.py`, `site/reader_view.py`, `site/components.py`, site tests | |
| 2 | `entry-facts` | 2 and 3, prompt and gate side | the `detect` files, plus `tools/sync_products.py`, `tools/lookup.py`, `tools/findings_close.py` | |
| 3 | `providers` | 4 | `tools/compose_prompts.py`, `config/org-profile.yaml`, `prompts/`, `.claude/agents/`, `tools/fork_sync.py`, `tools/publish_run.py`, `intel/README.md`, docs | 0084 |
| 3 | `site-rows` | 6, rows | `site/cve_stream.py`, `site/assets/js/vulns.js`, `site/test_cve_pages.py` | |
| 4 | `site-data` | 6, the rest, and the export sides of 2 and 3 | `site/build.py`, `site/data_keys.json`, `site/schemas/`, the contract page, `docs/`, `llms.txt`, the feeds page | |

Prompt versions: `detect` takes v4.170, `entry-facts` v4.171, `providers` v4.172,
each with its changelog entry and `quality-audit.md` in lockstep. A stream that
finds a higher version on `main` takes the next free one.

## Tests and gates

Per stream: tests first in the `tools/test_<name>.py` that exists, then the
commands of the definition of done that the stream can affect. At integration the
coordinator runs all of them: `check_run.py --all`, the build twice, `site/
test_build.py`, `compose_prompts.py --check`, `test_prompt_commands.py`, the
`test_vuln*.py` files, `test_fork_sync.py`, `adr.py check`.

## Pushing

The task lets the coordinator push each phase. This session cannot: the sandbox
hides the SSH key. So each wave is committed on `claude/steady-heron-r7m2`, and the
operator pushes. Until then no fire runs the change, so "watch the next fire" is
open for every phase. `detect` and `detect-site` must reach `main` in one push.

## Size budget, for 12 months (operator, 2026-12-28)

| What | Budget | Measured need at 12 months |
|---|---|---|
| `state/cves/`, rows | 200 MB, the mark of ADR 0074, unchanged | 105 MB |
| `state/cve_facts/` | 350 MB (was 300 MB until the review of 2026-12-31) | about 279 MB by the review's count, final number in record 0084 |
| One facts file | 16 MiB | 5.0 MiB on a patch day of 2,774 rows |
| One row file | 4 MiB, unchanged | 1.04 MiB |
| The facts on the site | 100 MiB, in parts the page does not load | 64 MiB, once |
| The site as a whole | the 700 MiB mark stays | passes it in October 2027 with the change, in November 2027 without |

The site's own growth of about 37 MiB a month is a separate task, due before
October 2027. Keeping the facts for 90 days only would hold `state/cve_facts/`
near 70 MB. It deletes data, so it is the operator's decision and not in this plan.

## Left out

- A date on a score: the record has none, only the date of its container.
- An address built from an EUVD id, a converted CPE name, a built package URL.
- `cpeApplicability`, the `unaffected` entries, ranges of GitHub advisories
  without a CVE.
- A key for "assessed, no exploitation known": readable from the row.
- EPSS in any file: the contract names the public file.
- Detection items in STIX, MISP, the feeds and the alert file as structure: the
  text with its code goes everywhere, the items stand in `data/hunts.json` only.
- A backfill of any kind, a tool that writes product summaries, a new agent.
