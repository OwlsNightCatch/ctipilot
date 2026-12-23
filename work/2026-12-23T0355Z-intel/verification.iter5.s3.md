**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-23T05:15:38Z · ended_at=2026-12-23T05:20:16Z · duration_seconds=278

## Verification report: 2026-12-23T0355Z-intel (iter5.s3, role post-fix)

### Deltas

- 8 (Ivanti retention for sign-in logs only): confirmed fixed. actions[0] now reads 'export Entra sign-in logs (kept 7 days on the Free tier, 30 on P1 or P2) and audit logs now', matching Microsoft's step 3; nothing new introduced.
- 11 (Danfoss reset/persistence hedge, declined): decline holds. The 2026-11-14 section states that malicious firmware surviving a factory reset is feasible; the hedge was optional.

### F8 Needs more research

#1 · 2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer · "**Defender takeaway:** treat every secret held in Ivanti's cloud ITSM as compromised ... rotate it, disable sign-in for affected service principals and export their logs ... review activity from at least 2026-12-17 ...; on-premises ITSM customers suspend Anonymous User"
  Ivanti's own containment instruction of 22 December is missing from the whole entry. The Hacker News (a cited source) quotes it: 'Inbound traffic to your network that appears to be from ITSM, particularly service principal traffic, should be considered malicious and should be prohibited.' CCB (also cited) says: 'Treat traffic appearing to originate from ITSM or its service principals as potentially malicious until verified.' Rotating secrets and disabling affected service principals do not cover it (directory bind and other inbound integrations). Fix: add one clause to the Defender takeaway, e.g. 'and block inbound traffic that appears to come from ITSM, service-principal traffic above all, as Ivanti advises ([The Hacker News, 2026-12-22])'.
  class: scope

### F11 Editorial / less-is-more flags

#2 · 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november · claim 91679c1a19 · "record 2026-12-23T04:28:25Z: 'AltaLink 82xx and 81xx, EC81xx and VersaLink now point to release 123.PPP.006.34400'; Defender takeaway: 'EC81xx and VersaLink now'"
  Low severity. XRX26-016 v8 gives release 123.PPP.006.34400 to 'VersaLink C/B415, C/B625, C/B620' only, and lists VersaLink B400, C400, C500, C600, C8000, C9000 and C/B70xx/71xx as not impacted. The section and entry summary name the models; the record summary and takeaway say plain 'VersaLink'. Write 'VersaLink C/B415, C/B625 and C/B620' in both.
  class: scope

### Verdict

NEEDS_FIXES (truth: 0, editorial: 1, advisory: 1)

Coverage: no missed angle found (whole-run checks belong to shard s1)
Claims: 32 in scope, 32 with a verdict row (ok 32)

### Findings summary (machine-readable)

```yaml
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer
  url_or_quote: "**Defender takeaway:** treat every secret held in Ivanti's cloud ITSM as compromised ... rotate it, disable sign-in for affected service principals and export their logs ... review activity from at least 2026-12-17 ...; on-premises ITSM customers suspend Anonymous User"
  summary: "Ivanti's own containment instruction of 22 December is missing from the whole entry. The Hacker News (a cited source) quotes it: 'Inbound traffic to your network that appears to be from ITSM, particularly service principal traffic, should be considered malicious and should be prohibited.' CCB (also cited) says: 'Treat traffic appearing to originate from ITSM or its service principals as potentially malicious until verified.' Rotating secrets and disabling affected service principals do not cover it (directory bind and other inbound integrations). Fix: add one clause to the Defender takeaway, e.g. 'and block inbound traffic that appears to come from ITSM, service-principal traffic above all, as Ivanti advises ([The Hacker News, 2026-12-22])'."
- code: F11
  category: editorial-advisory
  class: scope
  entry: 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november
  claim_id: "91679c1a19"
  url_or_quote: "record 2026-12-23T04:28:25Z: 'AltaLink 82xx and 81xx, EC81xx and VersaLink now point to release 123.PPP.006.34400'; Defender takeaway: 'EC81xx and VersaLink now'"
  summary: "Low severity. XRX26-016 v8 gives release 123.PPP.006.34400 to 'VersaLink C/B415, C/B625, C/B620' only, and lists VersaLink B400, C400, C500, C600, C8000, C9000 and C/B70xx/71xx as not impacted. The section and entry summary name the models; the record summary and takeaway say plain 'VersaLink'. Write 'VersaLink C/B415, C/B625 and C/B620' in both."
```

## Retro

Most cost: the four entry review views (about 105k characters); the folded history was not needed for this scope.
Scope passages for the Xerox record and sourcing claims pointed at superseded v6/v7 copies; the pages block settled it. No change needed.
