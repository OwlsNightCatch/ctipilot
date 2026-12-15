**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-15T05:24:39Z · ended_at=2026-12-15T05:27:58Z · duration_seconds=199

## Verification report: 2026-12-15T0355Z-intel (iter5, role fix-check)

### Deltas

- 1 DEUTZ 'which also hosts the legitimate update service': confirmed fixed. The clause now attaches to 'a different domain'; Microsoft says the updater pulls updates from deutz-diagnose domain (Update-Server path), breached by the attackers, and that official deutz.com shows no sign of impact.
- 2 Dystopia LeMagIT: confirmed fixed. LeMagIT: 'Mais cette dernière a commencé à montrer des signes d'instabilité avant la date du 9 décembre'; the entry states it and sets it against BleepingComputer's 'data-leak extortion site remains online'.
- 3 PK Softech dark-web clause label: confirmed fixed. Clause labelled 'Publica, 2026-12-14' rests on the page block 'Stand: 14.12.2026 / Keine Hinweise auf Veröffentlichung von Daten im Darkweb'; a matching sources[] record dated 2026-12-14 exists.
- 4 Czech record summary: confirmed fixed. It now states Metnar's unconfirmed direction and Klucka's indicated link to the earlier intrusion, both in the section and on denik.cz/forum24.cz (CTK).
- 5 PK Softech record summary: partly fixed. SEPOS confirmation and Publica status of 2026-12-14 added and correct; the section's Migros-Pensionskasse statement is still not in the summary (F11 advisory).
- 6 Vite record summary: confirmed fixed. 'exploitation targeting environment variables began less than 24 hours after the CVE identifier was issued' and 'much of the activity targets AI and infrastructure credentials' match SecurityWeek.
- 7 NemesIIS 2026-12-15 section: confirmed fixed for the new section (caution sits under CVE-2026-145705 on SSA-774070). Two older sections (2026-12-11, 2026-12-13T15:22:34Z) still state it unscoped: pre-existing, low-confidence advisory.
- 8 HashiCorp Exposure 'as of 2026-12-15, no later confirmation appears': confirmed fixed. The cached bulletin (read 2026-12-15) shows 2026-12-14 19:31 UTC as the latest update.

### F3 Citation does not support the claim

#2 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · "(low confidence) (pre-existing) 'Siemens revised SSA-774070 on 2026-12-10 (V1.1) to add Desigo CC family V10, and says installing the security update does not invalidate previously compromised credentials or cryptographic keys' (2026-12-11 section) and 'where configuration data may have been exposed before the update, it says to rotate secrets such as ASP.NET machine keys and database credentials, because installing the update does not invalidate them' (2026-12-13T15:22:34Z section)"
  (low confidence) (pre-existing) the iteration-4 fix scoped the caution to CVE-2026-145705 in the 2026-12-15 section, but two older sections still state it without that scope; on SSA-774070 the sentence 'Installing the security update does not invalidate previously compromised credentials or cryptographic keys' sits in the MITIGATIONS block under 'CVE-2026-145705' (the CVE-2026-142748 block lists only the access-restriction bullet). Not changed by this fire, so advisory for the next audit.
  class: scope

### F11 Editorial / less-is-more flags

#1 · 2026-10-09/publica-pk-softech-supplier-malware-intrusion-data-outflow · claim cb0ed42e2c · "record summary: 'PK Softech told watson.ch (reported 2026-12-14) that ... must assume all its customers are affected; watson.ch names the Pensionskasse SHP and the Pensionskasse Spital Netz Bern ... SEPOS confirmed protective measures ... and Publica's status of 2026-12-14 shows no indication of a dark-web publication.'"
  the iteration-4 fix added the SEPOS and Publica status clauses, but the 2026-12-15 section still carries one statement the record summary omits: 'For the Migros-Pensionskasse, PK Softech says that data of a small part of its insured persons and pensioners was held on the hacked infrastructure' (watson.ch lists it: 'Laut PK Softech waren auf der gehackten Infrastruktur Migros-Daten von einem kleinen Teil der Versicherten und Rentenbezüger abgelegt'). Add it to the summary or accept the shorter summary; advisory only.
  class: scope

### Verdict

CLEAN

Coverage: fix-check pass: no whole-run checks run; no missed angle assessed
Claims: 17 in scope, 17 with a verdict row (ok 17)

### Findings summary (machine-readable)

```yaml
- code: F11
  category: editorial-advisory
  class: scope
  entry: 2026-10-09/publica-pk-softech-supplier-malware-intrusion-data-outflow
  claim_id: "cb0ed42e2c"
  url_or_quote: "record summary: 'PK Softech told watson.ch (reported 2026-12-14) that ... must assume all its customers are affected; watson.ch names the Pensionskasse SHP and the Pensionskasse Spital Netz Bern ... SEPOS confirmed protective measures ... and Publica's status of 2026-12-14 shows no indication of a dark-web publication.'"
  summary: "the iteration-4 fix added the SEPOS and Publica status clauses, but the 2026-12-15 section still carries one statement the record summary omits: 'For the Migros-Pensionskasse, PK Softech says that data of a small part of its insured persons and pensioners was held on the hacked infrastructure' (watson.ch lists it: 'Laut PK Softech waren auf der gehackten Infrastruktur Migros-Daten von einem kleinen Teil der Versicherten und Rentenbezüger abgelegt'). Add it to the summary or accept the shorter summary; advisory only."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
  url_or_quote: "(low confidence) (pre-existing) 'Siemens revised SSA-774070 on 2026-12-10 (V1.1) to add Desigo CC family V10, and says installing the security update does not invalidate previously compromised credentials or cryptographic keys' (2026-12-11 section) and 'where configuration data may have been exposed before the update, it says to rotate secrets such as ASP.NET machine keys and database credentials, because installing the update does not invalidate them' (2026-12-13T15:22:34Z section)"
  summary: "(low confidence) (pre-existing) the iteration-4 fix scoped the caution to CVE-2026-145705 in the 2026-12-15 section, but two older sections still state it without that scope; on SSA-774070 the sentence 'Installing the security update does not invalidate previously compromised credentials or cryptographic keys' sits in the MITIGATIONS block under 'CVE-2026-145705' (the CVE-2026-142748 block lists only the access-restriction bullet). Not changed by this fire, so advisory for the next audit."
```

## Retro

none: the scope file's passages were enough to locate each claim; several passage pointers named a different page than the claim's own source (Czech headline, Dystopia title), so the entry's citations had to be read for the real page.
