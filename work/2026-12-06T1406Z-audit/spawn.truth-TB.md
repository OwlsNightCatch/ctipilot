# Spawn brief: truth-TB (retrospective truth pass), quality audit 2026-12-06T1406Z-audit

Read `work/2026-12-06T1406Z-audit/truth-envelope.md` first: it is the full contract for this pass. You are `truth-TB`: stamp `work/2026-12-06T1406Z-audit/truth-TB.started_at` first, append a line per entry to `truth-TB.progress`, write `truth-TB.claims.yaml` and `truth-TB.yaml`, stamp `truth-TB.ended_at` last.

- **Run id:** `2026-12-06T1406Z-audit`. **Today:** 2026-12-06 (UTC). **Window:** 2026-11-29T14:07Z → 2026-12-06T14:06Z.
- **Claim ledger:** `work/2026-12-06T1406Z-audit/truth-TB.ledger.yaml` (7 entries).
- **Entries (verify each whole):**
  - `entries/2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws.md`
  - `entries/2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce.md`
  - `entries/2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root.md`
  - `entries/2026-12-02/shibboleth-sp-opensaml-c-critical-forged-session-flaw-in-the.md`
  - `entries/2026-12-02/jetbrains-teamcity-on-premises-cve-2026-136858.md`
  - `entries/2026-12-02/pxecute-cve-2026-97631-edk2-pxe-icmp-overflow-secure-boot.md`
  - `entries/2026-12-02/hpe-central-on-premises-21-cves-hard-coded-ssh-credentials.md`

## Pre-pass leads (`page-checks.txt`)

none for this batch

## Carry-forward leads (check only the named claim; record under `leads_carry`)

- 2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo (outside the window, pre-pass `field-tokens`): `cves[0].fixed` states '9.3.19', which no cited page carries. Which product and page is it from, and is it right?
- 2026-11-26/juniper-session-smart-cve-2026-103406-unauth-root-rce (outside the window, carried watch item): the summary, the sourcing_note and the 2026-11-27 section say Juniper's bulletin could not be read. Read Juniper's bulletin for CVE-2026-103406 today (extract, or WebFetch with the template). If it reads, does it change anything the entry states (affected and fixed releases, exploitation status, CVSS)?

## Step 6a leads (fixes no verifier re-read; record under each entry's `leads_6a`)

Each block is one fire that ended without a confirmed CLEAN: its final verifier iteration's findings and the fix applied after that pass. Lines tagged `(run record)` name their entry in the text: decide those that concern your entries and ignore the rest.

## 2026-12-02T0355Z-intel (intel): NEEDS_FIXES at iteration 4, residual 2 (early exit or cap)
- your entries from this fire: 2026-12-02/hpe-central-on-premises-21-cves-hard-coded-ssh-credentials, 2026-12-02/pxecute-cve-2026-97631-edk2-pxe-icmp-overflow-secure-boot, 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce, 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws
- other entries of this fire (not yours): 2026-12-02/datadog-entra-id-governance-access-package-escalation, 2026-12-02/microsoft-ai-assisted-linux-intrusions-isp-cyberstrikeai, 2026-12-02/unit42-pplhost-admin-to-ppl-bypass-edr-termination-lsass, 2026-10-28/deadtag-expired-tag-domains-coruna-darksword-iphone-kits, 2026-11-05/vaud-m365-device-code-phishing-campaign-romandie, 2026-11-29/wp-rocket-cve-2026-125812-unauthenticated-php-file-write, 2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol
  - (run record) F3: (low confidence) WP Rocket Exposure clause stated the vendor range 3.15 through 3.24.1 under a Patchstack-only citation. | applied: The WP Rocket advisory citation was added to the clause.
  - (run record) F8: (low confidence) Java4Shell listed Desigo CC Advanced Reporting beside Siveillance with no fix and none of Siemens own lower-impact statement. | applied: One cited clause added to the 2026-12-02 section: the reporting engine is isolated via loopback and needs authenticated access, so only authenticated users who…
  - (run record) F11: (low confidence) PXECUTE Detection line was uncited and not marked as inferred. | applied: Prefixed "from the mechanism".
  - (run record) F11: (low confidence) PXECUTE sourcing_note said the writeups confirm the mechanism rather than judge reach, which is inaccurate. | applied: Clause dropped; the note keeps the score provenance and the unpatched-advisory fact.
  - (run record) F11: (low confidence) Java4Shell 2026-11-19 section cited Tenable for a distro status the live page no longer carries. | applied: The sentence now says Tenable's first version added it; the 2026-11-22 section already supersedes it.

## 2026-12-02T1135Z-intel (intel): NEEDS_FIXES at iteration 2, residual 1 (early exit or cap)
- your entries from this fire: 2026-12-02/shibboleth-sp-opensaml-c-critical-forged-session-flaw-in-the
- other entries of this fire (not yours): 2026-12-02/pcloud-pass-intrusion-attackers-gained-access-to-an-encrypte, 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection, 2026-11-24/babidighost-jailbroken-ai-agent-belgium-france-switzerland, 2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland
  - 2026-12-02/shibboleth-sp-opensaml-c-critical-forged-session-flaw-in-the F4: (low confidence) Uncited premise that forged messages need no IdP authentication. The advisory says only that the attacker is unauthenticated and that forged messages can "appear to come from any trusted Identity Provid… | applied: Shibboleth: the sentence about sessions with no matching authentication event at the Identity Provider is removed from Detection.
  - 2026-12-02/shibboleth-sp-opensaml-c-critical-forged-session-flaw-in-the F4: (low confidence) Cited to the FAQ, which gives the endpoint paths but no such hunt. For the SOAP paths the discriminator does not follow: the FAQ's own IdP section lists SOAP among the bindings an IdP uses to send logou… | applied: Shibboleth: the hunt now names only the ECP endpoint path, since SOAP endpoints also carry normal Identity Provider logout traffic.

## 2026-12-02T1611Z-intel (intel): NEEDS_FIXES at iteration 2, residual 2 (early exit or cap)
- your entries from this fire: 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root
- other entries of this fire (not yours): 2026-12-02/sophos-ctu-an-exposed-artex-operator-server-shows-about-100, 2026-10-02/zammad-cve-2026-102489-102490-exploited-divd-breach
  - 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root F3: Read fresh on 2026-12-02, the Red Hat CVE page carries public_date 2026-11-19T14:22:44Z (the Security Data API for the same CVE, relabelled to 2026-11-19 in this run, agrees) and a later 2026-12-02T15:43:17Z timestamp;… | applied: Red Hat CVE page relabelled to its public_date 2026-11-19 in sources[] and every citation (Exposure, takeaway, mitigation sentence), confirmed in the cached pa…
  - runs/2026-12-02/2026-12-02T1611Z-intel F11: (low confidence) All seven advisories on the 7.3.1 release page read 'CVE ID: No known CVE' on their GitHub records (GHSA-825g-fp4p-9rf5, -58gc-x37j-xv3x, -c35r-vv88-685j, -ccjp-rj44-j9v2, -hwmj-jrcp-hw9q, -w3cx-rmmc-mv… | applied: Run-record wording changed to seven advisories, none with a CVE id, three of which matter here.

## 2026-12-02T1823Z-intel (intel): NEEDS_FIXES at iteration 5, residual 2 (early exit or cap)
- your entries from this fire: 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws
- other entries of this fire (not yours): 2026-12-02/vbulletin2shell-cve-2026-137330-unauthenticated-one-request, 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws, 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection


## 2026-12-02T2049Z-intel (intel): NEEDS_FIXES at iteration 3, residual 1 (early exit or cap)
- your entries from this fire: 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce
- other entries of this fire (not yours): 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves, 2026-11-25/unit42-agentic-ai-attackers-web-shell-footholds
  - 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce F11: The newest section copies the page's own date format '2026-DEC-02' while every other date in the entry is ISO (2026-12-02, 2026-11-30). Cisco's revision table prints '2026-DEC-02' and the date is correct, so this is sty… | no fix applied

## 2026-12-02T2329Z-intel (intel): NEEDS_FIXES at iteration 2, residual 1 (early exit or cap)
- your entries from this fire: 2026-12-02/jetbrains-teamcity-on-premises-cve-2026-136858
- other entries of this fire (not yours): none
  - 2026-12-02/jetbrains-teamcity-on-premises-cve-2026-136858 F8: (recurs from iteration 1 finding 4, remediation partial) The CNA's per-CVE score was read this iteration and exists: ENISA EUVD record EUVD-2026-141890 (https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-1418… | applied: Re-read the EUVD record (assigner JetBrains, baseScore 9.1, vector CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:N, published 2026-12-02): added it to sources[] a…

## 2026-12-03T0356Z-intel (intel): NEEDS_FIXES at iteration 2, residual 1 (early exit, the fix-check's own findings)
- your entries from this fire: 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root, 2026-12-02/jetbrains-teamcity-on-premises-cve-2026-136858
- other entries of this fire (not yours): 2026-11-27/softwareok-q-dir-desktopok-tampered-installers-python-rat
  - runs/2026-12-03/2026-12-03T0356Z-intel F4: The run record's note says the SoftwareOK update moves the entry to Admiralty B1, but the entry on disk now carries classification reliability B, credibility 2 (the iteration 1 fix set credibility 1 back to 2, so B2). T… | applied: run-record note carried a stale Admiralty code; the code is dropped from the note.
