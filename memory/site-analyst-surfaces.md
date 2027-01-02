---
name: site-analyst-surfaces
description: Open before changing the source change panel on /ops/, how CVE titles are clipped, or the title length note of tools/state_edit.py
type: project
area: site
---

# Analyst surfaces

## Rules

- **Never tally the raw `sources_changed[].change` strings, and never make the record keys a controlled vocabulary just for the panel.** Why: the field is free text in the run records, so `/ops/` files each row under a kind by its opening words (`_source_change_kind` in `site/build.py`).
- **Keep `CVE_INDEX_TITLE_CHARS` (`site/build.py`) and `TITLE_CHARS` (`tools/state_edit.py`) equal.** Why: the note that `state_edit.py cve` prints over a long title stands for the length at which the CVE index clips it.

## Facts

- On 2027-01-02 the two numbers differ: `CVE_INDEX_TITLE_CHARS` is 110 and `TITLE_CHARS` is 180. The comment above `TITLE_CHARS` still says the index shows 180 characters.

## Recorded elsewhere

- [site/README.md](../site/README.md): `timeline.json`, `/hunt/`, the per-entry exports, the ATT&CK window layers, the MISP feed and the cost table of `/ops/`.
- [0081](../docs/adr/0081-the-site-keeps-no-list-of-the-reader-s-own-and-the-page-only.md): the site keeps no watch list of the reader.
