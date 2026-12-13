# Spawn brief: G1 (vulnerabilities & exploitation), quality audit 2026-12-13T1406Z-audit

Read `work/2026-12-13T1406Z-audit/resweep-envelope.md` first (shared audit contract), then your definition's S1 domain mission.

- **Name:** `G1`. **Domain:** KEV additions, national-CERT advisories, vendor PSIRTs, exploitation reporting (S1 mission). **Slice:** `work/2026-12-13T1406Z-audit/slice.S1.md` (it closes with the window's 9.0+ EUVD records and exploited listings, and the revision watch: 0 changed advisories, 4 unreadable).
- **Window:** `window_hours: 170` (2026-12-06T14:06Z → 2026-12-13T14:06Z). Today 2026-12-13.

## Audit duties this week

1. **KEV window** (`work/2026-12-13T1406Z-audit/kev-window.txt`, already computed: do not re-run): 12 additions, 10 covered. Two were dropped as borderline by the 2026-12-10 fire: F5 AI Guardrails and Red Team CVE-2026-144435 (SSRF, "niche, non-default administration configuration", reopen on a deployment count or impact report) and WhatsApp CVE-2026-23871 (device IP disclosure, reopen if tied to a spyware operator or officials' devices). Re-judge each on today's facts (F5's own K-article, one search for exploitation reporting).
2. **Re-judge the week's vulnerability drops** on today's facts, one read or search each, each against its stated reopen condition (the run records' `borderline-drop:` lines): Craft CMS CVE-2026-149920, Ivanti ITSM/vTM CVE-2026-126124 and CVE-2026-141275 (honeypot hits reported), WatchGuard CVE-2026-93887 and CVE-2026-129093, Webmin CVE-2026-149213, PaperCut CVE-2026-94182, Fortinet FortiMail CVE-2026-142384, Microsoft December Patch Tuesday (the non-exploited remainder), Entra Connect CVE-2026-20961, AD FS CVE-2026-96222, Adobe ColdFusion APSB26-192, Exim, Samba, Unbound, SolarWinds Web Help Desk, VirtueMart. Return any that now clear PD-11 (an exploitation report, a public PoC on exposed edge) as items, the rest as `borderline: true` with one line.
3. **Exploited or imminently exploitable flaws the fires never saw**: sweep the EUVD exploited listings in the slice, CERT-EU, NCSC.ch hub, BSI, CERT-FR alerts and the vendor PSIRTs across the whole window by date.
