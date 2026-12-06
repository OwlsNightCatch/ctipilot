# Spawn brief: truth-TD (retrospective truth pass), quality audit 2026-12-06T1406Z-audit

Read `work/2026-12-06T1406Z-audit/truth-envelope.md` first: it is the full contract for this pass. You are `truth-TD`: stamp `work/2026-12-06T1406Z-audit/truth-TD.started_at` first, append a line per entry to `truth-TD.progress`, write `truth-TD.claims.yaml` and `truth-TD.yaml`, stamp `truth-TD.ended_at` last.

- **Run id:** `2026-12-06T1406Z-audit`. **Today:** 2026-12-06 (UTC). **Window:** 2026-11-29T14:07Z → 2026-12-06T14:06Z.
- **Claim ledger:** `work/2026-12-06T1406Z-audit/truth-TD.ledger.yaml` (10 entries).
- **Entries (verify each whole):**
  - `entries/2026-11-24/babidighost-jailbroken-ai-agent-belgium-france-switzerland.md`
  - `entries/2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland.md`
  - `entries/2026-11-25/unit42-agentic-ai-attackers-web-shell-footholds.md`
  - `entries/2026-12-02/microsoft-ai-assisted-linux-intrusions-isp-cyberstrikeai.md`
  - `entries/2026-12-02/sophos-ctu-an-exposed-artex-operator-server-shows-about-100.md`
  - `entries/2026-11-05/vaud-m365-device-code-phishing-campaign-romandie.md`
  - `entries/2026-11-28/hunt-io-open-directories-swiss-tax-office-ntds-ifm.md`
  - `entries/2026-10-28/deadtag-expired-tag-domains-coruna-darksword-iphone-kits.md`
  - `entries/2026-12-02/xen-orchestra-appliance-unauthenticated-api-updater.md`
  - `entries/2026-12-02/vbulletin2shell-cve-2026-137330-unauthenticated-one-request.md`

## Pre-pass leads (`page-checks.txt`)

none for this batch

## Carry-forward leads (check only the named claim; record under `leads_carry`)

- 2026-11-28/sap-github-environment-intrusion-project-granite (outside the window, pre-pass `quote-literal`): the `evidence[]` quote attributed to tagesschau.de (dpa) beginning 'innerhalb unserer Plattform für Entwicklerproduktivität und …' is not a contiguous passage of https://www.tagesschau.de/wirtschaft/unternehmen/sap-hacker-angriff-100.html as read today. Verbatim, revised, or spliced?

## Step 6a leads (fixes no verifier re-read; record under each entry's `leads_6a`)

Each block is one fire that ended without a confirmed CLEAN: its final verifier iteration's findings and the fix applied after that pass. Lines tagged `(run record)` name their entry in the text: decide those that concern your entries and ignore the rest.

## 2026-11-30T0355Z-intel (intel): NEEDS_FIXES at iteration 2, residual 2 (early exit or cap)
- your entries from this fire: 2026-11-28/hunt-io-open-directories-swiss-tax-office-ntds-ifm
- other entries of this fire (not yours): 2026-11-30/tpg-geneva-webshop-data-leak-phishing-wave
  - (run record) F3: TPG body cited the 2026-11-24 start date of the phishing wave to watson.ch, which does not carry it (low confidence). | applied: date cited to Libnanews, which carries it; watson cited for the visual-identity clause only
  - (run record) F3: Hunt.io Exposure line lost its Hunt.io citation after the rewrite and carried only a CloudSEK citation for the Java JAR clause (low confidence). | applied: Hunt.io citation added after the first clause
  - (run record) F11: Hunt.io record summary said the Defender, Veeam and AzCopy tooling is added while the Update section no longer states it. | applied: summary amended to the overlap, the attribution and the Swiss-victim caveat, as the section states
  - (run record) F11: Hunt.io sourcing_note ran five sentences and ended with a composition rationale. | applied: cut to two sentences of provenance
  - (run record) F11: "Victim roster" overstated a chart image; the Update and the takeaway disagreed on whether the Swiss victim rests on one or two vendors (low confidence). | applied: roster wording removed and the takeaway aligned to Hunt.io's recovered files
  - (run record) F11: TPG evidence quote 4 (the 2026-11-26 "no intrusion detected" position) predates the disclosure and is unused in the body (low confidence). | applied: quote removed from evidence[]
  - (run record) F11: TPG narrative longer than the triage disposition (low confidence). | applied: narrative cut to three sentences

## 2026-12-02T0355Z-intel (intel): NEEDS_FIXES at iteration 4, residual 2 (early exit or cap)
- your entries from this fire: 2026-12-02/microsoft-ai-assisted-linux-intrusions-isp-cyberstrikeai, 2026-10-28/deadtag-expired-tag-domains-coruna-darksword-iphone-kits, 2026-11-05/vaud-m365-device-code-phishing-campaign-romandie
- other entries of this fire (not yours): 2026-12-02/datadog-entra-id-governance-access-package-escalation, 2026-12-02/hpe-central-on-premises-21-cves-hard-coded-ssh-credentials, 2026-12-02/pxecute-cve-2026-97631-edk2-pxe-icmp-overflow-secure-boot, 2026-12-02/unit42-pplhost-admin-to-ppl-bypass-edr-termination-lsass, 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce, 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws, 2026-11-29/wp-rocket-cve-2026-125812-unauthenticated-php-file-write, 2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol
  - (run record) F3: (low confidence) WP Rocket Exposure clause stated the vendor range 3.15 through 3.24.1 under a Patchstack-only citation. | applied: The WP Rocket advisory citation was added to the clause.
  - (run record) F8: (low confidence) Java4Shell listed Desigo CC Advanced Reporting beside Siveillance with no fix and none of Siemens own lower-impact statement. | applied: One cited clause added to the 2026-12-02 section: the reporting engine is isolated via loopback and needs authenticated access, so only authenticated users who…
  - (run record) F11: (low confidence) PXECUTE Detection line was uncited and not marked as inferred. | applied: Prefixed "from the mechanism".
  - (run record) F11: (low confidence) PXECUTE sourcing_note said the writeups confirm the mechanism rather than judge reach, which is inaccurate. | applied: Clause dropped; the note keeps the score provenance and the unpatched-advisory fact.
  - (run record) F11: (low confidence) Java4Shell 2026-11-19 section cited Tenable for a distro status the live page no longer carries. | applied: The sentence now says Tenable's first version added it; the 2026-11-22 section already supersedes it.

## 2026-12-02T1135Z-intel (intel): NEEDS_FIXES at iteration 2, residual 1 (early exit or cap)
- your entries from this fire: 2026-11-24/babidighost-jailbroken-ai-agent-belgium-france-switzerland, 2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland
- other entries of this fire (not yours): 2026-12-02/pcloud-pass-intrusion-attackers-gained-access-to-an-encrypte, 2026-12-02/shibboleth-sp-opensaml-c-critical-forged-session-flaw-in-the, 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection
  - 2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland F3: (low confidence) The same wording sits in the main-analysis USI sentence (claim 63900bfffc) and the 2026-12-02 section (claim d0b3998ac2). SRF (https://www.srf.ch/news/wirtschaft/cyberangriffe-zehn-gemeldete-faelle-ki-h… | applied: BACS: the Lugano sentence now says the system logs showed simultaneous, very fast access to all files and that the attacker also left clear traces by altering…
  - 2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland F11: The summary was corrected to attribute the counts to SRF relaying BACS, but the title and headline lead with BACS and give the ten, the six and 'three successful' with no source named. The sourcing_note says BACS's page… | applied: BACS: title and headline now say per SRF for the ten-institution counts.

## 2026-12-02T1611Z-intel (intel): NEEDS_FIXES at iteration 2, residual 2 (early exit or cap)
- your entries from this fire: 2026-12-02/sophos-ctu-an-exposed-artex-operator-server-shows-about-100
- other entries of this fire (not yours): 2026-10-02/zammad-cve-2026-102489-102490-exploited-divd-breach, 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root
  - 2026-12-02/sophos-ctu-an-exposed-artex-operator-server-shows-about-100 F8: Two source-supported points dropped out. (1) The page says 'the campaign produced an inventory of validated access paths, credentials, and internal network maps across approximately 100 organizations, and that inventory… | applied: Sophos entry now carries the page's two dropped points: the access paths, credentials and network maps are usable by whoever holds them and reachable by third…
  - 2026-12-02/sophos-ctu-an-exposed-artex-operator-server-shows-about-100 F3: (low confidence) The page's sentence 'All stages were chained by the framework without operator direction, and each step was conditioned on the previous result' closes its single-engagement example (Figure 3); the page'… | applied: Sophos lead clause scoped: the attacks used old configuration weaknesses, and in the best-evidenced case the framework chained every stage without operator dir…
  - 2026-12-02/sophos-ctu-an-exposed-artex-operator-server-shows-about-100 F3: (low confidence) After 'One branch went from an exposed administration console ...' (the page's 'separate branch of the same engagement'), 'Other branches' reads as further branches of that engagement. The page lists th… | applied: Sophos "Other branches" sentence now says "Other techniques CTU confirmed in the dataset include", as the page lists them in its technique table.
  - 2026-12-02/sophos-ctu-an-exposed-artex-operator-server-shows-about-100 F11: sourcing_note should be two sentences of provenance; the third sentence is composition rationale for what the entry leaves out, which the reader does not need. | applied: Sophos sourcing_note cut to two sentences of provenance.
  - runs/2026-12-02/2026-12-02T1611Z-intel F11: (low confidence) All seven advisories on the 7.3.1 release page read 'CVE ID: No known CVE' on their GitHub records (GHSA-825g-fp4p-9rf5, -58gc-x37j-xv3x, -c35r-vv88-685j, -ccjp-rj44-j9v2, -hwmj-jrcp-hw9q, -w3cx-rmmc-mv… | applied: Run-record wording changed to seven advisories, none with a CVE id, three of which matter here.

## 2026-12-02T1823Z-intel (intel): NEEDS_FIXES at iteration 5, residual 2 (early exit or cap)
- your entries from this fire: 2026-12-02/vbulletin2shell-cve-2026-137330-unauthenticated-one-request
- other entries of this fire (not yours): 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws, 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection, 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws
  - 2026-12-02/vbulletin2shell-cve-2026-137330-unauthenticated-one-request F5: The EUVD record is named in the sourcing note but sources[] holds only the write-up, the vBulletin patch note and VulnCheck, so a reader cannot check that date claim. The fact is true (https://euvdservices.enisa.europa.… | applied: vBulletin sourcing note no longer names the EUVD record, it says VulnCheck's advisory dates the CVE 2 December 2026

## 2026-12-02T2049Z-intel (intel): NEEDS_FIXES at iteration 3, residual 1 (early exit or cap)
- your entries from this fire: 2026-11-25/unit42-agentic-ai-attackers-web-shell-footholds
- other entries of this fire (not yours): 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves, 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce
