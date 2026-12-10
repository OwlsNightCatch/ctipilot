**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-10T05:37:58Z · ended_at=2026-12-10T05:45:09Z · duration_seconds=431

## Verification report: 2026-12-10T0355Z-intel (iter3.s1, role post-fix)

### Deltas

- 1. NemesIIS Huntress count split by snapshot: confirmed fixed. Update #3 gives 2261 hosts at December 10 2:30 UTC, Update #2 gives the probed/minority/hands-on breakdown at December 9 21:00 UTC; the entry now names each as-of time.
- 2. NemesIIS legacy-path hedge: confirmed fixed. Huntress 'Reports also say the exploit needs legacy path handling' and watchTowr 'currently believed to be a requirement' match the entry's 'is believed to need'.
- 3. Neuchatel date: confirmed fixed ('said on 2026-12-09'); the release is dated 09 decembre 2026. A low-confidence F9 notes its patch date (9 Dec) differs from Microsoft's 8 Dec release without comment.
- 4. Linux EUVD revision: confirmed fixed. Body now reads 'updated 2026-12-09' beside the 2026-06-19 publication label; the page header shows both dates.
- 6. Shibboleth actions[1] removed: confirmed fixed (one action left, record fields body, evidence, sourcing_note, summary match the word diff).
- 7. Run record Published paragraph: confirmed fixed. Five new critical entries (NemesIIS, F5 APM, Cisco, FortiManager, PAN-OS) plus Apereo, Nestle the only routine incident; entry priorities and counts match the files.
- 8. Linux summary 'since 2026-12-09': confirmed fixed.
- 9. KEV facts line: facts line now reads 1 not covered while kev-window.txt and the tool header say 2 not covered (tool quirk, advisory F11 only).
- 10. cves_seen label for CVE-2026-52910: confirmed fixed ('race condition' in coverage_lookup output).

### F3 Citation does not support the claim

#1 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · claim 6d9afcd1e9 · "HTTP status codes do not show whether an exploit worked; a 404 to a crafted path proves nothing"
  Huntress (https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet) says 'HTTP status codes don't reliably tell whether an exploit worked' and 'a 404 or 400 on a crafted path does not by itself show that a server is patched'. The entry drops 'reliably' and states 'proves nothing' where the page says 'does not by itself show'. Write 'do not reliably show whether an exploit worked; a 404 or 400 on a crafted path does not by itself show a server is patched'.
  class: modality

#2 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · claim 2f9a83cd3d · "exploitation is stated by NCSC-UK, CISA's catalogue and the telemetry of VulnCheck, Huntress and GreyNoise"
  (low confidence) GreyNoise is not among the entry's sources and appears on no cited page except CERT-EU, which relays it: 'Searchlight Cyber ... has since reported that a proof-of-concept exploit was published by VulnCheck and that GreyNoise recorded in-the-wild exploitation [3]'. The VulnCheck, Huntress and watchTowr pages carry no GreyNoise mention. Say GreyNoise's report is relayed by CERT-EU from Searchlight Cyber, or drop GreyNoise from the list.
  class: attribution

### F9 Surface contradiction

#3 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · "is applying the patch published that day; its release names no CVE"
  (low confidence) Neuchatel's release says 'en appliquant le correctif publie le 9 decembre 2026' while the body states Microsoft fixed the flaw on 2026-12-08 (MSRC 'Released 2026-12-08', revised 2026-12-09 only to remove table rows). The entry reports Neuchatel's date without noting it differs from the vendor's release date, so a reader cannot tell whether it is the same patch. One clause saying the release gives no patch name or CVE and its date differs from Microsoft's would settle it.

### F11 Editorial / less-is-more flags

#4 · 2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol · "entities: []"
  (low confidence) Advisory, frontmatter hygiene: the update adds Schneider Electric Modicon M241, M251, M262, M660, PacDrive 3 LMC and VIVAVIS ACOS 750 to affected_products, and entities/registry.yaml now holds product:vivavis-acos-750 (first_seen 2026-12-01) and the five Schneider product keys, but no entry references them (entities stays empty), so the registry keys are orphaned and a lookup on these products finds no entry. Link the keys on the entry or leave the registry rows out.

#5 · runs/2026-12-10/2026-12-10T0355Z-intel · "KEV window 7 addition(s), 1 not covered"
  Advisory: work/2026-12-10T0355Z-intel/kev-window.txt (refreshed 05:35) and `python3 tools/kev_window_diff.py --since 2026-12-07` both print 'KEV additions since 2026-12-07: 7 (2 not covered by the store)'. The generated facts line says 1 because run_record.py overwrites the header count with the number of rows labelled NOT COVERED (CVE-2026-23871), leaving CVE-2026-144435 (MENTION-ONLY) out. The KEV paragraph below accounts for both, so one clause saying the facts line counts only the NOT COVERED row would remove the apparent mismatch.

### Verdict

NEEDS_FIXES (truth: 1, editorial: 0, advisory: 4)

Coverage: no missed angle found
Claims: 67 in scope, 67 with a verdict row (F3 2, ok 65)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
  claim_id: 6d9afcd1e9
  url_or_quote: "HTTP status codes do not show whether an exploit worked; a 404 to a crafted path proves nothing"
  summary: "Huntress (https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet) says 'HTTP status codes don't reliably tell whether an exploit worked' and 'a 404 or 400 on a crafted path does not by itself show that a server is patched'. The entry drops 'reliably' and states 'proves nothing' where the page says 'does not by itself show'. Write 'do not reliably show whether an exploit worked; a 404 or 400 on a crafted path does not by itself show a server is patched'."
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
  claim_id: 2f9a83cd3d
  url_or_quote: "exploitation is stated by NCSC-UK, CISA's catalogue and the telemetry of VulnCheck, Huntress and GreyNoise"
  summary: "(low confidence) GreyNoise is not among the entry's sources and appears on no cited page except CERT-EU, which relays it: 'Searchlight Cyber ... has since reported that a proof-of-concept exploit was published by VulnCheck and that GreyNoise recorded in-the-wild exploitation [3]'. The VulnCheck, Huntress and watchTowr pages carry no GreyNoise mention. Say GreyNoise's report is relayed by CERT-EU from Searchlight Cyber, or drop GreyNoise from the list."
- code: F9
  category: surface-contradiction
  entry: 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
  url_or_quote: "is applying the patch published that day; its release names no CVE"
  summary: "(low confidence) Neuchatel's release says 'en appliquant le correctif publie le 9 decembre 2026' while the body states Microsoft fixed the flaw on 2026-12-08 (MSRC 'Released 2026-12-08', revised 2026-12-09 only to remove table rows). The entry reports Neuchatel's date without noting it differs from the vendor's release date, so a reader cannot tell whether it is the same patch. One clause saying the release gives no patch name or CVE and its date differs from Microsoft's would settle it."
- code: F11
  category: editorial-advisory
  entry: 2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol
  url_or_quote: "entities: []"
  summary: "(low confidence) Advisory, frontmatter hygiene: the update adds Schneider Electric Modicon M241, M251, M262, M660, PacDrive 3 LMC and VIVAVIS ACOS 750 to affected_products, and entities/registry.yaml now holds product:vivavis-acos-750 (first_seen 2026-12-01) and the five Schneider product keys, but no entry references them (entities stays empty), so the registry keys are orphaned and a lookup on these products finds no entry. Link the keys on the entry or leave the registry rows out."
- code: F11
  category: editorial-advisory
  entry: runs/2026-12-10/2026-12-10T0355Z-intel
  url_or_quote: "KEV window 7 addition(s), 1 not covered"
  summary: "Advisory: work/2026-12-10T0355Z-intel/kev-window.txt (refreshed 05:35) and `python3 tools/kev_window_diff.py --since 2026-12-07` both print 'KEV additions since 2026-12-07: 7 (2 not covered by the store)'. The generated facts line says 1 because run_record.py overwrites the header count with the number of rows labelled NOT COVERED (CVE-2026-23871), leaving CVE-2026-144435 (MENTION-ONLY) out. The KEV paragraph below accounts for both, so one clause saying the facts line counts only the NOT COVERED row would remove the apparent mismatch."
```

## Retro

The scope listed 67 claims across 5 entries but several rows carry no passage (restating clauses such as Defender takeaway tails); those needed the entry read anyway, so passages for derived and takeaway rows would save a lookup.
kev_window_diff header (2 not covered) and run_record.py facts (1 not covered) disagree because of a key overwrite in run_record.kev_window; fixing the tool would stop it being raised every pass.
None otherwise: the cached bodies and the page-by-page grep were enough for every claim.
