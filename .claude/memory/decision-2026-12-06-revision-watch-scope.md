---
name: Revision watch scope and the listing probe (v4.68)
description: Why WATCH_RE is separate from LIVING_RE, how victim pages are chosen, and why general press decides quiet on a stricter vocabulary
type: project
---

v4.68 (2026-12-06) widened what the Phase 0 revision watch reads and what the probe can read. Keep these splits when editing the tools.

**WATCH_RE is separate from claim_ledger.LIVING_RE on purpose.** LIVING_RE also decides which pages a verifier re-reads fresh within a fire, and every addition there costs a fetch per pass. Pages that revise over days (NCSC-NL versions, EUVD records, CERT-EU and Cyber Centre advisories, hyphenated security-advisories paths) belong in `revision_watch.WATCH_RE` only. GitHub's listing API is excluded (one read is a whole repository's advisory list). Structured reads (EUVD, NCSC-NL) count as readable from 250 characters.

**Victim pages:** a source of an active `incident` entry is first party when its host carries a distinctive word of the entry's incident or product keys (`victim_tokens`, with a stop list of generic words and hyphen pairs joined, so gl-inet.com matches incident:glinet-…). PDFs are left out. Their changes render into slice.S4.md, which the audit's G2 also reads. A victim's follow-up published as a new URL is not caught here: the press sweep and newsroom reads find those.

**HTML listing as an undated sitemap:** `fetch_source.py sitemap <listing page> --prefix <post path>` falls back to the page's links when the body is not a urlset, and the probe compares them with the last fire's read (`undated_sitemap`). Use it only for a feedless blog whose sitemap omits its posts or that has none (ncc-research, cert-eu-blog, venarix, sans-newsbites). A dated sitemap or feed is always better.

**General press quiet rule:** a `content_scope: general-news` feed decides quiet on `_PRESS_TITLE_RE`, the security vocabulary without bare attack words (Angriff, attaque, attacco, aanval), because in general press they are violence or war. IT press keeps the broad vocabulary (it-connect and next-ink headlines like "Shadow à l'arrêt après des attaques" are real incidents). Mark a tabloid or wire feed general-news when adding it.

**How to apply:** a truth pass that finds a publisher revision on an unwatched page names which of the three patterns missed it (quality-audit.md item 15) instead of widening LIVING_RE.
