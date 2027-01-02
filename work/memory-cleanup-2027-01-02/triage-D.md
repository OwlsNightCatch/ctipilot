# Triage D

198 statements: 150 elsewhere, 27 legacy, 21 keep.

Short paths in the evidence: `pipeline` = docs/pipeline.md, `cti-run` = prompts/cti-run.md, `audit` = prompts/quality-audit.md, `research` = agents/cti-research.md, `sources` = sources/sources.json (line of the record's `notes`), `fetch` = tools/fetch_source.py, `health` = tools/source_health.py, `gate` = tools/check_run.py.

## entry-lifecycle-v4.md

| statement (short) | verdict | evidence | new place |
|---|---|---|---|
| Normative docs: pipeline § Entry lifecycle, cti-run § Updating | elsewhere | pipeline:517 and cti-run:589, the sections themselves | none |
| Two routines, weekly retired | elsewhere | AGENTS.md § What this repo is, "Two routines"; docs/adr/0015 | none |
| `update_of` retired | elsewhere | pipeline:432 "No second entry. The gate FAILs a non-null `update_of`" | none |
| Old URLs redirect via `merged_from` | legacy | pipeline:788-790 "The site has no redirect (operator, 2026-12-27)"; docs/adr/0080 | none |
| Strategic entries, `horizon`, `weekly_section`, `synthesis`, `outlook` deleted | elsewhere | docs/adr/0015 "the operator also had the 393 strategic entries deleted" | none |
| Gate FAILs a new entry with a retired kind or field | elsewhere | gate:1956 `RETIRED_ENTRY_KEYS = ("horizon", "weekly_section")` | none |
| `ACTIVE_KINDS is KINDS` | legacy | no `ACTIVE_KINDS` constant exists (grep) | none |
| `weekly` stays in `RUN_KINDS` for old run records | elsewhere | site/content_model.py:80-101, comment and constant | none |
| Store is 829 entries | legacy | a count, 1371 entry files now | none |
| Do not reintroduce a horizon filter | elsewhere | docs/adr/0015; gate:1956 | none |
| `updates[]` plus sections, `internal: true` records | elsewhere | AGENTS.md:64 "ALWAYS change a published entry through its changelog"; pipeline:529-580 | none |
| Only an `update` with a change line returns to the feed | legacy | a `correction` can too: pipeline:666-678, docs/adr/0060 | none |
| Only identity and records are untouchable | elsewhere | pipeline:594-601; AGENTS.md:64 "Everything else may, when the record declares it in `fields`" | none |
| Gate labels for changelog checks | elsewhere | pipeline:582, 432-439, 791-793 | none |
| One record per fire, later `at`, re-read on main after an overtake | elsewhere | pipeline:533, 592; cti-run:926 | none |
| `actions[]` replaced, headline and summary only when needed | elsewhere | pipeline:578 | none |
| A correction fixes in place, same fact everywhere | elsewhere | cti-run:593 "supersession sweep"; pipeline:579 | none |
| An update to an old entry must be staged with `git add -u entries/` | elsewhere | cti-run:918; tools/publish_run.py:27, 302 | none |
| Bookkeeping is not a record | elsewhere | pipeline:616-623; cti-run:592 | none |
| `load_entry` deep-copies `ENTRY_DEFAULTS` | elsewhere | site/content_model.py:884-887, comment and `copy.deepcopy` | none |

## triage-ready-entries.md

| statement (short) | verdict | evidence | new place |
|---|---|---|---|
| Master rules of the triage-ready description | elsewhere | cti-run:649-656 | none |
| The store is a triage knowledge base | elsewhere | cti-run:20 "the entry store is a triage knowledge base"; docs/adr/0008 | none |
| Migrated entries are a lower tier, never bulk rewritten | elsewhere | pipeline:449-455 | none |
| `vector` and `auth` are two axes | elsewhere | pipeline:297-300 | none |
| The shape holds no organization value | elsewhere | docs/adr/0005 "the only place for organization values" | none |
| Detection is a list of `- <Class>: <sign>` items with at most one fenced block | elsewhere | pipeline:729-756 | none |
| Read the form only through `detection_items()` | elsewhere | pipeline:750 "is the one reader of the form" | none |
| A block sits directly below its item | elsewhere | docs/adr/0083 "with no empty line before or inside it" | none |
| Older entries are never rewritten, export ids stay stable | elsewhere | docs/adr/0083 "an unchanged text keeps export ids stable" | none |

## attack-layer.md

| statement (short) | verdict | evidence | new place |
|---|---|---|---|
| Normative docs and the composition rule | elsewhere | pipeline:1165; attack/README.md; AGENTS.md:78 | none |
| Only `attack_data.py` writes the pin | elsewhere | attack/README.md:10 "`tools/attack_data.py` is the only writer" | none |
| The audit runs `--check` and records it | elsewhere | audit:78, 98 | none |
| Never hardcode tactic tables | elsewhere | AGENTS.md:78 "NEVER hand-edit the dataset or hardcode tactic tables" | none |
| v19 renamed Defense Evasion | elsewhere | attack/README.md:17; pipeline:1177 | none |
| Revoked ids are kept and forwarded, the store is not rewritten | elsewhere | pipeline:1179-1183 | none |
| Profiles derive from `entry_technique_ids`, prose path stays, audit may lift one entry | elsewhere | pipeline:364-366, 454-455, 1188-1193 | none |
| Empty `techniques[]` FAILs or WARNs, evidence floor | elsewhere | cti-run:654; gate `check_attack_mapping` | none |
| Constituency incident exception, 120 words | elsewhere | gate:5280 `FLOOR_PROSE_WORDS = 120`; pipeline:2229-2231 | none |
| The build degrades without the pin, the gate makes it mandatory | elsewhere | site/build.py:10835 `load_attack_dataset() or {}`; attack/README.md | none |

## entity-registry-graph.md

| statement (short) | verdict | evidence | new place |
|---|---|---|---|
| Normative docs and vocabulary | elsewhere | pipeline:1040-1135 | none |
| Typed edges with required `source`, `related` retired | elsewhere | pipeline:1040-1135 | none |
| Symmetric edges once, directed edges on the subject | elsewhere | pipeline:1092-1100, 1131-1132 | none |
| `product` behaves unlike other types | elsewhere | pipeline:1007-1038, 1100 | none |
| Relate only what a source states | elsewhere | AGENTS.md:70 "Relate only what a source states" | none |
| New corroboration is no new edge, material change replaces it | elsewhere | pipeline:1131-1135 | none |
| Derived edges are never stored | elsewhere | AGENTS.md:70 "Co-occurrence is never stored"; pipeline:1053 "never stored" | none |
| Concise names, aliases serve dedup and matching, explicit keys | elsewhere | pipeline:916-922; cti-run:647 | none |
| Tombstones, no chains, never referenced | elsewhere | pipeline:947-963 | none |
| An unreferenced duplicate is tombstoned too, no key is ever deleted | elsewhere | cti-run:702 "Never rename or delete a key"; AGENTS.md:69 "registry keys are permanent". See unsure 1 | none |
| A mistyped key gets a tombstone to a new, correctly typed record | keep | no match elsewhere; `validate_registry` does not restrict the type of a `merged_into` target | memory/entity-registry-edits.md |
| `relation_suggestions` from research agents | elsewhere | research:203, 314 | none |
| `/graph/` with `?focus=` and `?to=` | elsewhere | pipeline:1140-1148; site/assets/js/graph.js:13 | none |

## product-entities.md

| statement (short) | verdict | evidence | new place |
|---|---|---|---|
| Operator wish: everything per product on one page | elsewhere | pipeline:975-977 | none |
| The entry is never rewritten, the key resolves at render | elsewhere | pipeline:978-987 | none |
| Registry aliases first, then mechanical fallback | elsewhere | pipeline:978-987 | none |
| Bare integers are never stripped | elsewhere | pipeline:984-987; site/content_model.py:1110-1113 | none |
| An earlier `\d+$` rule folded "Microsoft 365" | legacy | history of a rule that is gone | none |
| Products never phrase-match prose | elsewhere | pipeline:1007-1011; site/build.py:9878-9885; docs/adr/0011 | none |
| Merging two products is an alias edit | elsewhere | pipeline:997-1000 | none |
| `sync_products.py` rewrites only its block, never re-dump the file whole | keep | tools/sync_products.py:20-22 states the block; the "never re-dump" rule stands nowhere | memory/entity-registry-edits.md |
| Curated fields survive a sync | elsewhere | tools/sync_products.py, docstring | none |
| `SEED_ALIASES` is only a first-run seed | legacy | not true: tools/sync_products.py near 268-276 applies the seeds on every run | none |
| `summary` is optional on products (481 summaries avoided) | elsewhere | pipeline:1013-1038 | none |
| A fire writes product summaries from the vendor page, `--no-summary` lists them | elsewhere | pipeline:1013-1038; cti-run:702 | none |
| `sync_products.py` writes only known keys | keep | `render_block` writes a fixed key list; no test catches a new key | memory/entity-registry-edits.md |
| `product` is not a STIX SDO type | elsewhere | pipeline:1036-1038; site/stix_model.py:83-86 | none |
| The relation writer now `.get()`s both types | legacy | a fixed defect | none |
| Vendor-only strings never become entities | elsewhere | pipeline:1034-1036, `PRODUCT_NON_ENTITIES` | none |
| Slugs are capped at 80 characters | elsewhere | site/content_model.py:1188-1196 `_cap_slug` | none |
| `affects` and `exploits` take a product object | elsewhere | pipeline:1099-1100 | none |
| `--all` WARNs `product-entities` | elsewhere | pipeline:993 | none |
| The product page drops the co-product row and shows releases | elsewhere | site/build.py:10616-10651 `_entity_pivots` | none |
| Alias line shows only unshown names; other pages keep "Affected products" | elsewhere | site/build.py near 10760-10765 | none |
| Rows "CVEs" (cap 24, `.echip--exp`) and "Releases covered" | legacy | the rows are now "Versions named", "Exploited CVEs" and "Other CVEs" | none |

## legacy-corpus.md

| statement (short) | verdict | evidence | new place |
|---|---|---|---|
| 478 of 966 entries are migrated, 3 had an audit record | legacy | counts; state/legacy_review.json now holds pending 306, reviewed 198, unaudited 65, folded 4 | none |
| The claims found wrong on 2026-09-30 (ABW, Ivanti, Eurail, Dragos) | legacy | one-off findings of one repair run | none |
| Evidence with publisher "ctipilot v2 brief (migrated)" is self-quoting | keep | 18 entries still carry it; no gate, prompt or doc names it (grep) | memory/operator/legacy-corpus.md |
| A reader cannot tell a legacy entry from a verified one | elsewhere | docs/adr/0026: the label says "not re-verified" | none |
| Treat legacy entries as unverified, never build on claims unchecked | elsewhere | docs/adr/0026, Decision | none |
| Nobody re-verifies, the 306 pending rows stay, the other queue is the audit's | elsewhere | tools/legacy_review.py:13-22; audit:102, 245; docs/adr/0026 | none |
| Touching a legacy entry pulls it under current gates | elsewhere | gate:8696-8701, 8873-8884 | none |
| Duplicates are folded with `fold_entries.py` only | elsewhere | pipeline:795-804; AGENTS.md:64 "the only way an entry file is ever removed" | none |
| 24 unfolded UPDATE entries, 19 twin groups | legacy | counts of 2026-09-30, no "UPDATE" titles remain | none |
| 60 of 63 wrong, 27 folded, 408 pending | legacy | counts of one audit | none |
| Twins with no shared CVE escape the duplicate scan | keep | audit:162 scans only CVE-sharing pairs. See unsure 3 | memory/operator/legacy-corpus.md |
| Put a `references[]` link on the verified side | keep | audit:162 names no side | memory/operator/legacy-corpus.md |
| A DNSSEC outage went to `policy` as a stopgap | legacy | kind `outage` exists now; docs/adr/0065 rejects the stopgap | none |

## setup-review-2026-09-29.md

| statement (short) | verdict | evidence | new place |
|---|---|---|---|
| The operator-directed review happened, findings in CHANGELOG | legacy | a one-off event | none |
| The verifier was a sampler; claim ledger, incomplete CLEAN never counts | elsewhere | docs/adr/0024; cti-run:805 | none |
| No convergence: look at claim coverage first, not more passes | keep | `--coverage N` exists in `claim_ledger.py --help`; no prompt names it for this case | memory/verifier-loop-convergence.md |
| `high` bar, incident floor, quarter alarm | elsewhere | cti-run:637-641 | none |
| Supersession sweep, a recount is a correction | elsewhere | cti-run:592-593; gate:7469 `exploitation-consistency` | none |
| Backlog rows published, struck or held with a condition | elsewhere | cti-run:314 | none |
| Merge state by records, never `--ours` or `--theirs` | elsewhere | AGENTS.md:101 § Branching and publishing | none |
| The four labelled closing lines | elsewhere | AGENTS.md:77 "closes with the labelled lines its sources support" | none |
| Vendor PSIRT sources added, heise read with `extract` | legacy | finished work, the records exist (sources:1516, 4775) | none |
| Tools take `--now`, window anchors on the last intel run, a failed fetch keeps the cursor | elsewhere | cti-run:302, 348; tools/cadence.py:6-12; tools/run_summary.py:167-170 | none |

## source-fetch-blocks.md

| statement (short) | verdict | evidence | new place |
|---|---|---|---|
| Never demote for 403, anti-bot or no reader credit | elsewhere | cti-run:736 "A 403 never demotes"; health:150-157; audit:152 | none |
| Healthy means working; content verdicts, 60-day default | elsewhere | cti-run:736 | none |
| First sweep flagged 27 of 190 | legacy | a one-off measurement | none |
| trafilatura `date:` is the fetch date on listings | legacy | fetch:1443 `label_dates` replaces `date:` and `filedate:` with named dates | none |
| Listing pages extract to chrome, judge raw plus extract | elsewhere | health:790, comment "Pages: the trafilatura capture is what a reader gets" | none |
| A small or empty structured query result is working | elsewhere | health:884-895; tools/test_source_health.py:105 | none |
| General news feeds need one security term | legacy | the floor is zero now: health:918-922 | none |
| Fixes live in the source record | elsewhere | cti-run:736 "Record fixes in the source record" | none |
| The fetch ladder | elsewhere | research:88-125 | none |
| Fetch tool only for walled hosts, not article bodies | elsewhere | cti-run:508; research:104 | none |
| bacs.admin.ch reads with `extract` | elsewhere | AGENTS.md:79 "NCSC.ch articles on bacs.admin.ch read through `extract`" | none |
| 18 of 20 hosts extract without reader | legacy | a rollout measurement | none |
| CISA recipes | elsewhere | research:104, 113 | none |
| GitHub advisories: `extract` first, OSV fallback | elsewhere | research:113 (`ghsa`, `osv vuln`, "reads with `extract`") | none |
| kernel.org behind Anubis, use distro trackers | elsewhere | gate:3415-3417; sources:8309 | none |
| NCSC-UK feed, the report feed lags | elsewhere | sources:2359 | none |
| ransomware.live is discovery only | elsewhere | research:113; cti-run:65 | none |
| NCSC.ch and BACS recipes, jina pin is wrong, CSH citation | elsewhere | sources:2252, 2278, 2310; gate:376-385 | none |
| PDF advisories by content type, mirrors are one document | elsewhere | research:107 | none |
| InfoGuard RSS | elsewhere | sources:1712 | none |
| heise feed then `extract`, free articles only | elsewhere | sources:1516 | none |
| coe.int and downloads.seppmail.com stay blocked | elsewhere | fetch:46-50 | none |
| F5 and Juniper shells, read through BSI and CERT-EU | elsewhere | gate:3420-3422; sources:306, 8756 | none |
| No source record for F5 or Juniper | legacy | record `f5-security-advisories` added 2026-12-07 (sources:8756). See unsure 4 | none |
| BeyondTrust reads only through a funded reader | elsewhere | sources:306 | none |
| Akamai walls on www.admin.ch and blick.ch | elsewhere | sources:4893, 5740; fetch:531-535 | none |
| `extract` no longer dumps shells, slimmed listings | elsewhere | fetch:2195-2207 | none |
| When a host joins `TRANSPORT_BLOCKED_UNREACHABLE` | elsewhere | health:150-157 | none |
| jina key order, rotation, 6 h dead-key cache | elsewhere | fetch:757-768, 950 | none |
| Rotation warnings are not a failure, check `jina-usage` | elsewhere | fetch:1131-1140 "not a failure; the fetch continues" | none |
| Anonymous tier best effort, dead pool normal, no keys in the repo | elsewhere | fetch:766-768; audit:152; AGENTS.md:79 "Keys live only in the environment" | none |
| Reader disk cache and `X-Cache-Tolerance` | elsewhere | fetch:799-833, 1025-1045 | none |
| The audit runs `jina-usage` | elsewhere | audit:152 | none |
| Dead pool: what goes dark, probe direct routes | elsewhere | audit:152; cti-run:736 | none |
| "No text objects" means not extractable | elsewhere | research:107; AGENTS.md:35 "no text means not extractable" | none |
| Approximate decode is labelled, selection by volume | elsewhere | fetch:7008-7015, 7054 | none |
| Test the extractor against a genuine advisory | keep | tools/test_fetch_source_pdf.py builds its PDFs in memory; the rule stands nowhere | memory/source-fetch-blocks.md |
| Decode PDFs per font | elsewhere | fetch:7058-7076; tools/test_fetch_source_pdf.py:244 | none |
| A recipe-gap note is a repair order, publish first coverage | keep | research:157 only says to report "recipe missing" | memory/source-records.md |
| A probe asserts the promised shape, an empty result is working | elsewhere | health:884-895; tools/test_source_health.py:105 | none |
| `probe_url` override | elsewhere | health:1218 | none |
| A CERT domain change needs `NATIONAL_CERT_HOSTS` | keep | gate:376 is a hardcoded tuple; no doc says to add a moved domain | memory/source-records.md |
| "Reachable but stale" needs the raw body in order | elsewhere | sources:2278 | none |
| Old ncsc.admin.ch paths 404, four entries repointed | legacy | finished; no entry cites the old paths (grep) | none |
| cisa.gov is walled, the fetch tool reads it | elsewhere | cti-run:508; research:104 | none |
| ssd-disclosure.com is walled, discovery by web search only | legacy | sources:3426: the probe reads its sitemap, the listing and articles read | none |
| Test results of 2026-09-30 on the fetch tool | legacy | one-off | none |
| The fetch tool caches 15 minutes | elsewhere | config/harnesses.yaml:161 | none |
| `webfetch-only` handling in health, audit spot checks | elsewhere | health:1300, 1316, the `webfetch-only` verdict; cti-run:736 | none |
| A funded pool makes `extract` use the reader on tiny pages | elsewhere | sources:4467 | none |
| Quote only verbatim text from fetch-tool pages | elsewhere | AGENTS.md:79 "quote only what it returns verbatim" | none |
| Palo Alto timeline lives in the JSON | elsewhere | sources:4775 | none |
| Read that JSON before writing about a hotfix's release state | keep | the source note only says to use it for revision checks | memory/source-fetch-blocks.md |
| HPE bulletin page is a shell, CSAF reads | elsewhere | sources:5546 | none |
| The HPE "IMPORTANT NOTE" is absent from CSAF and `.txt` | keep | not in sources:5546 or any doc | memory/source-fetch-blocks.md |
| Feedless PSIRTs are probed through EUVD | elsewhere | fetch:2692; the records' notes (e.g. sources:5546) | none |
| Broadcom's listing API is off-limits, do not retry | legacy | reversed the same day by the `broadcom` recipe: fetch:3458-3500, sources:7790. See unsure 2 | none |
| The reader passes feeds through as XML | elsewhere | fetch:4938-4939 | none |
| Blick and databreaches.net refuse the container | elsewhere | sources:957, 5740 | none |
| A `webfetch` record's probe never uses the reader | elsewhere | tools/plan_sweep.py:155-159 | none |
| Four hosts read only through the fetch tool | elsewhere | sources:142, 1866, 5973, 7891 | none |
| Parliament fallback API and its date traps | elsewhere | fetch:3658-3700 | none |
| ZeroTier status posts API | keep | no recipe anywhere else (grep) | memory/source-fetch-blocks.md |
| `hn-incident-notices` is a lead only | elsewhere | sources:9311 | none |

## decision-2026-12-06-source-attribution-and-health.md

| statement (short) | verdict | evidence | new place |
|---|---|---|---|
| Shared hosts match by account | elsewhere | site/content_model.py:306-340; tools/run_summary.py:109 | none |
| 107 false citations, two records demoted | legacy | finished repair | none |
| Candidates stay swept | elsewhere | tools/plan_sweep.py:6 "Every active/candidate" | none |
| Host fallback picks the longest shared path | elsewhere | site/build.py:9671-9677; site/test_build.py near 2340 | none |
| A titles-only feed on the same host is judged by the page | elsewhere | health:805-813 | none |
| The probe keeps the dated feed, the category page picks up navigation | keep | sources records that the feed is kept, not why | memory/source-records.md |
| A read timeout is a wall, 50 s check | elsewhere | health:576-583, 1292 | none |
| Trellix moved to `webfetch` | legacy | `trellix` is `bridge` again | none |
| Sophos stays flagged by design | legacy | the full sweep of 2027-01-02T04:45Z does not flag it (state/source_health.json) | none |
| The ops tile shows the median duration | elsewhere | site/build.py:8361-8364, with the reason in the comment | none |

## decision-2026-12-06-revision-watch-scope.md

| statement (short) | verdict | evidence | new place |
|---|---|---|---|
| `WATCH_RE` is separate from `LIVING_RE` | elsewhere | tools/revision_watch.py:388-392 | none |
| GitHub's listing API is excluded | elsewhere | tools/revision_watch.py:392-394 | none |
| Structured reads count from 250 characters | elsewhere | tools/revision_watch.py:424-428 | none |
| How victim pages are chosen | elsewhere | tools/revision_watch.py:435-470 | none |
| PDFs are left out | elsewhere | tools/revision_watch.py:544 | none |
| The audit's G2 reads slice.S4.md | elsewhere | audit:131 "G2 takes `slice.S2.md` and `slice.S4.md`" | none |
| A follow-up at a new URL is not caught | elsewhere | tools/revision_watch.py:1081 | none |
| HTML listing read as an undated sitemap | elsewhere | fetch:4768-4774; tools/plan_sweep.py:988 | none |
| Use it only for feedless blogs, dated sources are better | keep | not stated as a rule anywhere | memory/source-records.md |
| General press decides quiet on a stricter vocabulary | elsewhere | tools/plan_sweep.py:880-889 | none |
| Mark a tabloid or wire feed `general-news` | keep | cti-run:736 names the field, not which feeds | memory/source-records.md |
| A truth pass names which pattern missed a revision | elsewhere | audit:166 | none |

## decision-2026-12-06-v469-v470-pointers.md

| statement (short) | verdict | evidence | new place |
|---|---|---|---|
| Marks, flag and note are pointers, never filters | elsewhere | tools/coverage_lookup.py:382-384; fetch:5527 | none |
| A single word marks only when few records carry it and it is capitalized | elsewhere | `title_matcher` docstring and code | none |
| Raising six to twelve let "apple", "github", "azure" through | keep | no comment or test records it | memory/covered-story-marks.md |
| Descriptive names lend coined tokens, rarity cap, title rule | elsewhere | `title_matcher` docstring | none |
| The cap counts older entries; a product's coined token is title gated | elsewhere | `title_matcher` docstring | none |
| Measure over unseen probe items of several fires | keep | stands nowhere | memory/covered-story-marks.md |
| A tightening only removes marks | keep | stands nowhere | memory/covered-story-marks.md |
| Marks also on the press sweep and `news-search --run` | elsewhere | fetch:5717-5723; tools/plan_sweep.py:1334-1349 | none |
| Homonym rule, never extend to leading words | elsewhere | tools/coverage_lookup.py near 511-518; tools/test_coverage_lookup.py:311-314 | none |
| A false mark is the costlier error | keep | stands nowhere | memory/covered-story-marks.md |
| When the re-dated flag fires | elsewhere | fetch:5540-5575 | none |
| heise leads never get the flag | keep | environment fact, not retested (no network) | memory/source-fetch-blocks.md |
| The flag is a hint and drops nothing | elsewhere | fetch:5527 "take its date from the page first" | none |
| One revision note per claim, ranked by shared terms | elsewhere | tools/claim_ledger.py:1357-1393 | none |
| The six-call lead bound spares critical and high | elsewhere | research:69 | none |

## Old file to new files

- entry-lifecycle-v4.md -> dropped
- triage-ready-entries.md -> dropped
- attack-layer.md -> dropped
- entity-registry-graph.md -> memory/entity-registry-edits.md
- product-entities.md -> memory/entity-registry-edits.md
- legacy-corpus.md -> memory/operator/legacy-corpus.md
- setup-review-2026-09-29.md -> memory/verifier-loop-convergence.md
- source-fetch-blocks.md -> memory/source-fetch-blocks.md, memory/source-records.md
- decision-2026-12-06-source-attribution-and-health.md -> memory/source-records.md
- decision-2026-12-06-revision-watch-scope.md -> memory/source-records.md
- decision-2026-12-06-v469-v470-pointers.md -> memory/covered-story-marks.md, memory/source-fetch-blocks.md

## Unsure

1. **Deleting registry keys: two docs contradict the instruction file.** pipeline:963-965 says an orphan duplicate "may simply be deleted", and entities/README.md:46 says "Duplicates referenced by zero entries are deleted outright". AGENTS.md and cti-run:702 say keys are permanent. Platform review 2026-12-25 (work/platform-review-2026-12-25/wave6/RP.md, RP-07) fixed only the memory note. The old note's version is counted as elsewhere. The two docs need a fix.
2. **Broadcom.** The old note (commit 23117552a, 2026-12-03 06:00) says the classifier denied a POST to Broadcom's listing API and "Do not retry it". Commit 1f951beb7 (07:46 the same day) added `fetch_source.py broadcom`, which sends that POST, and the planner probes it on every fire. I found no record of an approval. The operator should decide whether the recipe stays.
3. The old note's twin example "RoguePlanet 06-19/07-09" is linked today (both carry CVE-2026-50656, and 07-09 references 06-19), so the new note names no example.
4. "No source record for a portal nothing can read": reversed for F5 five days later. Juniper still has no record. I took it as legacy.
5. audit:162 still says "the build keeps their permalinks as redirects". pipeline:788-790 and docs/adr/0080 say there is no redirect.
6. Records under docs/adr/ (0005, 0008, 0009, 0011, 0015, 0026 among others) link `.claude/memory/` files that move. Accepted records are not rewritten, so the checker or a redirect list has to allow for it.
7. The reasons behind three kept rules could not be retested without network: the HPE note, the heise flag and the ZeroTier recipe.
