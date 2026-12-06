# Spawn brief: truth-TA (retrospective truth pass), quality audit 2026-12-06T1406Z-audit

Read `work/2026-12-06T1406Z-audit/truth-envelope.md` first: it is the full contract for this pass. You are `truth-TA`: stamp `work/2026-12-06T1406Z-audit/truth-TA.started_at` first, append a line per entry to `truth-TA.progress`, write `truth-TA.claims.yaml` and `truth-TA.yaml`, stamp `truth-TA.ended_at` last.

- **Run id:** `2026-12-06T1406Z-audit`. **Today:** 2026-12-06 (UTC). **Window:** 2026-11-29T14:07Z → 2026-12-06T14:06Z.
- **Claim ledger:** `work/2026-12-06T1406Z-audit/truth-TA.ledger.yaml` (9 entries).
- **Entries (verify each whole):**
  - `entries/2026-10-02/zammad-cve-2026-102489-102490-exploited-divd-breach.md`
  - `entries/2026-08-06/veeam-service-provider-console-veeam-one-ten-cves.md`
  - `entries/2026-10-02/cve-2026-76504-cisco-catalyst-sd-wan-manager-auth-bypass-kev.md`
  - `entries/2026-11-11/confluence-dc-cve-2026-90436-apache-axis-remote-api-rce.md`
  - `entries/2026-11-21/sap-netweaver-enterprise-portal-cve-2025-42884-kev.md`
  - `entries/2026-11-29/wp-rocket-cve-2026-125812-unauthenticated-php-file-write.md`
  - `entries/2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve.md`
  - `entries/2026-12-05/cve-2025-54253-adobe-experience-manager-forms-on-jee.md`
  - `entries/2026-12-05/cve-2026-80325-and-cve-2026-80326-ping-identity-pingidm.md`

## Pre-pass leads (`page-checks.txt`)

none for this batch

## Carry-forward leads (check only the named claim; record under `leads_carry`)

- 2026-11-28/cacti-1-2-31-4http2root-guest-session-rce-zero-day (outside the window, pre-pass `quote-literal`): the `evidence[]` quote attributed to Previdian Research beginning 'The requests contained time-based SQL injection payloads designed to test w…' is not a contiguous passage of https://blog.previdian.com/cacti-zero-day-what-we-know-so-far/ as read today. Is the quote verbatim on the page (revised since?) or spliced?
- 2026-11-20/vmware-vcenter-cve-2026-123890-auth-bypass-exploited-gtig (outside the window, pre-pass `field-tokens`): `actions[0]` names vCenter 9.0.2.0300 as a fixed build; no cited page carries the string. Is it on Broadcom's VMSA / fixed-release table as written?
- 2026-11-24/f5-big-ip-six-unauth-tmm-stack-overflows-engineering-hotfix (outside the window, pre-pass `field-tokens`): every `cves[].affected` names BIG-IP '21.1.0, 17.5.0 and 17.1.0'; no cited page carries '17.5.0' or '17.1.0'. What do F5's K-articles print for the affected versions (e.g. 17.5.x, 17.1.x)?

## Step 6a leads (fixes no verifier re-read; record under each entry's `leads_6a`)

Each block is one fire that ended without a confirmed CLEAN: its final verifier iteration's findings and the fix applied after that pass. Lines tagged `(run record)` name their entry in the text: decide those that concern your entries and ignore the rest.

## 2026-12-02T0355Z-intel (intel): NEEDS_FIXES at iteration 4, residual 2 (early exit or cap)
- your entries from this fire: 2026-11-29/wp-rocket-cve-2026-125812-unauthenticated-php-file-write
- other entries of this fire (not yours): 2026-12-02/datadog-entra-id-governance-access-package-escalation, 2026-12-02/hpe-central-on-premises-21-cves-hard-coded-ssh-credentials, 2026-12-02/microsoft-ai-assisted-linux-intrusions-isp-cyberstrikeai, 2026-12-02/pxecute-cve-2026-97631-edk2-pxe-icmp-overflow-secure-boot, 2026-12-02/unit42-pplhost-admin-to-ppl-bypass-edr-termination-lsass, 2026-10-28/deadtag-expired-tag-domains-coruna-darksword-iphone-kits, 2026-11-05/vaud-m365-device-code-phishing-campaign-romandie, 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce, 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws, 2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol
  - (run record) F3: (low confidence) WP Rocket Exposure clause stated the vendor range 3.15 through 3.24.1 under a Patchstack-only citation. | applied: The WP Rocket advisory citation was added to the clause.
  - (run record) F8: (low confidence) Java4Shell listed Desigo CC Advanced Reporting beside Siveillance with no fix and none of Siemens own lower-impact statement. | applied: One cited clause added to the 2026-12-02 section: the reporting engine is isolated via loopback and needs authenticated access, so only authenticated users who…
  - (run record) F11: (low confidence) PXECUTE Detection line was uncited and not marked as inferred. | applied: Prefixed "from the mechanism".
  - (run record) F11: (low confidence) PXECUTE sourcing_note said the writeups confirm the mechanism rather than judge reach, which is inaccurate. | applied: Clause dropped; the note keeps the score provenance and the unpatched-advisory fact.
  - (run record) F11: (low confidence) Java4Shell 2026-11-19 section cited Tenable for a distro status the live page no longer carries. | applied: The sentence now says Tenable's first version added it; the 2026-11-22 section already supersedes it.

## 2026-12-02T1611Z-intel (intel): NEEDS_FIXES at iteration 2, residual 2 (early exit or cap)
- your entries from this fire: 2026-10-02/zammad-cve-2026-102489-102490-exploited-divd-breach
- other entries of this fire (not yours): 2026-12-02/sophos-ctu-an-exposed-artex-operator-server-shows-about-100, 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root
  - 2026-10-02/zammad-cve-2026-102489-102490-exploited-divd-breach F11: The run added the realtime-session, bundled-Ruby and email-intake detail to the Exposure paragraph and then repeated it in the 2026-12-02 section, so the new material sits twice in the entry while the analysis stays 471… | applied: Declined: The Zammad Exposure paragraph must read as today's truth on its own after the supersession sweep, and the section carries only the delta. The main an…
  - runs/2026-12-02/2026-12-02T1611Z-intel F11: (low confidence) All seven advisories on the 7.3.1 release page read 'CVE ID: No known CVE' on their GitHub records (GHSA-825g-fp4p-9rf5, -58gc-x37j-xv3x, -c35r-vv88-685j, -ccjp-rj44-j9v2, -hwmj-jrcp-hw9q, -w3cx-rmmc-mv… | applied: Run-record wording changed to seven advisories, none with a CVE id, three of which matter here.

## 2026-12-02T2049Z-intel (intel): NEEDS_FIXES at iteration 3, residual 1 (early exit or cap)
- your entries from this fire: 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves
- other entries of this fire (not yours): 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce, 2026-11-25/unit42-agentic-ai-attackers-web-shell-footholds
  - 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves F3: The Bishop Fox post is about Service Provider Console only: a fresh read finds no mention of CVE-2026-64633 or Veeam ONE (0 occurrences) and it supports just the CVE-2026-58073 plus CVE-2026-58072 chain. The clause that… | applied: the takeaway sentence is split: CVE-2026-64633 on the Veeam ONE agent host is cited to Veeam KB4892, and the CVE-2026-58073 chain with CVE-2026-58072 stays on…
  - 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves F11: sourcing_note is reader-facing and should be two sentences of provenance; it now runs to five and carries composition rationale ('not carried as an exploited status on the CVE records', 'so Veeam's builds are used for v… | applied: sourcing_note cut to the provenance (Veeam's KB, the CERT-FR and NCSC-NL restatement, the single-source CCCS claim, the version and date discrepancy), 'sole as…
  - 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves F9: (low confidence) CVE-2026-58072 is recorded auth: post-auth (kb4893 vector PR:L), so it falls under this sentence, yet the sentence before it says CVE-2026-58073 chains with CVE-2026-58072 into unauthenticated code exec… | applied: 'The remaining post-authentication flaws', since CVE-2026-58072 is addressed in the sentence before
  - 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves F11: (low confidence) The record summary calls CVE-2026-64632 'an eleventh CVE', but the section it summarises says only 'lists seven CVEs, among them CVE-2026-64632' and never states that the entry previously carried ten or… | applied: the record summary says the Veeam ONE bulletin lists seven CVEs including CVE-2026-64632
