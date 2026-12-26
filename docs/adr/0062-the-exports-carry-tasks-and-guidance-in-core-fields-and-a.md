# 0062. The exports carry tasks and guidance in core fields, and a new form moves their date

- **Status:** accepted
- **Date:** 2026-12-26
- **Deciders:** operator (order to build the findings of the architecture challenge, 2026-12-26), session_01L6RbRRbWAfC8x5A71Fd9eU (design)

## Context

The STIX export carried the Exposure, Detection, Triage and takeaway lines only in the platform's own property extension. OpenCTI and the MISP converter skip a foreign extension, so 234 Detection lines in `recent.json` reached nobody through them. The tasks stood in neither the STIX export nor the MISP feed.

Moving them raised a second question. An object's `modified` followed the entry's changelog. A new form of the exported text leaves no changelog record, so old objects would have changed under an old date. A consumer that polls by date would never have seen it.

## Decision

1. **Core fields.** The report's `description` holds headline, summary, tasks and the four guidance lines. The MISP event holds the tasks as a text attribute. The extension keys stay as they are.
2. **Dates.** `TEXT_FORMAT_AT` in `site/stix_model.py` is the moment the form of the exported text last changed. An object with the new form, or with the label of rule 4, is never dated earlier. Whoever changes the form raises the value in the same commit: later than the newest changelog record, not after the publish.
3. **Vulnerabilities.** A vulnerability's `modified` is the latest of its `last_seen`, the last change of an entry that states it, and rule 2. A CVE in several entries lists Affected and Fixed per finding and never takes one entry's fix for all. The CVE page and `data/cves.json` follow the same rule.
4. **Legacy entries.** The report of an entry that no audit has re-verified carries the label `not-re-verified`. The audit that clears it moves `modified`, also when it leaves no changelog record. The MISP event, which has a tag for it, moves the same way.

Ids, `created` and `published` never move.

## Consequences

A platform that reads only core fields gets the tasks and the detection text. In a test import through `misp-stix` all of them arrived. `bundle.json` grew by 20%, `recent.json` by 25%. On the first build 1,294 reports get a new date, 1,115 of them with a new text and 179 with the label alone. 28 vulnerabilities get a new text and a new date, and 1,539 a new date only. `recent.json` carries only its window, so a consumer imports `bundle.json` once after a change of form. No import into a live OpenCTI was made.

## Alternatives rejected

- Keep the guidance in the extension alone and document it: OpenCTI and the MISP converter do not read it.
- Remove the extension keys: they keep the lines apart as fields. No consumer that reads them is known.
- Add a second or a millisecond to the old date: a filter on "modified since my last poll" misses it.
- Store a hash of each exported text: state that must be kept for ever, for an event that is rare.

## Reopen when

A consumer reports that an import duplicates or loses objects after a change of form, or a platform starts to read the extension.

## Links

Supersedes nothing · [0040](0040-read-interfaces-only-read.md) · [0008](0008-triage-ready-vendor-neutral-entries.md) · CHANGELOG 4.163 · `site/stix_model.py` · `site/misp_model.py` · `site/test_exports_guidance.py` · `docs/pipeline.md` "Rendering" · `docs/audits/2026-12-26-architecture-challenge.md` F12 and F1 · `work/platform-review-2026-12-26/impl/S2.md`
