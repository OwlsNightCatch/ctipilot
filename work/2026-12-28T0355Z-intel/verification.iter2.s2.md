**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-28T05:23:38Z · ended_at=2026-12-28T05:27:09Z · duration_seconds=211

## Verification report: 2026-12-28T0355Z-intel (iter2.s2, role post-fix)

### Deltas

- #1 (Danfoss 'until the upgrade is done'): confirmed fixed; the section now reads 'Upgrade to 5.5.2 or later; keep the management interface off the public internet', which the advisory's standing mitigation supports.
- #4 (Danfoss record type): confirmed; the record and section are now type update, fields match the diff.
- #5 (NemesIIS record summary): confirmed; the summary now states the INC claim.
- #8 (MSPbots descriptor): confirmed; cited to SMTPedia on its own clause.
- #10 (MSPbots rotate/no new key): applied, but Hudu's credentials in articles and company notes are still left out (new F8).
- #11 (MSPbots export, revoke, reset): confirmed against Guardz.
- #12 (Guardz conclusion): confirmed against Guardz.
- #13 (MSPbots detection bullets): applied, but the Entra bullet's Guardz signs sit under a SMTPedia citation only (new F5).
- #16 (MSPbots sourcing note): confirmed fixed.

### F3 Citation does not support the claim

#5 · 2026-12-28/mspbots-breach-attackers-used-the-automation-vendor-s · claim 158b837634 · ""It saw MSPbots Entra applications used maliciously in other environments on 25 December""
  (low confidence) SMTPedia dates the confirmation: "On 25 December Huntress confirmed malicious use of MSPbots Entra applications in other partner environments". The entry's word order reads as if the use itself took place on 25 December. Fix: "On 25 December it confirmed malicious use of MSPbots Entra applications in other environments".
  class: date

### F5 Claims missing inline citation

#1 · 2026-12-28/mspbots-breach-attackers-used-the-automation-vendor-s · claim f05c92dfb7 · ""Entra ID: new app credentials, consent grants or role assignments, and non-interactive or service-principal sign-ins by the MSPbots application ID doing anything new.""
  The Detection line cites only SMTPedia, which asks to preserve Entra sign-in and audit logs and names none of these signs. They come from Guardz ("Sweep for new app credentials, consent grants, role assignments, inbox rules and transport rules from December 23 onward"; "Trail non-interactive and service principal sign-ins by application ID"). Fix: add ([Guardz, 2026-12-27](https://guardz.com/blog/mspbots-breach-microsoft-365/)) to this bullet.
  class: uncited

### F8 Needs more research

#2 · 2026-12-28/mspbots-breach-attackers-used-the-automation-vendor-s · "actions[1]: "rotate the secrets it used and the IT Glue or Hudu passwords those keys could read, former integrations included.""
  A Hudu customer whose MSPbots key had no password access would rotate nothing. The cited Hudu post says: "Rotate any credentials written directly in articles or company notes. An API key may be able to read these even without password access." Fix: "... the secrets it used, the IT Glue or Hudu passwords those keys could read, and any credentials typed into Hudu articles or company notes (readable without password access), former integrations included."
  class: actions

#3 · 2026-12-28/mspbots-breach-attackers-used-the-automation-vendor-s · "actions[2]: "Search Entra ID, Exchange and documentation-tool audit logs from 23 December for MSPbots application sign-ins, ...""
  The action says search but not keep, so logs can age out before or during the review. The cited SMTPedia says "Preserve audit logs, including Entra sign-in and audit logs, from 23 December onward before anything rotates them out", and Hudu says self-hosted customers should "Preserve your web server or reverse proxy access logs now". Fix: "Export and keep, then search, Entra ID, Exchange and documentation-tool audit logs from 23 December ..."
  class: actions

### F9 Surface contradiction

#4 · 2026-08-28/claroty-danfoss-ak-sm-800a-code-of-the-day-rce · "sourcing_note: "The CVE identifiers are 2025-dated because Danfoss published its advisories on 2025-03-24 and 2025-08-01, ... and the attack-vector ratings follow Danfoss's CVE records, which require user interaction.""
  This fire added CVE-2026-129713 to cves[] as a fourth row: a 2026 identifier, from Danfoss's 2026-11-20 advisory, rated "vector: zero-click" (the CNA record's vector has UI:N). The note, written for the three 2025 flaws, now contradicts that row. Fix: scope it, for example "The identifiers of the three flaws Claroty reported are 2025-dated ..., and their attack-vector ratings follow Danfoss's CVE records, which require user interaction."
  class: revision

### Verdict

NEEDS_FIXES (truth: 0, editorial: 4, advisory: 1)

Coverage: no missed angle found (whole-run checks 19 and 20 belong to shard s1)
Claims: 32 in scope, 32 with a verdict row (F3 1, F5 1, ok 30)

### Findings summary (machine-readable)

```yaml
- code: F5
  category: missing-citation
  class: uncited
  entry: 2026-12-28/mspbots-breach-attackers-used-the-automation-vendor-s
  claim_id: "f05c92dfb7"
  url_or_quote: '"Entra ID: new app credentials, consent grants or role assignments, and non-interactive or service-principal sign-ins by the MSPbots application ID doing anything new."'
  summary: 'The Detection line cites only SMTPedia, which asks to preserve Entra sign-in and audit logs and names none of these signs. They come from Guardz ("Sweep for new app credentials, consent grants, role assignments, inbox rules and transport rules from December 23 onward"; "Trail non-interactive and service principal sign-ins by application ID"). Fix: add ([Guardz, 2026-12-27](https://guardz.com/blog/mspbots-breach-microsoft-365/)) to this bullet.'
- code: F8
  category: needs-more-research
  class: actions
  entry: 2026-12-28/mspbots-breach-attackers-used-the-automation-vendor-s
  url_or_quote: 'actions[1]: "rotate the secrets it used and the IT Glue or Hudu passwords those keys could read, former integrations included."'
  summary: 'A Hudu customer whose MSPbots key had no password access would rotate nothing. The cited Hudu post says: "Rotate any credentials written directly in articles or company notes. An API key may be able to read these even without password access." Fix: "... the secrets it used, the IT Glue or Hudu passwords those keys could read, and any credentials typed into Hudu articles or company notes (readable without password access), former integrations included."'
- code: F8
  category: needs-more-research
  class: actions
  entry: 2026-12-28/mspbots-breach-attackers-used-the-automation-vendor-s
  url_or_quote: 'actions[2]: "Search Entra ID, Exchange and documentation-tool audit logs from 23 December for MSPbots application sign-ins, ..."'
  summary: 'The action says search but not keep, so logs can age out before or during the review. The cited SMTPedia says "Preserve audit logs, including Entra sign-in and audit logs, from 23 December onward before anything rotates them out", and Hudu says self-hosted customers should "Preserve your web server or reverse proxy access logs now". Fix: "Export and keep, then search, Entra ID, Exchange and documentation-tool audit logs from 23 December ..."'
- code: F9
  category: surface-contradiction
  class: revision
  entry: 2026-08-28/claroty-danfoss-ak-sm-800a-code-of-the-day-rce
  url_or_quote: 'sourcing_note: "The CVE identifiers are 2025-dated because Danfoss published its advisories on 2025-03-24 and 2025-08-01, ... and the attack-vector ratings follow Danfoss''s CVE records, which require user interaction."'
  summary: 'This fire added CVE-2026-129713 to cves[] as a fourth row: a 2026 identifier, from Danfoss''s 2026-11-20 advisory, rated "vector: zero-click" (the CNA record''s vector has UI:N). The note, written for the three 2025 flaws, now contradicts that row. Fix: scope it, for example "The identifiers of the three flaws Claroty reported are 2025-dated ..., and their attack-vector ratings follow Danfoss''s CVE records, which require user interaction."'
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-12-28/mspbots-breach-attackers-used-the-automation-vendor-s
  claim_id: "158b837634"
  url_or_quote: '"It saw MSPbots Entra applications used maliciously in other environments on 25 December"'
  summary: '(low confidence) SMTPedia dates the confirmation: "On 25 December Huntress confirmed malicious use of MSPbots Entra applications in other partner environments". The entry''s word order reads as if the use itself took place on 25 December. Fix: "On 25 December it confirmed malicious use of MSPbots Entra applications in other environments".'
```

## Retro

Scope file was compact and the passages pointed to the right pages; the Danfoss raw-page grep printed a 40 KB navigation blob, so a visible-text grep via --grep would have been cheaper.
Supersession of an unchanged field (sourcing_note) is outside the scope rows; listing sourcing_note for every updated entry whose cves[] changed would surface it directly.
