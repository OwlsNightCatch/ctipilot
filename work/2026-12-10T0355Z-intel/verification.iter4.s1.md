**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-10T05:48:08Z · ended_at=2026-12-10T05:54:31Z · duration_seconds=383

## Verification report: 2026-12-10T0355Z-intel (iter4.s1, role post-fix)

### Deltas

- 1 (NemesIIS Detection status-code wording): confirmed fixed. The entry now reads 'do not reliably show whether an exploit worked, and a 404 or 400 on a crafted path does not by itself show a server is patched', which matches Huntress ('HTTP status codes don't reliably tell whether an exploit worked'; 'a 404 or 400 on a crafted path does not by itself show that a server is patched'). The CVSS parenthetical and reverse-shell clause cuts introduced nothing wrong (T1059.001 still rests on the Huntress PowerShell reverse shell passage); body measures 550 words.
- 2 (GreyNoise in the NemesIIS sourcing_note): confirmed fixed. The note now names NCSC-UK, CISA's catalogue, VulnCheck and Huntress; GreyNoise appears only in CERT-EU's relay.
- 3 (Neuchatel clause): confirmed fixed. 'a patch it dates 2026-12-09, a day after Microsoft's release; its release names no CVE' matches the release ('en appliquant le correctif publie le 9 decembre 2026', 'serveurs Microsoft', no CVE); MSRC released 2026-12-08.
- 4 (CODESYS entities[]): confirmed fixed. entities[] lists the six product keys (Modicon M241, M251, M262, M660, PacDrive 3 LMC, VIVAVIS ACOS 750) and the record's fields name entities.
- 5 (run record KEV paragraph): confirmed fixed. kev_window_diff prints 7 additions, 2 not covered (CVE-2026-23871 NOT COVERED, CVE-2026-144435 MENTION-ONLY), 5 COVERED, which is what the paragraph says.
- 6 (Infomaniak routine word count, declined): read and not re-raised. The gate bound applies to an empty techniques[]; the entry maps T1530 and the update's facts (encryption key reached, data treated as exposed, rotation action) are reader-facing.

### F3 Citation does not support the claim

#1 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · claim e628db100b · "(low confidence) CERT-EU names Exchange Server and SharePoint Server (...), and reports Huntress collected add Outlook on the web, RD Web Access and WSUS ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet))"
  (low confidence) Huntress writes 'Reports name Exchange (Outlook on the web), RD Web Access, WSUS and Citrix portals among the exposed products': unnamed outside reports, not products Huntress collected. 'reports Huntress collected add' reads as Huntress's own collection (and the subject drifts from CERT-EU). Say 'and Huntress relays reports naming Outlook on the web, RD Web Access, WSUS and Citrix portals'.
  class: attribution

### Verdict

CLEAN

Coverage: no missed angle found (the 7 KEV additions of the window are covered or have a disposition; two web searches for further in-window exploited flaws or Swiss public-sector incidents surfaced nothing dated in the window)
Claims: 62 in scope, 62 with a verdict row (F3 1, ok 61)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
  claim_id: e628db100b
  url_or_quote: "(low confidence) CERT-EU names Exchange Server and SharePoint Server (...), and reports Huntress collected add Outlook on the web, RD Web Access and WSUS ([Huntress, 2026-12-09](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet))"
  summary: "(low confidence) Huntress writes 'Reports name Exchange (Outlook on the web), RD Web Access, WSUS and Citrix portals among the exposed products': unnamed outside reports, not products Huntress collected. 'reports Huntress collected add' reads as Huntress's own collection (and the subject drifts from CERT-EU). Say 'and Huntress relays reports naming Outlook on the web, RD Web Access, WSUS and Citrix portals'."
```

## Retro

Reading the cached Huntress page whole (45 KB, a live-updated post) cost the most; a per-claim passage grep tuned to the labelled-line clauses would have sufficed.
Scope rows for Infomaniak and the Linux entry carried no passages for several claims, so I read the 4 KB bodies whole; that was cheap, no change needed.
none beyond: print the Limes changelog item dates beside each item (the extract flattens them), which would have saved reading the raw HTML.
