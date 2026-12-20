# Spawn brief: truth-TD (retrospective truth pass), quality audit 2026-12-20T1406Z-audit

Read `work/2026-12-20T1406Z-audit/truth-envelope.md` first: it is the full contract for this pass. You are `truth-TD`: stamp `work/2026-12-20T1406Z-audit/truth-TD.started_at` first, append a line per entry to `truth-TD.progress`, write `truth-TD.claims.yaml` and `truth-TD.yaml`, stamp `truth-TD.ended_at` last.

- **Run id:** `2026-12-20T1406Z-audit`. **Today:** 2026-12-20 (UTC). **Window:** 2026-12-13T14:06Z → 2026-12-20T14:06Z.
- **Claim ledger:** `work/2026-12-20T1406Z-audit/truth-TD.ledger.yaml` (15 entries).
- **Entries (verify each whole):**
  - `entries/2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix.md`
  - `entries/2026-05-17/cve-2026-41225-f5-big-ip-big-iq-icontrol-rest-manager-role-a.md`
  - `entries/2026-08-06/veeam-service-provider-console-veeam-one-ten-cves.md`
  - `entries/2026-08-08/cve-2026-65400-macos-screen-sharing-auth-state-bypass.md`
  - `entries/2026-08-20/cve-2026-73570-zimbra-snmp-command-injection-exploited.md`
  - `entries/2026-09-01/jfrog-artifactory-cve-2026-82329-default-config-admin-bypass.md`
  - `entries/2026-09-07/cve-2026-86206-86207-86218-n-able-n-central-third-chain.md`
  - `entries/2026-09-08/stylesmuggler-cve-2026-75650-magento-adobe-commerce-rce.md`
  - `entries/2026-09-24/wordpress-cve-2026-87902-page-template-traversal-rce.md`
  - `entries/2026-08-16/cve-2026-71362-adobe-commerce-customer-account-takeover.md`
  - `entries/2026-07-09/cve-2026-56291-balbooa-forms-joomla-unauth-file-upload-rce.md`
  - `entries/2026-07-13/rejetto-hfs-session-forgery-prng-rce-cve-2026-61500.md`
  - `entries/2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november.md`
  - `entries/2026-11-25/greynoise-gt13-check-point-management-servers.md`
  - `entries/2026-11-11/vates-xen-orchestra-vsa-2026-062-auth-bypass-exploited.md`

## Pre-pass leads (`page-checks.txt`)

none for this batch

## Step 6a leads (fixes no verifier re-read; record under each entry's `leads_6a`)

- JFrog (2026-12-13 audit, F3, fix applied after its last pass): `immediate_action` dated exploitation to 1 September; SecurityWeek (2026-09-01) says only 'WatchTowr reported on Tuesday that it has already seen in-the-wild exploitation'. Applied: 'watchTowr reported on 1 September that its Attacker Eye honeypot network had recorded real-world exploitation'. Check the date and wording hold against the cited pages.
- Zimbra SNMP (2026-12-13 audit, F11): em dash in the Detection line replaced by a semicolon. Check the line now.

## The fires' open questions on your entries (decide each inside that entry's row: a defect is a finding, a holding call is a one-line `note:`)

- Cisco Secure FMC: the `[Cisco PSIRT, 2026-09-16]` citation label while the page prints First Published 2026-03-04: is the label the page's publication date, a dated revision the page shows, or wrong?
- F5 BIG-IP iControl REST (2026-05-17): the 2026-10-21 record summary says 16.1 is past end of technical support (append-only history; only report whether the current main text and fields are right).
- Over their bound: macOS Screen Sharing 673/550, Cisco FMC 645/550, StyleSmuggler 1,361/1,100 (note only).
