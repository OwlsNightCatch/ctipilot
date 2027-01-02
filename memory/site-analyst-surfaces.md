---
name: site-analyst-surfaces
description: Open before changing the source change panel on /ops/
type: project
area: site
---

# Analyst surfaces

## Rules

- **Never tally the raw `sources_changed[].change` strings, and never make the record keys a controlled vocabulary just for the panel.** Why: the field is free text in the run records, so `/ops/` files each row under a kind by its opening words (`_source_change_kind` in `site/build.py`).

## Recorded elsewhere

- [site/content_model.py](../site/content_model.py) `CVE_TITLE_CHARS`: the one length at which the CVE index clips a title and `tools/state_edit.py cve` prints its note.
- [site/README.md](../site/README.md): `timeline.json`, `/hunt/`, the per-entry exports, the ATT&CK window layers, the MISP feed and the cost table of `/ops/`.
- [0081](../docs/adr/0081-the-site-keeps-no-list-of-the-reader-s-own-and-the-page-only.md): the site keeps no watch list of the reader.
