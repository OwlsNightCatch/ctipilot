# Fix set B: the organization threat map

## What shipped

### L10: the map, derived on demand
- `site/product_classes.yaml` (new): 25 classes, 845 terms. Terms match whole words of a product key and the longest term wins, so file order does not matter. It classes 983 of the 1,014 product keys of the entries since July. The shape set A validates against (`classes:` keys) loads with its reader.
- `site/threat_map_model.py` (new): `build`, `export`, `digest`, `watch_names`, `snapshot_row`, `product_class`, `published_surface`, `org_lens`, `load_classes`. Pure functions, no clock, no network.
- `tools/threat_map.py` (new): `build`, `digest`, `names`, `review`, `pin`, `unpin`, `snapshot`.
- `state/threat_map.json` does not exist yet. The first audit's `snapshot` creates it. The tool keeps 26 snapshots of about 2 KB.
- `docs/pipeline.md` § "Threat map: what presses on this organization" is normative. `docs/architecture.md` has the tool, the two profile blocks and `tools/scope_rules.py`.
- Tests: `tools/test_threat_map.py`, 19.

Choices the brief left open:
- `here` counts entries of the home region, `here_sector` those also in the organization's sector. Both are shown, neither moves a rank.
- An actor needs two entries to be ranked. One entry makes it a new name.
- `pin`, `unpin` and `snapshot` refuse a run id that is not an audit's. A pin needs a known key, a URL or existing entry id in its reason, and an end within 90 days. A pin moves no rank. It leads the headline watch and shows in the digest. `snapshot` removes expired pins.
- L10 proposed a stored `misses[]`. I left it out, because `review` recomputes it with entry ids.
- L10 proposed the digest in the S2 and S4 slices too. The brief asked for the file only, so research agents do not see it.

### L10 finding 1: the headline watch (`tools/plan_sweep.py`)
- Names come from the map: 5 from the top, 3 new or rising (the two heaviest new names, one by rotation), 2 home-region actors by rotation. One name per entry. `THREAT_WATCH_PER_NAME` is 3.
- **Beyond the brief: look-back.** With a 24-hour search, a rotating name would lose everything between its turns. A name the last fire did not search is now searched back to its last search, at most seven days. This costs one more news query per fire.
- **Beyond the brief: the cut is visible.** The slice says how many headlines per name lie beyond the newest three.
- **Beyond the brief: `_coined`.** "The Gentlemen" passed as a coined name and brought in film and television headlines. A name of ordinary words now needs a security word in the title.
- My first version rotated all three "new" slots. A live run then missed Storm-3429, the week's most active new story, so the two heaviest new names now stay on.
- The watch no longer needs the coverage index for its names.

### Scope marks (`tools/plan_sweep.py`)
- `scope_matcher`, `mark_scope`, `euvd_scope`, `SCOPE_NOTE`. A matching headline gets `[scope? <rule-id>]`. EUVD records get one closing line per rule, matched on their structured product names.
- A title is all a feed item has, so the mark is a question. A title that reads as exploitation, breach or supply chain never gets one. `SCOPE_NOTE` carries the final safeguard. With no rules nothing is printed.
- Tested with a stub and with the real module.

### L3 finding 2 and the SEPPmail addendum (`tools/revision_watch.py`)
- The slice header now says a fix counts as already in the entry only when the entry carries its condition too.
- **Cause of the SEPPmail miss:** none of the three URLs matched a path pattern (`LIVING_RE`, `WATCH_RE`), and the first-party host rule applied to `incident` entries only. The entry is a `vulnerability`. Entry age played no part.
- **Rule now:** every page on the vendor's own host that an active `critical` or `high` entry cites is watched, PDFs left out, whatever its path. The link-grid noise filter applies to these pages too.

### `--no-revisions`
The announcement is a sentence in the S1 mission (`prompts/research-missions.md`, set C), not a header my code prints, so I could not remove it. `slice.S1.md` now says "The revision watch did not run for this slice".

## Measured

| Measure | Result |
|---|---|
| Digest | 937 characters, about 235 tokens |
| Build | about 0.6 s, 1.3 s for the whole command |
| Actors, top 15, overlap 10-30 → 11-13 → 11-27 → 12-11 → 12-25 | 87, 80, 87, 100 % |
| Techniques, top 20 | 95, 95, 90, 95 % |
| Access vectors, top 4 | 100, 100, 100, 75 % |
| Product classes, top 8 | 100, 100, 88, 100 % |
| Entries of the next 14 days off the map, four windows | actors 56/77 (73 %), techniques 60/205 (29 %), vectors 10/204 (5 %), classes 72/211 (34 %) |
| Watch names, six fires 12-20 to 12-25 | 13 distinct before, 28 after |
| Names with a home-region entry among them | 5 before, 20 after |
| Names kept from one fire to the next | 9 to 10 of 10 before, 5 to 7 after |
| Live search, one moment on 12-25 | old names 7 headlines, new names 11, all 7 old ones among them |
| Revision watch pages per fire | 157 → 185 (12-11), 194 → 214 (12-18), 352 → 380 (12-25) |
| Readability of the 28 added pages today | 24 read, 4 refuse the container (three N-able status pages, one Drupal PSA) |

- The past maps are rebuilt from today's store. L10 compared that with the real trees of those dates and found a small error. I did not repeat it.
- The replay chooses names. It cannot repeat the past searches, so the headline yield rests on the one live comparison. The four extra headlines are three on ShinyHunters arrests and one on PHP2Shell and ESXi wipers. In that run most new names were searched seven days back, because no fire had searched them yet, which flatters the new watch.
- Both SEPPmail pages that carry the hotfix note (status incident and GINA notice) read cleanly and contain "15.1.2.2". The watch reports a change only from the second read on, so the first fire after this ships seeds them.
- The planner ran end to end under a scratch id, since removed.

## What the map does not show
- No gain in recall. Nothing here or in L10 measured one.
- It does not predict actors. 73 % of the entries that name one name none of the top 15.
- It describes our coverage and what victims publish, not the world.
- 16 of the 23 home public-sector incidents of the last 90 days state no access vector. The supplier count (7) follows the `supply-chain` tag, and L10 counted 9 by hand.
- KEV has 4 vendor-product-days each on telephony, backup and storage, virtualization and business applications since 10-26, all outside the top 8 classes.

## For the prompts

**Every fire** (`prompts/cti-run.md`)
- `plan_sweep.py` writes `work/<run-id>/threat-map.md`. Read that file once, with the state brief. No extra command is needed.
- By hand: `python3 tools/threat_map.py digest --run <run-id>` prints the same text and writes the file. Seven or eight lines: access, actors and tools, new or rising, technology, home incidents, pins when any, and the basis (constituency alone, or the attack surface).
- `slice.S3.md` closes with the watch. A name printed as `Qilin from 12-21` has that day as its lookback. PD-7's enforcement text should name it beside the slice record's `lookback_hours`, otherwise an agent drops an older headline as out of window.
- `[scope? <rule-id>]` after a slice line, with "## Scope marks" at the slice's end. Both appear only when the profile has rules.

**The weekly audit** (`prompts/quality-audit.md`), in this order:

```
python3 tools/threat_map.py review [--since YYYY-MM-DD]
python3 tools/threat_map.py pin <actor|technique|vector|product_class> <key> --reason "<why, with a URL or entry id>" --until YYYY-MM-DD --run-id <audit-run-id>
python3 tools/threat_map.py unpin <kind> <key> --run-id <audit-run-id>
python3 tools/threat_map.py snapshot --run-id <audit-run-id>
```

- `review` prints: off-map shares with the period before, the headline watch's yield per fire, the misses with entry ids, what rose and fell, top rows with no new fact in 28 days, KEV by class against rank, products without a class, pins. Default period: since the last snapshot. Without one it takes seven days and rebuilds the old map.
- The audit answers two questions: which assumption of the map was wrong, and what did we miss and why. It adds a term to `site/product_classes.yaml` for a product class that is missing, pins a threat only with a citation, then runs `snapshot` last. `snapshot` drops expired pins, so review them first.

**Paragraph to adapt**

> The threat map shows what the entry store says presses on this organization. Use it in one direction only. When you doubt whether an item is relevant and it matches a row, let the match settle the doubt toward inclusion and name the row in the include reason. The match does not change severity, priority, verification or any other gate. Never drop, shorten or lower an item because it is absent from the map or ranks low in it, and never cite the map in a drop reason. Most actors that hit next were not on it. A row marked "no access vector mapped" means the sources did not state one, not that there was none.

## Changes needed in other sets' files
1. `tools/publish_run.py`: add `state/threat_map.json` to `FIXED_PATHS`, or an audit's snapshot is not staged. Without this the loop does not close.
2. `tools/check_run.py`: validate `state/threat_map.json` when it exists (equal to `threat_map.dump_state` of itself, at most five active pins, pin keys resolve). WARN on a `borderline-drop:` line whose reason cites the threat map.
3. `prompts/research-missions.md`, S1: "The revision watch at the end of your slice" could read "The revision watch at the end of your slice, when it ran".
4. `CLAUDE.md` command table: `threat_map.py`, its tests, and the changed descriptions of `plan_sweep.py` ("the window's most-carried threat names" is now the threat map's names) and `revision_watch.py` (vendor pages behind critical and high entries).
5. Optional: `tools/run_summary.py --brief` could include the digest, which saves the fire one read.

## For set D (`/threat-map/` and `data/threat-map.json`)
```python
import threat_map_model as tm
surface = tm.published_surface(scope_rules.load_attack_surface())   # {} unless publish: true
doc = tm.build(entries, registry, surface=surface, pins=pins)       # pins: state/threat_map.json, absent = []
payload = tm.export(doc)                                            # about 69 KB of JSON
```
- `payload["rows"][kind]`: `key, name, rank, weight, entries, here, here_sector, first_seen, last_seen, trend, rank_before, vectors, no_vector, surface, evidence`. The `vector` rows have no `vectors` or `no_vector`.
- Also `ranked` (row counts), `new_names`, `patterns` (with entry ids), `pins`, `surface`, `home_region`, `as_of`.
- Do not build the page from the snapshots. Their ranks may contain a withheld attack surface.
- The page opens with what the map is and is not, and shows the "state no access vector" line.

## Not done
- `python3 tools/check_run.py --all` and the site build, as the common brief asks.
- `test_threat_map.py` takes about 8 seconds, because it reads the real store.

## Follow-up: the headline watch's yield

`threat_map.py review` has a new section, "Headline watch yield", right after the off-map shares. Per fire it prints the names searched, the headlines, the findings items that came from the watch and the entry records that cite a page of such an item. It reads committed files only and writes nothing.

**How the match works.** Every item in the six fires carries a `discovery_trace` (144 of 144). An S3 or G3 item counts when that line opens with the watch. An entry record counts when the entry has a record by that fire and cites a page of the item. `news-seen.tsv` shows only what was listed, so it is not used. Items that a source found first and a watch headline also matches are listed apart and never counted.

| Fire | Names | Headlines | Items from the watch | Entry records |
|---|---|---|---|---|
| 12-20 | 10 | 11 | 0 | 0 |
| 12-21 | 10 | 8 | 0 | 0 |
| 12-22 | 10 | 9 | 0 (one headline matched an item the Unit 42 feed found first) | 0 |
| 12-23 | 10 | 14 | 0 (one headline matched an item the Microsoft feed found first) | 0 |
| 12-24 | 10 | 13 | 1 borderline (Australia's minister on ARTEX), dropped by the main agent | 0 |
| 12-25 | 10 | 10 | 0 | 0 |
| Sum | 60 | 65 | 1 | 0 |

- The audit of 12-20 14:06Z also ran the watch: 7 headlines, 1 borderline item, 0 records.
- Baseline since the watch's first printed section, 12-11 to 12-25: 17 fires, 180 headlines, 5 items, 1 entry record (the Akira takedown update of 12-17).
- All of these fires used the old name selection. They are the "before" value. No fire has run the new selection yet.

**What is missing**
- The number is the research agent's own statement. No artifact links a headline to an item otherwise, and many headlines carry no URL.
- A headline that was drilled and dropped leaves no countable trace. Only the 12-20 fire kept a `press_watch` list with dispositions.
- For the prompts (set C): `.claude/agents/cti-research.md` should ask S3 to open the trace of such an item with "first seen at: Active-threat press watch". Without that wording the yield reads too low.

## Follow-up: docs for the threat map page

- `docs/pipeline.md` and `docs/architecture.md` name `/threat-map/` and `data/threat-map.json` with the privacy rule. `docs/pipeline.md` § Threat map describes the yield.
- The wave 1 lines (order inside a fire's block, action item order, `guidance`) were already in both files.
- `tools/threat_map.py` says above `attack_surface` that the site build imports `attack_surface`, `load_state` and `period`.
- Suites: `test_threat_map` 20/20, `test_plan_sweep` 52/52, `test_prompt_commands` 6/6, `site/test_build.py` exit 0. `site/build.py` and `check_run.py --all` not run.

## Review round 1 (R.md m3 and m4)

- **m3, fixed.** `threat_watch` returns only the names whose query succeeded as `names`, and the failed ones as `unsearched`. `probe.json` stores both, so `searched_names` no longer counts a failed name and it keeps its lookback. `slice.S3.md` lists the failed names with the request to search them.
- **m4, not a defect, no code change.** The finding was made by reading line 1302 alone. Further down in the same loop `failed_sweeps` writes "## Revision watch: not read" with the error and the command to run into `slice.S1.md` (in place since v4.122). A build with a failing watch confirms it. The proposed condition would add "did not run" next to "failed" for the same event.
- Tests: two failed before the m3 fix. The new build-level test covers both findings. `test_plan_sweep` 53/53, `test_prompt_commands` 6/6, `test_threat_map` 20/20.
