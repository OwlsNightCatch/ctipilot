**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-31T06:47:37Z · ended_at=2026-12-31T06:51:03Z · duration_seconds=206

## Verification report: 2026-12-31T0355Z-intel (iter7, role fix-check)

### Deltas

- #1 (F9, glibc summary): confirmed fixed. The summary now says current Linux distribution releases, none yet for OpenShift node images, which matches Red Hat's 'OpenShift Container Platform 4 and 5 ... Affected' rows under unfixed package states.
- #2 (F11, ActiveMQ 'two flaws'): applied and matches Lupovis ('We do not know which of the two bugs the crew used against each broker'). The new wording names no second flaw in the section or record summary (advisory F11 below).
- #4 (F3, Chrome update date): confirmed fixed. The page prints 'Update (12/11/2026)' with the private-PKI statement; the sentence now dates it 2026-12-11.
- #5 (F3, Zabbix ticket status): confirmed fixed. The ticket shows Resolution Unresolved and a Reproducer section and is now cited for them; CERT-Bund keeps its own clause (portal record noPatch: true).

### F11 Editorial / less-is-more flags

#1 · 2026-12-29/cve-2026-149118-apache-activemq-classic-websocket · claim a7b4daba18 · "A mining crew ran its payload on 19 brokers by one of the two flaws; Lupovis could not tell which for each broker"
  The fix left "the two flaws" without its second member: neither the update section nor its record summary ("by one of the two flaws, which for each is unknown") names CVE-2026-149118. The only flaw named before the phrase is CVE-2026-34197, and the two CVEs that follow (CVE-2026-149112, CVE-2026-154292) are the bypasses, which a reader can take for the pair. https://www.lupovis.io/blog/papercut-halo2shell-monero-crew-p2s names the pair: "either through the Jolokia API with the default admin:admin login (CVE-2026-34197) or through the WebSocket transport with no login (CVE-2026-149118)". Fix in both places: "by CVE-2026-34197 or CVE-2026-149118; Lupovis could not tell which for each broker".

### Verdict

CLEAN

Coverage: no missed angle found (fix-check: no whole-run checks)
Claims: 18 in scope, 18 with a verdict row (ok 18)

### Findings summary (machine-readable)

```yaml
- code: F11
  category: editorial-advisory
  entry: 2026-12-29/cve-2026-149118-apache-activemq-classic-websocket
  claim_id: "a7b4daba18"
  url_or_quote: "A mining crew ran its payload on 19 brokers by one of the two flaws; Lupovis could not tell which for each broker"
  summary: >-
    The fix left "the two flaws" without its second member: neither the update section nor its record summary ("by one of the two flaws, which for each is unknown") names CVE-2026-149118. The only flaw named before the phrase is CVE-2026-34197, and the two CVEs that follow (CVE-2026-149112, CVE-2026-154292) are the bypasses, which a reader can take for the pair. https://www.lupovis.io/blog/papercut-halo2shell-monero-crew-p2s names the pair: "either through the Jolokia API with the default admin:admin login (CVE-2026-34197) or through the WebSocket transport with no login (CVE-2026-149118)". Fix in both places: "by CVE-2026-34197 or CVE-2026-149118; Lupovis could not tell which for each broker".
```

## Retro

The CERT-Bund 'unpatched' marker is on neither the cached advisory body nor its CSAF (only the portal list feed carries noPatch), so confirming one claim took several extra fetches.
Change that would help: have the BSI extract print the portal record's noPatch flag in the cached body.
