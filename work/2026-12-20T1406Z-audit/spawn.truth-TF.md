# Spawn brief: truth-TF (retrospective truth pass), quality audit 2026-12-20T1406Z-audit

Read `work/2026-12-20T1406Z-audit/truth-envelope.md` first: it is the full contract for this pass. You are `truth-TF`: stamp `work/2026-12-20T1406Z-audit/truth-TF.started_at` first, append a line per entry to `truth-TF.progress`, write `truth-TF.claims.yaml` and `truth-TF.yaml`, stamp `truth-TF.ended_at` last.

- **Run id:** `2026-12-20T1406Z-audit`. **Today:** 2026-12-20 (UTC). **Window:** 2026-12-13T14:06Z → 2026-12-20T14:06Z.
- **Claim ledger:** `work/2026-12-20T1406Z-audit/truth-TF.ledger.yaml` (24 entries).
- **Entries (verify each whole):**
  - `entries/2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities.md`
  - `entries/2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve.md`
  - `entries/2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw.md`
  - `entries/2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution.md`
  - `entries/2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path.md`
  - `entries/2026-12-12/cve-2026-140097-vite-dev-server-request-injection-reads.md`
  - `entries/2026-12-12/cve-2026-141170-magnolia-cms-unauthenticated-template.md`
  - `entries/2026-12-12/cve-2026-21606-and-cve-2026-21607-jira-software-data-center.md`
  - `entries/2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical.md`
  - `entries/2026-12-13/cve-2026-126124-ivanti-it-service-management-unauthenticated.md`
  - `entries/2026-12-16/cve-2026-142119-onlyoffice-workspace-on-mono-unauthenticated.md`
  - `entries/2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912.md`
  - `entries/2026-12-16/oracle-december-2026-critical-security-patch-update-27-cves.md`
  - `entries/2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical.md`
  - `entries/2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure.md`
  - `entries/2026-12-17/cisco-asa-and-ftd-cve-2026-131524-vpn-web-server-heap.md`
  - `entries/2026-12-17/cve-2026-151754-barracuda-email-security-gateway.md`
  - `entries/2026-12-17/drupal-core-sa-core-2026-020-cve-2026-154269-json-api-access.md`
  - `entries/2026-12-18/cve-2026-133146-ping-identity-pingam-a-registered-username.md`
  - `entries/2026-12-18/cve-2026-149344-regular-labs-library-for-joomla-3.md`
  - `entries/2026-12-18/cve-2026-152654-sonicwall-sma-1000-management-api.md`
  - `entries/2026-12-18/cve-2026-86934-claris-filemaker-server-web-publishing-engine.md`
  - `entries/2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering.md`
  - `entries/2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure.md`

## Pre-pass leads (`page-checks.txt`)

- DrayTek Vigor: `quote-literal` on the yikesoftware quote "A crafted DNS response sent to the device's WAN interface corrupts the stack and allows an…" against https://github.com/yikesoftware/draytek_drayos_dns_cname_stack_overflow
- DrayTek Vigor: `field-tokens`: cves[0].affected states versions 3.9.3 and 4.3.5.1 that no cited page carries.

## Step 6a leads (fixes no verifier re-read; record under each entry's `leads_6a`)

- Ivanti ITSM (2026-12-13 audit, F3): the summary put the capture on 2026-12-09; Previdian's post is dated 9 December and says 'has captured' with no capture date. Applied: summary 'Previdian reported on 2026-12-09 that its honeypot had caught', headline 'an exploit attempt was reported a day later'. Check both against the cited pages.

## The fires' open questions on your entries (decide each inside that entry's row: a defect is a finding, a holding call is a one-line `note:`)

- Trellix HX Console (2026-12-16) filed `high` although NCSC-NL says reliable sources report exploitation and no default mitigation exists: judge against the `critical` bar (is the console management infrastructure reachable unauthenticated?).
- TeamViewer (2026-12-10): a 2026-12-16 record summary lacks the section's Conditional Access clause (advisory).
- PAN-OS CVE-2026-0342: the `mitigation-only` status was dropped on re-read advisory text (fixed builds on every supported branch). Confirm against Palo Alto's advisory.
- Drupal core SA-CORE-2026-020 stays `high`; Oracle December CPU stays single-source: judge each.
- PingAM CVE-2026-133146 filed `critical` (KEV-listed, unauthenticated, no default mitigation, no fixed build readable). Judge against the bar and confirm what Ping Identity's advisory says about a fix.
- Regular Labs Library for Joomla and Claris FileMaker filed `notable` on a single reporter's logs and on ENISA's exploited-in-the-wild line with no stated basis: is the exploitation claim attributed to its owner and is the rating honest?
- PingAM and FileMaker cite the KEV feed JSON for their quotes while Barracuda and Drupal cite CISA's alert page: report whether each citation carries the quoted text (either convention is acceptable if it does).
- Mitel MiCollab/MiVB: two revision-bound clauses ('no longer names the hardening script') settled from an earlier verifier's rows: read Mitel's current advisory and decide.
- Samba (2026-12-20): `high` with no stated exploitation (anonymous credential theft demonstrated on default configurations; pre-authentication LDAP overflow, no workaround): judge `high` against the bar. Four of the release's 15 CVEs (142145, 142146, 154252, 154254) are counted but not detailed: is the count clause right? Iteration-5 fixes (credential-reset bounds, an LDAP-crash Detection clause) were read only by a fix-check.
- Keycloak (2026-12-19): CVE-2026-114461 `auth` moved pre-auth → post-auth from the CNA record (PR:L), which the entry does not cite. Is the `auth` value carried by a cited page?
