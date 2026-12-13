# Spawn brief: truth-TE (retrospective truth pass), quality audit 2026-12-13T1406Z-audit

Read `work/2026-12-13T1406Z-audit/truth-envelope.md` first: it is the full contract for this pass. You are `truth-TE`: stamp `work/2026-12-13T1406Z-audit/truth-TE.started_at` first, append a line per entry to `truth-TE.progress`, write `truth-TE.claims.yaml` and `truth-TE.yaml`, stamp `truth-TE.ended_at` last.

- **Run id:** `2026-12-13T1406Z-audit`. **Today:** 2026-12-13 (UTC). **Window:** 2026-12-06T14:06Z → 2026-12-13T14:06Z.
- **Claim ledger:** `work/2026-12-13T1406Z-audit/truth-TE.ledger.yaml` (8 entries).
- **Entries (verify each whole):**
  - `entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md`
  - `entries/2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw.md`
  - `entries/2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693.md`
  - `entries/2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol.md`
  - `entries/2026-12-02/shibboleth-sp-opensaml-c-critical-forged-session-flaw-in-the.md`
  - `entries/2026-12-02/jetbrains-teamcity-on-premises-cve-2026-136858.md`
  - `entries/2026-12-12/cve-2026-21606-and-cve-2026-21607-jira-software-data-center.md`
  - `entries/2026-12-12/cve-2026-137827-apache-httpd-mod-http2-host-name-lookup-race.md`

## Pre-pass leads (`page-checks.txt`)

none for this batch

## Step 6a leads (fixes no verifier re-read; record under each entry's `leads_6a`)

- 2026-12-11T0355Z-intel, cve-2026-105519-microsoft-iis F3: Tenable's FAQ (https://www.tenable.com/blog/cve-2026-105519-frequently-asked-questions-about-microsoft-iis-zero-day-vulnerability-patched) marks only the Windows Server 2025 and Windows 11 hotpatch packages as no-restart. Applied: the immediate_action's no-restart statement narrowed to those packages. Does it hold against Tenable and Microsoft's current update table?
- 2026-12-12T0356Z-intel (run record), the NemesIIS list in the run-record notes now names Previdian's IIS2Bleed honeypot counts and public PoC as one item so six items match 'six findings'. Check only that the NemesIIS entry's 2026-12-12 section supports each listed item (the run record is not your scope otherwise).

## The fires' open questions on your entries (decide each inside that entry's row: a defect is a finding, a holding call is a one-line note in `defect: null` / `note:`)

- IIS CVE-2026-105519 is `critical` on Microsoft's exploitation statement plus KEV and Tenable: confirm. The Visual Studio fixed builds are deliberately absent (the cached MSRC extract drops the Security Updates table): is any affected/fixed statement in the entry wrong because of that?
- Exchange OWA: confirm the reader-facing update section (revised EOMT instruction) and the CISA feed source it cites. Priority stays `high` by operator decision.
