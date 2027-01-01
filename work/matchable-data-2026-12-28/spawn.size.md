# Brief: measure the size (step 1a)

Read `work/matchable-data-2026-12-28/task.context.md` first (goal, what exists, repo
rules), then `task.parts.md` § Part 1.

## Goal

The operator wants to know how large the site and the repo become before anything
is designed. You measure, project and compare with the limits. You change no code
and no pipeline state. Scratch goes to `$TMPDIR/matchable-size/`, never into the
repo, except the two files named under "What you write".

## What to measure

1. **Today's site.** `python3 site/build.py` prints the size and the file count.
   Find where it writes first (it must be a gitignored folder) and report the
   largest folders, the build time and whether a second run with no change writes
   nothing. Also today's `state/`, `state/cves/`, rows and bytes per row, `.git`
   (`git count-objects -vH`), the working tree.
2. **A real sample.** Find how `tools/vuln.py` and `tools/vuln_sources.py` get CVE
   records (which address, which cache). Take the CVE Record Format 5 records
   behind seven consecutive days of rows under `state/cves/` (about 5,000). Prefer
   a cache the repo already has. Else fetch from the same public source the tool
   uses, politely (one bulk or delta file is better than 5,000 requests, a small
   delay between requests, stop and report if the host refuses). If no network
   path works, say so and fall back to the largest sample you can get.
   For each record write the candidate record below as compact JSON and report
   bytes raw and gzipped: mean, median, 95th percentile, maximum, the ten largest
   with their CVE ids and why they are large (some records list hundreds of
   ranges), and the share of records with: no score, more than one score, at least
   one CPE, at least one package name, at least one clear range, only
   free text versions.
3. **Variants.** The same numbers for: (a) everything, (b) ranges cut at 20 per
   product and at 50 per product with `ranges_complete: false`, (c) products cut
   at 20 per record. And for the two storage designs: the facts inside the row
   (one line per CVE in the day file that exists) against a second file per day
   beside it.
4. **Projection for 12 and 24 months** at the measured rows per day: the site
   (today's growth without the change, plus the change inside the window that is
   published today: 90 days of rows and every decided row), `state/` in the
   working tree, the git history, and the bytes one fire rewrites (which day files
   a fire touches and how large they are). Check how the published parts are cut
   below 4 MiB and what larger rows do to the number of parts.
5. **Comparison with the limits.** GitHub Pages: site at most 1 GB, a deployment
   times out after 10 minutes, bandwidth soft limit 100 GB a month, 1 GB the
   recommended size of the source repository. The repo's own marks: 700 MiB for
   the site (`SITE_SIZE_WARN_MIB`), 4 MiB for one data part, 200 MB for
   `state/cves/` (the reopen condition of ADR 0074, read it). The file count,
   because some static hosts stop at 20,000 files.

## The candidate record (what the new facts of a row would be)

```json
{"cvss": [{"v": "3.1", "score": 9.8, "sev": "CRITICAL", "vector": "CVSS:3.1/AV:N/...", "by": "cna", "at": "2026-12-20"}],
 "kev": {"added": "2026-12-21", "due": "2027-01-11", "ransomware": "Known"},
 "refs": {"exploited": ["https://..."], "poc": ["https://..."]},
 "affected": [{"vendor": "...", "product": "...", "cpe": ["cpe:2.3:..."],
   "package": {"ecosystem": "npm", "name": "..."},
   "ranges": [{"scheme": "semver", "introduced": "0", "fixed": "1.2.3"}, {"scheme": "custom", "last_affected": "4.1"}],
   "fixed_versions": ["1.2.3"], "ranges_complete": true,
   "vendor_id": "vendor:...", "product_id": "product:..."}]}
```

`by` is the container that gave the score (the CNA, a named ADP such as CISA's).
Take `cpe` only where the record carries it (`affected[].cpes` or
`cpeApplicability`). Use `tools/vuln_engine.py` to read ranges where you can import
it without side effects. Do not write a parser of your own beyond what a
measurement needs. Leave out empty keys.

## Estimates to check

Made from a synthetic record of about 1.3 KB and 255,000 CVEs a year:

| Design | Growth | Verdict |
|---|---|---|
| A page for every CVE, at the 19 KB of today's smallest CVE pages | about 13 MiB a day | Passes 1 GB in about eight weeks |
| Every row on the site for ever, as JSON lines, CSV and gzip of both | about 590 MiB a year | Passes 1 GB in under a year |
| Every row on the site for ever, one format | about 320 MiB a year | Passes 1 GB in about a year |
| The window of today (90 days of rows, and every decided row) with the new fields | about 80 MiB, once | Fits |

Also: the site grew to 284 MiB in under eight months, about 37 MiB a month, so it
reaches the 700 MiB mark in late 2027 without this change. And rows of 1.3 KB would
take `state/cves/` past its 200 MB mark within months. Confirm or correct each.

## What you write

- `docs/measurements/2026-12-28-matchable-data-size.md`: the measurement, in the
  form of the newest files in that folder (read two of them first). Method,
  numbers, projections, the comparison with the limits, and a proposed size budget
  for the site and for `state/` with room for at least 24 months. Plain short
  sentences, no em dash, no commercial product name.
- `work/matchable-data-2026-12-28/report.size.md`: anything else the coordinator
  should know (surprises, what you could not measure, the script you used as a
  listing).

Do not commit. Do not run `vuln.py stream`, `watch` or `update`.

## What you return

At most 400 words: the key numbers (bytes per record for each variant, the
projections, which limit is tightest and when it is reached), your recommended
storage design and cut, and what you could not measure.
