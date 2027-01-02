---
name: source-fetch-blocks
description: Open when a vendor page reads without its decisive text, a status page or news date misleads, or before changing the PDF extractor
type: reference
area: sources
---

# Vendor pages and reads that mislead

## Rules

- **Read `https://security.paloaltonetworks.com/json/CVE-…` before you write anything about the release state of a Palo Alto hotfix, and print each `timeline[].value` in full, never a truncated slice.** Why: on 2026-10-25 the product table showed three builds without ETA while the solution text still said "upcoming", and only the timeline said "as these versions are released". `extract` of the advisory page returns the product table and FAQ but not the revision history.
- **Do not take a claim as absent from an HPE Networking bulletin because the CSAF or `.txt` advisory lacks it.** Why: the bulletin carries an "IMPORTANT NOTE" on affected hardware and VMs that the CSAF and `.txt` omit (2026-10-25). `support.hpe.com/hpesc/public/docDisplay?docId=…` is a JavaScript shell to every transport in the container, and the reader (`python3 tools/fetch_source.py jina <URL>`) renders it.
- **Test a change to the PDF extractor against a genuine advisory, not only the synthetic suite (`tools/test_fetch_source_pdf.py`).** Why: real PDFs find real bugs.

## Facts

- ZeroTier's status page is a shell. `python3 tools/fetch_source.py url --direct https://status.zerotier.com/api/posts/<id>` reads the notice (2026-12-25).
- heise's news sitemaps do not read from the container, so a heise lead never gets the re-dated flag of `news-search` (2026-12-06).
- Open for the operator: on 2026-12-03 a permission check denied a session's POST to the listing API of Broadcom's support portal, and the note of that morning said not to retry it. The recipe `python3 tools/fetch_source.py broadcom` was committed less than two hours later (commit 1f951beb7). It sends that POST, and the planner probes it on every fire. No record shows that the operator allowed it. Until the operator decides, leave the recipe as it is and add no other endpoint of that portal.

## Recorded elsewhere

- [agents/cti-research.md](../agents/cti-research.md): the fetch ladder and the structured recipes.
- [sources/sources.json](../sources/sources.json): the recipe of each source, in its `notes`.
- [tools/check_run.py](../tools/check_run.py): the hosts that serve no text (`_JS_RENDERED_HOSTS`).
