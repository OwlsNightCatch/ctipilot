# Size of the matchable CVE facts (2026-12-28)

A measurement, not a pipeline step. It answers how large the site and the repository become when every new CVE row carries its scores with vectors, its exploitation facts and its affected products with CPE names, package names and version ranges. Nothing was designed or changed for it. Measured at commit `1d1d9d0` on a local clone.

Units: MiB is 2^20 bytes and is used for the site, because the build prints it. MB is 10^6 bytes and is used for `state/cves/`, because the mark of [0074](../adr/0074-the-rows-are-files-by-day-of-publication.md) is written in MB.

## Method

- **The site.** `python3 site/build.py` twice. It writes to `site/_site/`, which `.gitignore` excludes.
- **The sample.** The local cache of the CVE list (`.cache/vuln/days/cvelist.git`, the copy that `tools/vuln.py replay` keeps) holds the full CVE Record Format 5 record of 20,911 of the 21,005 rows published from 2026-11-27 to 2026-12-26, as the list stood on 2026-12-27 14:00Z. No network request was made. Of the 94 rows without a record, 81 are advisories without a CVE id. Two samples are reported: the seven days 2026-12-14 to 2026-12-20 (5,034 rows, 5,015 records) and all thirty days. The thirty days are the basis of every projection, because they hold a monthly patch day and the week does not.
- **The candidate record.** One compact JSON object per record: `cvss[]` (version, score, severity, vector, who, date of the container), `kev`, `refs`, and `affected[]` with vendor, product, `cpe[]`, `package`, `ranges[]` in the OSV style, `fixed_versions[]`, `ranges_complete`, `vendor_id` and `product_id`. Empty keys are left out. The ids come from `vuln_names.Names`, the class behind `tools/vuln.py name`. A version counts as clear when it is one token that starts with a digit or is a commit id. The stricter reader of `tools/vuln_engine.py` (`parse("dotted", …)`) is counted beside it.
- **Compression.** "gz each" compresses one record alone. "gz file" compresses a whole day file and divides by its rows. The second is what git and the host's transfer see.
- **Git history.** Three scratch repositories replayed the thirty days with three commits a day: the day's rows arrive in two halves as first read, then the rows of the day before get what CISA adds later, and 1% of the rows in ten earlier files change.
- **Change rate.** The cache holds two versions of 10,786 records. Each pair was compared field by field.

## Today

| What | Value |
|---|---|
| Site | 284.1 MiB in 15,149 files |
| Largest folders | `entries/` 91.8 MiB (5,136 files), `entities/` 86.2 MiB (7,465), `data/` 30.7 MiB (51), `stix/` 22.0 MiB, `runs/` 14.7 MiB, `misp/` 12.6 MiB (1,328) |
| By type | HTML 154.5 MiB, JSON 111.5 MiB, Markdown 13.1 MiB |
| `data/vulns/` | 8.34 MiB in 36 files, 1.27 MiB compressed. Day parts: 21,415 rows, 327 bytes a row. Largest part 1.03 MiB (2026-12-08) |
| Build | 79 s when 6,519 files changed, 69 s with no change. The second run wrote 0 files |
| One deploy | The output as one commit: 13 s to add, 52.2 MiB packed, which is what a deploy uploads |
| `state/` | 12.73 MiB tracked |
| `state/cves/` | 8.12 MB (7.74 MiB) in 80 files, 23,543 rows, 345 bytes a row. Largest file 1.04 MiB (2026-12-08, 2,774 rows) |
| Rows a day | 700 new (21,005 in 30 days) and 71 older ones (2,128 in the 30 days of the seed), 771 together, 281,000 a year |
| Git history reachable from the branch | 161.6 MiB packed. `work/` holds 117.6 MiB of it, `state/cves/` 1.2 MiB. December added 66 MiB, November 31 MiB |
| Tracked working tree | 696.9 MiB in 31,135 files. `work/` holds 646.6 MiB |
| Commits that wrote rows so far | Four since the seed. They rewrote 1 to 3 files and 22 KB to 674 KB each |

## The candidate record

Bytes of one record as compact JSON.

| Sample and variant | Mean | Median | 95th | 99th | Maximum | Mean gz each |
|---|---|---|---|---|---|---|
| Week, everything | 705 | 493 | 1,632 | 3,056 | 12,389 | 309 |
| Thirty days, everything | 902 | 522 | 2,610 | 4,795 | 57,327 | 331 |
| Thirty days, at most 50 ranges a product | 898 | 522 | 2,610 | 4,795 | 57,327 | 330 |
| Thirty days, at most 20 ranges a product | 895 | 522 | 2,515 | 4,795 | 57,327 | 330 |
| Thirty days, at most 20 products a record | 874 | 522 | 2,608 | 4,795 | 23,351 | 330 |
| Thirty days, 20 products, 20 ranges and 20 CPE names | 860 | 522 | 2,458 | 4,795 | 7,601 | 328 |
| Thirty days, 50 products, 50 ranges and 50 CPE names | 878 | 522 | 2,610 | 4,795 | 15,977 | |
| Thirty days, 100 of each | 888 | 522 | 2,610 | 4,795 | 30,887 | |
| Thirty days, 10 of each | 795 | 522 | 2,219 | 3,273 | 4,203 | 325 |

A cut changes the total by 1% to 5%. The bytes are in ordinary records, not in the few large ones. A cut bounds the longest line and nothing else.

| Cut | Records it touches |
|---|---|
| 20 ranges a product | 86 (0.41%) |
| 50 ranges a product | 27 (0.13%) |
| 20 products a record | 70 (0.33%) |
| 20 products, 20 ranges, 20 CPE names | 177 (0.85%) |
| 50 of each | 50 (0.24%) |
| 100 of each | 24 (0.11%) |

**What the records carry**, as a share of the records read:

| Fact | Week | Thirty days |
|---|---|---|
| No score | 5.0% | 13.4% |
| More than one score | 31.0% | 27.6% |
| Scores by more than one party | 0.1% | 0.03% |
| At least one CPE name | 37.9% | 46.0% |
| CPE in `affected[].cpes` | 15.6% | 11.6% |
| CPE in `cpeApplicability` | 23.2% | 35.4% |
| At least one package name | 22.0% | 15.5% |
| At least one package URL | 18.9% | 17.7% |
| At least one clear range | 90.4% | 87.8% |
| Every product with `ranges_complete: true` | 89.8% | 85.9% |
| Only free text versions | 5.2% | 9.0% |
| No versions at all | 2.7% | 1.6% |
| A reference tagged as an exploit | 14.4% | 13.4% |
| Listed by KEV inside the record | 0.1% | 0.1% |
| A `vendor_id` | 41.5% | 45.4% |
| A `product_id` | 20.1% | 17.6% |

Of 53,477 upper bounds in thirty days, the engine's plain reader takes 59.7% (78.0% in the week). The rest are commit ids, versions with letters and vendor forms. A range that a consumer can hold is not yet a range that this reader compares.

**Where the bytes are** (thirty days): ranges 28.8%, scores 18.5%, `fixed_versions` 9.9%, CPE names 8.6%, product names 7.9%, `ranges_complete` 5.4%, `vendor_id` 4.8%, vendor names 4.7%, packages 3.8%, `product_id` 2.0%, references 1.3%. Ranges of commit ids are 12.4% of all bytes and stand in 16.4% of the records. By author: the kernel's records are 15.1% of the records and 23.2% of the bytes, Microsoft's 6.4% and 20.2%.

**The ten largest** of the week:

| CVE | Bytes | gz | Why |
|---|---|---|---|
| CVE-2026-131526, -131527, -131529, -131525 | 12,389 | 1,596 | 2 products of one firewall software, 226 ranges. Each range is one release |
| CVE-2026-147409 | 11,194 | 1,174 | 47 products, each one build of a framework with its own CPE name |
| CVE-2026-147404, -147416, -147424, -147405, -147407 | 10,924 to 11,013 | 1,100 to 1,160 | 46 products of the same kind |

**The ten largest** of the thirty days:

| CVE | Bytes | gz | Why |
|---|---|---|---|
| CVE-2026-87066, -115940, -108367 | 57,327 | 2,421 | 187 products: one firmware flaw listed for 187 computer models, each with a CPE name, a range and a fix |
| CVE-2026-64978, -64979 | 41,757 | 1,689 | 211 products: one flaw listed for every order number of a controller family |
| CVE-2026-136161 | 38,995 | 1,629 | 196 products of the same kind |
| CVE-2026-136204, -133110, -135681, -136162 | 36,655 to 37,043 | 1,494 to 1,527 | 186 to 189 products of the same kind |

The largest records repeat one short range for many products, which is why they compress to under a twentieth. The records with hundreds of ranges for one product, 226 at most, are a fifth of that size.

## The two storage designs

Thirty days, everything, bytes a row including today's row.

| Design | Bytes a row | gz file | Largest day file |
|---|---|---|---|
| Today's row | 343 | 45 | 1.04 MiB |
| The facts inside the row | 1,239 | 116 | 5.98 MiB |
| A second file per day beside it | 343 + 922 = 1,264 | 45 + 72 = 118 | 1.04 MiB and 5.00 MiB |

The two designs differ by 25 bytes a row, the id that the second file repeats.

**One file passes 4 MiB in both.** `tools/vuln_rows.py` refuses a file above `FILE_MAX`, 4 MiB, and 0074 names that size as a reason to reopen. The monthly patch day of 2026-12-08 has 2,774 rows. Its facts alone are 5.00 MiB, 80% of them from 1,324 records of one author with 9.7 products each. Inside the row the file is 5.98 MiB, and the reader would drop every row of that day. No cut of this document brings it under the mark with room: 10 of each gives 4.83 MiB in the row and 3.85 MiB beside it. It compresses to 0.12 MiB, so the cost is the mark, not the bytes.

**Git history**, from the scratch repositories:

| Design | Written to files a day | Packed history a year | Unpacked a year |
|---|---|---|---|
| Today | 2.3 MiB | 13.6 MiB | 168 MiB |
| In the row | 8.7 MiB | 32.9 MiB | 439 MiB |
| Beside | 7.4 MiB | 36.8 MiB | 371 MiB |

Today's figure agrees with 0074 (2.1 MB a daily fire, 12 MB compressed a year). The four commits seen rewrote the newest one to three files, and 0074 measured 13 files for a whole day. With three watch runs and one fire a day that is about 0.6 MiB a commit today and about 2 MiB with the facts. The largest single rewrite is the patch day file.

**How often a change of a record changes the facts**, over 10,786 pairs:

| What changed | Share |
|---|---|
| A fact of today's row | 26.3% |
| A fact of the candidate, without the date of a score | 27.4% |
| A fact of the candidate and none of today's row | 11.0% |
| A fact of the candidate, with the date of a score | 82% |

The record gives no date for a score, only the date its container was last changed. Stored as `at`, it changes with every edit of the record and would rewrite three times as many rows. Without it the facts add about 40% to the rows that change after their first read. If a change of the new facts also counts as the fact that gives an older CVE its row, the 71 older rows a day become about 100.

## Projection

Rows a day stay at 771. The site's own growth is taken as 37 MiB a month, the mean since May (284.1 MiB in 234 days), inside a range of 27 MiB (the 130 entries a month of the last four months at 214 KB of site an entry) to 42 MiB (the rate in the comment at `SITE_SIZE_WARN_MIB`, scaled to today's smaller site).

**The site.** The published window is 90 days of rows, the decided rows, the older rows that changed in 90 days and the rows on file. It holds 32 days today and fills to about 23 MiB without the change. With the facts it holds about 85 MiB: 63,000 day rows at 1,229 bytes are 73.8 MiB, 5,900 older rows 7.1 MiB, the decided rows about 3 MiB. The change costs about 62 MiB, once, and 64 MiB when the facts stand in parts of their own that repeat the id. It grows only with the rows a day, not with time.

| | Today | 12 months | 24 months | 700 MiB mark | 1 GB |
|---|---|---|---|---|---|
| Site without the change | 284 MiB | 741 MiB (622 to 802) | 1,184 MiB (946 to 1,306) | November 2027 (October 2027 to March 2028) | August 2028 (June 2028 to March 2029) |
| Site with the change | 284 MiB | 803 MiB (684 to 864) | 1,246 MiB (1,008 to 1,368) | October 2027 (August 2027 to January 2028) | June 2028 (April 2028 to January 2029) |
| Files without the change | 15,149 | about 30,000 to 39,000 | about 44,000 to 63,000 | | |

The change moves each date by about two months. It does not decide whether the site fits: at 24 months the site is above 1 GB with it and without it.

**Parts.** `_parts` in `site/cve_stream.py` cuts a part before the row that would take it past 4 MiB less 512 bytes, so a larger row moves the cut and never breaks it. The largest row measured is 57 KB. With the facts inside the parts of today, each patch day becomes two parts and `older.json` two, about six more files. With parts of their own it is one more file per day part, about 96. The page `/vulnerabilities/` loads the day parts into memory and empties its store above 60 MiB (`MANY` in `vulns.js`). Ninety days of day parts with the facts are 74 MiB, so the facts belong in parts the page does not load.

**`state/cves/`** in the working tree, MB:

| Design | A month | 12 months | 24 months | Passes 200 MB |
|---|---|---|---|---|
| No change | 8.1 | 105 | 202 | December 2028 |
| In the row, everything | 29.1 | 357 | 706 | July 2027 |
| Beside, everything | 29.6 | 364 | 720 | July 2027 |
| Beside, 20 of each | 28.7 | 352 | 696 | July 2027 |
| Beside, facts kept for 90 days only | 8.0 | 169 | 265 | April 2028 |

The rest of `state/` is 5 MiB and grew by about 1 MiB a month.

**Git history.** `state/cves/` adds about 14 MiB a year packed today and 33 to 37 MiB with the facts, so about 70 MiB in 24 months. The history as a whole grew by 31 to 66 MiB a month, nearly all of it `work/`. The published site is a second branch of the same repository, one commit of 52 MiB packed.

## The estimates that were to be checked

| Estimate | Measured | Verdict |
|---|---|---|
| A synthetic record of 1.3 KB | The facts are 0.90 KB in the mean and 0.52 KB in the median. With today's row 1.24 KB | Holds for the whole row |
| 255,000 CVEs a year | 700 new rows a day are 255,600. With older rows 281,000 | Holds. Add 10% for older rows |
| A page for every CVE at 19 KB, 13 MiB a day, 1 GB in eight weeks | The smallest CVE page is 7.3 KB, the median 19.7 KB. At the median 15 MiB a day, seven weeks. At the smallest 5.4 MiB a day, twenty weeks. It also adds 1,400 files a day | Holds. 19 KB is the median, not the smallest |
| Every row for ever as JSON lines, CSV and gzip of both, 590 MiB a year | JSON 330 MiB a year, compressed 31 MiB. No CSV was built. Taken as large as the JSON, about 720 MiB a year | Holds, and the estimate is low |
| Every row for ever in one format, 320 MiB a year | 330 MiB a year. With the site's own growth 1 GB in 11 to 12 months | Holds |
| The window of today with the new fields, 80 MiB once | 85 MiB as a whole, 62 MiB of it new | Holds |
| 284 MiB in under eight months, 37 MiB a month, 700 MiB in late 2027 | 36.9 MiB a month. November 2027 without the change, October 2027 with it | Holds |
| Rows of 1.3 KB take `state/cves/` past 200 MB within months | 1.24 KB a row, July 2027, under seven months. Without any change December 2028 | Holds |

## Comparison with the limits

| Limit | Today | With the change | When it is reached |
|---|---|---|---|
| Site at most 1 GB (the host) | 284 MiB | plus 62 MiB once | June 2028, about two months earlier than without |
| 700 MiB (`SITE_SIZE_WARN_MIB`) | 284 MiB | plus 62 MiB once | October 2027, about two months earlier |
| One data part at most 4 MiB | 1.03 MiB | parts are cut, 6 to 96 more files | never |
| One row file at most 4 MiB (`FILE_MAX`, 0074) | 1.04 MiB | 5.98 MiB in the row, 5.00 MiB beside | on the first monthly patch day |
| `state/cves/` at most 200 MB (0074) | 8.1 MB | 29 MB a month | July 2027. December 2028 without the change |
| Source repository of 1 GB, recommended | 162 MiB of history and 52 MiB of site | plus about 20 MiB a year | 12 to 26 months from now, driven by `work/` |
| Deployment within 10 minutes | Build 79 s, commit of the output 13 s, upload 52 MiB | the same | The host's own step was not measured |
| 100 GB of traffic a month | Not measured | The 90 day window is about 9 MiB compressed. 100 GB are 11,000 full reads a month | never at this size |
| 20,000 files (some static hosts) | 15,149 | plus 6 to 96 | Between mid March and the end of April 2027 at 1,200 to 2,000 new files a month, without the change |

The tightest mark is none of the change's own. It is the count of files, two and a half to four months away on a host that stops at 20,000, and the present host has no such stop. The tightest mark that the change moves is the 4 MiB of one row file, on the first patch day. The next is the 200 MB of `state/cves/`, in July 2027.

## Proposed budget

| What | Budget | Measured need | Room |
|---|---|---|---|
| The facts on the site | 100 MiB, in parts of their own that the page does not load | 64 MiB at 771 rows a day | Rows a day may rise by half. The window is fixed, so 24 months change nothing |
| The site as a whole | The 700 MiB mark stays | 803 MiB at 12 months, 1,246 MiB at 24 | None for 24 months. The site's own 37 MiB a month decide that, and the facts are 5% of the total at 24 months. Making the site smaller is a decision of its own, due before October 2027 |
| The facts of one CVE | At most 50 products a record, 50 ranges and 50 CPE names a product, with `ranges_complete: false` where cut | Longest line 16 KB instead of 57 KB, 0.24% of the records touched | The total falls by 2.6%. 20 of each touches 0.85% for two more points |
| `state/cves/`, rows as today | 220 MB | 202 MB at 24 months | 9% |
| `state/cves/`, the facts | 580 MB kept for ever, or 70 MB when only 90 days are kept | 519 MB at 24 months, or 64 MB | 11% |
| One file of facts | 16 MiB | 5.00 MiB on a patch day of 2,774 rows | A patch day three times as large |
| One row file | 4 MiB, unchanged, when the facts stand beside it | 1.04 MiB | Four times |
| Packed history of `state/cves/` | 100 MiB at 24 months | about 75 MiB | 25% |

The 200 MB of 0074 cannot stand for 24 months in any design, the present one included. The record needs a new number with this change.

## What the numbers suggest

- **A second file per day beside the row file.** It costs 2% more bytes and the same history. It keeps the file that the rules read at 1 MiB and under its 4 MiB mark, so a patch day that is too large costs that day's facts and not its rows. It leaves every row file of today untouched in a diff. It lets a later decision keep the facts for 90 days only, which is the one design that holds `state/cves/` under 300 MB for 24 months. The facts inside the row are less code, but then `FILE_MAX` has to rise on the first patch day.
- **A cut at 50,** as a bound on one line. Size is no reason for a tighter one.
- **No date on a score** unless it is the day of the first read. The container's date rewrites three times as many rows.
- **Three keys can be written shorter** without losing a fact: `fixed_versions` only where no range names the version (8.6%), `ranges_complete` only when false (4.6%), no date of a score (2.5%). Together 15.7%, which is 760 bytes a record instead of 902.

## What was not measured

- The host's own deployment step and its time. The traffic of the site.
- The size of the repository on the host, with the site commits that a deploy replaces and the host has not yet removed.
- Real rewrites over time. Rows exist since 2026-12-27, so the history has four commits. The change rate comes from two versions of 10,786 records, mostly published before 2026-11-27, and the git figures from a replay.
- `kev.due` and `kev.ransomware`. They stand in the KEV catalogue, not in the record, and were filled with values of the right length for the 29 records that KEV lists.
- A CSV form of the rows. EPSS, which stays out of the row.
- Revisit when the rows a day leave the range of 600 to 900 in a month, or when a patch day passes 4,000 rows.
