# Fix set S: sources, backlog rows, parliament fallback

## 1. Source edits (L5 section 3)

Ran the 12 approved commands. The list as run is `scratch/S-edits.sh`. No command failed. I changed two texts first:
- `parlament-ch-odata`: the prepared note named a manual route. The recipe now falls back by itself, so the note says that and names the texts route.
- `hn-incident-notices`: the note now opens with "Discovery lead only, hence reliability D: never cite this feed or a Hacker News thread" (`scratch/S-src-hn.json`).

`state_edit.py check`: both files canonical. Health verdicts of 2026-12-25T13:09Z, reader keys blank:

| Record | Verdict | Newest item |
|---|---|---|
| watchtowr-intelligence (essential) | relevant | 2026-12-22 |
| watchtowr (standard) | relevant | 2026-11-05 |
| hn-incident-notices (new candidate) | relevant | 2026-12-25 |
| censys-blog | relevant | 2026-12-18, see below |
| binarly-blog | relevant | 2026-11-03 |
| cert-pl (standard) | relevant | 2026-12-23 |
| parlament-ch-odata | relevant, through the fallback | 2026-12-20 |
| ahnlab-asec, forescout-research, f6-press-releases, kaspersky-securelist | webfetch-only | none, by design |
| schneier (demoted) | unreadable | none |

- The Censys listing recipe returns the 12-22 and 12-23 posts. The health file still shows 12-18 as the newest item. The listing gives no `published` value, so the planner compares it with its last read. I did not trace where health takes 12-18 from.
- `webfetch-only` means the container cannot read the record. This health run did not test WebFetch. L5 did.
- `kaspersky-securelist` shows action `none`, not the `needs-demote` L5 saw on its copy.
- `state/source_health.json` also changed for `seppmail-status` and `netskope-threatlabs`, which I did not name in `--only`.

## 2. Parliament fallback

`tools/fetch_source.py`: new `_parlament_fallback` and `parlament_read`, `parlament_feed` takes the source and a note, CLI branch and help text. Test: `test_parlament_falls_back_to_openparldata` in `tools/test_fetch_source_extract.py`, seen failing before the code, no network.

- The fallback runs only when `ws.parlament.ch` fails. If both fail, the error names both. A body without its list is an error, never "no affair".
- `updated_at` on this API moves on bulk re-imports: a 2007 motion carried 2026-12-25, and 51 of 193 "Cyber" affairs read as changed since 12-18. So an affair counts by its latest past event.
- The API carries an event one to two days late. The PUBLICA answer of 12-07 arrived at 12-09T04:53, which a daily window would miss. The feed therefore dates a fallback item by the record change, at most three days after the event. The title states the event date.
- One request per term, six per call, about 1 MB for "Cyber".
- Live: `parlament --days 30` exits 0 with 9 affairs, 26.8086 (the PUBLICA answer) among them. Before the change `parlament --days 14` exited 1 with HTTP 403.
- Limit: "Federal Council answer on the affair" comes from two event titles. An answer under another title is listed without that mark.

## 3. Backlog rows

Five rows in `state/coverage_backlog.md` § Open: MongoDB, ZeroTier, SEPPmail, Censys, amendes.gouv.fr. I read each lead live. Points that sharpen the brief:
- MongoDB: the vendor's alerts page (2026-12-22, score 9.3) lists versions before 8.0.29 and before 9.0.3 as affected. That supports "fixed". I did not re-read CERT-FR.
- ZeroTier: the vendor says it cannot confirm that the controller keys were accessed and has no evidence of it. The row says so.
- amendes.gouv.fr: the prosecutor's statement is in Le Monde of 2026-12-24, linked in the row.

The replay folder `work/2026-12-25T1220Z-replay` disappeared while I worked. I did not delete it. No row depends on it.

## 4. Memory

`.claude/memory/source-fetch-blocks.md`: a new section of four bullets, and the Schneier mention marked as demoted.

## Tests

state_edit 13/13, source_health 23/23, prompt_commands 6/6, fetch_source: extract 75/75, msrc 6/6, news 15/15, oracle 3/3, pdf 14/14.

## For the prompts

- Command unchanged: `python3 tools/fetch_source.py parlament [--days N] [--terms a,b] [--feed]`.
- On the fallback the first line reads `parlament: answered by api.openparldata.ch, ws.parlament.ch failed (HTTP 403)` and each affair line ends with `texts <https://api.openparldata.ch/v1/affairs/<id>/texts>`. Read that link with `url --direct` for the answer text.
- With `--feed` the JSON carries `source` and, on the fallback, `note`.
