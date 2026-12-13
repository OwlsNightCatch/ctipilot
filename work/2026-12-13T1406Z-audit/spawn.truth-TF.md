# Spawn brief: truth-TF (retrospective truth pass), quality audit 2026-12-13T1406Z-audit

Read `work/2026-12-13T1406Z-audit/truth-envelope.md` first: it is the full contract for this pass. You are `truth-TF`: stamp `work/2026-12-13T1406Z-audit/truth-TF.started_at` first, append a line per entry to `truth-TF.progress`, write `truth-TF.claims.yaml` and `truth-TF.yaml`, stamp `truth-TF.ended_at` last.

- **Run id:** `2026-12-13T1406Z-audit`. **Today:** 2026-12-13 (UTC). **Window:** 2026-12-06T14:06Z → 2026-12-13T14:06Z.
- **Claim ledger:** `work/2026-12-13T1406Z-audit/truth-TF.ledger.yaml` (13 entries).
- **Entries (verify each whole):**
  - `entries/2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer.md`
  - `entries/2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path.md`
  - `entries/2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw.md`
  - `entries/2026-12-10/cve-2026-131530-cisco-secure-email-gateway-unauthenticated.md`
  - `entries/2026-12-10/cve-2026-145717-f5-big-ip-apm-unauthenticated-code-execution.md`
  - `entries/2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical.md`
  - `entries/2026-11-25/greynoise-gt13-check-point-management-servers.md`
  - `entries/2026-11-22/synology-dsm-oauth-api-cve-2026-120382-unauth-file-write.md`
  - `entries/2026-09-11/apereo-cas-embargoed-rce-7-3-8-3-patch-now.md`
  - `entries/2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities.md`
  - `entries/2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution.md`
  - `entries/2026-12-12/cve-2026-141170-magnolia-cms-unauthenticated-template.md`
  - `entries/2026-12-07/extendthemes-plugin-vendor-feeds-poisoned-kubio-and-seven.md`

## Pre-pass leads (`page-checks.txt`)

none for this batch

## Step 6a leads (fixes no verifier re-read; record under each entry's `leads_6a`)

- 2026-12-12T0356Z-intel, cve-2026-141170-magnolia-cms F4 (low confidence): no cited page names a sector; applied: `sectors` set to technology. Does it hold?
- 2026-12-12T0356Z-intel, netscaler-adc-and-gateway-bulletin-ctx697390 F8 (low confidence), NOT applied (declined at the cap): NCSC.ch post 13354 states 'Temporary: Citrix lists no workaround. Limiting the management interfaces (NSIP, SNIP…' and the entry lacks that interim measure. Decide it as a residual.
- 2026-12-12T0356Z-intel (run record) F14: the run-record NetScaler rationale now says three of the four critical flaws are scored network-reachable with no privileges when their configuration is present. Check it against the CTX697390 per-CVE table (https://support.citrix.com/external/article/CTX697390), which scores CVE-2026-141110 as CVSS:4.0/AV:A with an SVM-management pre-condition.

## The fires' open questions on your entries (decide each inside that entry's row: a defect is a finding, a holding call is a one-line note in `defect: null` / `note:`)

- Apereo CAS is `critical` under v4.95 although CrowdStrike calls the September flaw only the likely entry point: is the bar met on the cited facts (in-window, exploited, unauthenticated, identity infrastructure)?
- PAN-OS CVE-2026-0342 `critical` on the vendor's 'exploit attempts' (maturity Attacked), status kept `exploited`: does the body carry the vendor's own term? The 2026-12-11 record became a type `update` (PSIRT clarification and KEV listing postdate the entry): correct type?
- Synology DSM `high` rests on one owner's account relayed by Tom's Hardware: is `exploited` supported with the hedge stated?
- TeamViewer kept `notable`; FortiWeb CVE-2026-142383 `high` with exploitation unconfirmed (Fortinet's field says No, NCSC.ch says exploited according to Fortinet): re-judge both.
- NetScaler CTX697390 is `high` on exposure alone (no exploitation, no PoC, not in KEV): does it meet the `high` bar? Magnolia stays `notable` although EUVD marks it exploited: re-judge.
- ExtendThemes moved from notable to `high` on active compromise, 80,000+ installs and a still-serving feed; constituency exposure rests on WordPress being common: re-judge.
