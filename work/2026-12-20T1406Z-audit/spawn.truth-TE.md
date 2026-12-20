# Spawn brief: truth-TE (retrospective truth pass), quality audit 2026-12-20T1406Z-audit

Read `work/2026-12-20T1406Z-audit/truth-envelope.md` first: it is the full contract for this pass. You are `truth-TE`: stamp `work/2026-12-20T1406Z-audit/truth-TE.started_at` first, append a line per entry to `truth-TE.progress`, write `truth-TE.claims.yaml` and `truth-TE.yaml`, stamp `truth-TE.ended_at` last.

- **Run id:** `2026-12-20T1406Z-audit`. **Today:** 2026-12-20 (UTC). **Window:** 2026-12-13T14:06Z → 2026-12-20T14:06Z.
- **Claim ledger:** `work/2026-12-20T1406Z-audit/truth-TE.ledger.yaml` (11 entries).
- **Entries (verify each whole):**
  - `entries/2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo.md`
  - `entries/2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline.md`
  - `entries/2026-11-10/sap-november-2026-cna-records-four-unauth-cvss-10-rows.md`
  - `entries/2026-11-14/red-hat-quay-signing-key-takeover-cve-2026-123710.md`
  - `entries/2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce.md`
  - `entries/2026-11-18/typo3-core-security-releases-2026-11-17-installer-chain.md`
  - `entries/2026-11-19/idunno-anticsrf-cve-2026-131914-exploited-no-patch-w3wp-rce.md`
  - `entries/2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws.md`
  - `entries/2026-11-22/monai-label-path-traversal-zero-day-found-by-cairn-ai-agents.md`
  - `entries/2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce.md`
  - `entries/2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve.md`

## Pre-pass leads (`page-checks.txt`)

- VMSA-2026-0011: `source-date` on https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/release-notes/vmware-cloud-foundation-9-1-2-0-release-notes/vcenter-9-1-2-0-release-notes.html (sources[] 2026-12-14, page JSON-LD datePublished 2026-12-17)
- VMSA-2026-0011: `source-date` on https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/release-notes/patch-releases-9-0-0-x/vsphere/vcenter/vcenter-9-0-2-0300-release-notes.html (sources[] 2026-12-14, page JSON-LD datePublished 2026-12-18). Decide which date the page itself shows as its release/publication date (the release notes usually print a release date).

## Step 6a leads (fixes no verifier re-read; record under each entry's `leads_6a`)

- nginx2root (2026-12-13 audit, F14 low confidence): applied 'says that for the mail proxy flaw success is hard to judge from application logs alone' from AhnLab https://asec.ahnlab.com/en/96989/ ('Since it is difficult to determine whether an attack was successful based on application logs alone, process traces and kernel logs must be collected…'). Check the scoping to the mail proxy flaw holds.
- SAP November 2026 (2026-12-17 fire, F5): the Defender takeaway's uncited Onapsis 'only complete fix' clause was removed after the last pass. Check the takeaway now reads complete and cited.

## The fires' open questions on your entries (decide each inside that entry's row: a defect is a finding, a holding call is a one-line `note:`)

- VMSA-2026-0011: the 'TCP 9080 and KB463535' clause is an earlier fire's text the 12-17 fire could not evidence (KB login wall). Find a cited or citable page that carries it; if none, it is F4/F3.
- SAP November 2026: the 12-17 fire kept the NetWeaver AS ABAP SAML2 bypass at `high` against repeated low-confidence priority advisories. Judge against the `critical` and `high` bars.
- Acronis (2026-12-04): the 2026-12-17 section gives build 1.9.3.1036 per Help Net Security; whether Acronis's HF5 notice carried that build is unsettled. Read Acronis's own notice and decide.
