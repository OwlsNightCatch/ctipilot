**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-04T05:13:32Z · ended_at=2026-12-04T05:19:12Z · duration_seconds=340

## Verification report: 2026-12-04T0355Z-intel (iter5.s1, role post-fix)

### Deltas

- iter4 #3 (F11 Zimbra, chain-PoC term): confirmed fixed. The body now glosses the root step as a separate local vulnerability, which the CVE-2026-93643 page words as "transition from that service account to root is a separate local vulnerability and is documented only in applicable chain writeups"; no contradiction with "not root" remains and no new unsupported fact was introduced.
- iter4 #4 (F11 Zimbra, T1574.006): confirmed fixed. techniques is [T1190, T1574.006]; attack_data resolves T1574.006 as Dynamic Linker Hijacking, and both CVE pages describe the planted library loaded through the converter search path.

### F8 Needs more research

#1 · 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve · "The planted file is a previously absent libpthread.so.0 beside the x2t converter, written through a POST to the downloadas route with a traversal path in its JSON command or a POST to the docbuilder route with an editor token (...); look in web access logs, converter-directory file creation and converter child processes."
  Detection presents the planted libpthread.so.0 as the artefact to find but drops what the already cited pages say about it. The CVE-2026-93646 page: "They remove the planted library and temporary command-output files. ... the generated task/result cache remains until normal OnlyOffice expiry"; the CVE-2026-93643 page: "The generated conversion key's cache, including the returned output, is left for OnlyOffice's normal expiry. Removing the planted library does not remove that cache." (Rapid7's investigation guide, detections/document_service.md, which I fetched, says the same: "Absence of the library therefore does not rule out previous execution.") A responder who checks the converter directory after the fact and finds no library would read the host as clean. Fix: add one cited clause that the public PoCs delete the library after running, so an absent file proves nothing, and name the evidence that remains: the request-log hits and the conversion cache beneath /opt/zimbra/onlyoffice/documentserver/App_Data/cache (the path is in the CVE-2026-93643 page package diff).

### Verdict

NEEDS_FIXES (truth: 0, editorial: 1, advisory: 0)

Coverage: no missed angle found (the run record dispositions every digest item; Acquia, Django4Shell and Veeam are explicit borderline drops, not omissions; the Zimbra entry is a distinct finding from the 2026-12-02 nine-flaw entry, whose CVEs do not overlap)
Claims: 34 in scope, 34 with a verdict row (ok 34)

### Findings summary (machine-readable)

```yaml
- code: F8
  category: needs-more-research
  entry: 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve
  url_or_quote: The planted file is a previously absent libpthread.so.0 beside the x2t converter, written through a POST to the downloadas route with a traversal path in its JSON command or a POST to the docbuilder route with an editor token (...); look in web access logs, converter-directory file creation and converter child processes.
  summary: 'Detection presents the planted libpthread.so.0 as the artefact to find but drops what the already cited pages say about it. The CVE-2026-93646 page: "They remove the planted library and temporary command-output files. ... the generated task/result cache remains until normal OnlyOffice expiry"; the CVE-2026-93643 page: "The generated conversion key''s cache, including the returned output, is left for OnlyOffice''s normal expiry. Removing the planted library does not remove that cache." (Rapid7''s investigation guide, detections/document_service.md, which I fetched, says the same: "Absence of the library therefore does not rule out previous execution.") A responder who checks the converter directory after the fact and finds no library would read the host as clean. Fix: add one cited clause that the public PoCs delete the library after running, so an absent file proves nothing, and name the evidence that remains: the request-log hits and the conversion cache beneath /opt/zimbra/onlyoffice/documentserver/App_Data/cache
    (the path is in the CVE-2026-93643 page package diff).'
```

## Retro

The Rapid7 tracker pages and the Huntress page are 16-24 KB, so reading each once whole was cheaper than per-claim greps; the scope passages are 200-char windows that repeat across a page.
The investigation guide that the cited CVE page links (detections/document_service.md) is not in the cache or the scope pages block; a linked-page hint for Detection claims would let a verifier judge dropped depth without a fresh fetch.
none further
