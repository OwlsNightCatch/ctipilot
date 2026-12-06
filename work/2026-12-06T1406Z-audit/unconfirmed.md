# Fires since 2026-11-29 that published without a confirmed CLEAN: 9
Loop outcomes: 16 fire(s) with a verifier loop, 4 confirmed CLEAN, 3 early exit(s) with a CLEAN fix-check, 9 ended on NEEDS_FIXES, 0 on an unconfirmed CLEAN, 3.5 iterations per fire.

## 2026-11-30T0355Z-intel (intel): NEEDS_FIXES at iteration 2, residual 2 (early exit or cap)
- published 2026-11-30/tpg-geneva-webshop-data-leak-phishing-wave
- updated 2026-11-28/hunt-io-open-directories-swiss-tax-office-ntds-ifm
- final-iteration findings (fix applied after the last pass, never re-read):
  - (run record) F3: TPG body cited the 2026-11-24 start date of the phishing wave to watson.ch, which does not carry it (low confidence). | applied: date cited to Libnanews, which carries it; watson cited for the visual-identity clause only
  - (run record) F3: Hunt.io Exposure line lost its Hunt.io citation after the rewrite and carried only a CloudSEK citation for the Java JAR clause (low confidence). | applied: Hunt.io citation added after the first clause
  - (run record) F11: Hunt.io record summary said the Defender, Veeam and AzCopy tooling is added while the Update section no longer states it. | applied: summary amended to the overlap, the attribution and the Swiss-victim caveat, as the section states
  - (run record) F11: Hunt.io sourcing_note ran five sentences and ended with a composition rationale. | applied: cut to two sentences of provenance
  - (run record) F11: "Victim roster" overstated a chart image; the Update and the takeaway disagreed on whether the Swiss victim rests on one or two vendors (low confidence). | applied: roster wording removed and the takeaway aligned to Hunt.io's recovered files
  - (run record) F11: TPG evidence quote 4 (the 2026-11-26 "no intrusion detected" position) predates the disclosure and is unused in the body (low confidence). | applied: quote removed from evidence[]
  - (run record) F11: TPG narrative longer than the triage disposition (low confidence). | applied: narrative cut to three sentences

## 2026-12-01T0356Z-intel (intel): NEEDS_FIXES at iteration 3, residual 1 (early exit or cap)
- published 2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol
- published 2026-12-01/react2keys-react2shell-credential-harvest-cloudsek
- published 2026-12-01/unit42-cyberav3ngers-tgr-sta-1128-vps-staging-exposed-plcs
- updated 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline
- final-iteration findings (fix applied after the last pass, never re-read):
  - (run record) F3: (low confidence) Unit 42 entry said the actor "changed and deleted" controller logic in the Detection line and the Defender takeaway; Unit 42 states a hedged capability ("could ... modify and delete") and relays only CI… | applied: both clauses now say Unit 42 says the actor "could change and delete" controller logic
  - (run record) F11: React2Keys said the GitHub search looks for "AI keys, AWS secrets and private keys"; CloudSEK says "Anthropic keys, AWS secrets, private keys and mnemonic phrases". | applied: wording changed to CloudSEK's list
  - (run record) F11: CODESYS cves[].status carried only patch-available although the Linux, ARM and PLC-vendor runtimes have no fixed release until December 2026. | applied: mitigation-only added to the status list

## 2026-12-02T0355Z-intel (intel): NEEDS_FIXES at iteration 4, residual 2 (early exit or cap)
- published 2026-12-02/datadog-entra-id-governance-access-package-escalation
- published 2026-12-02/hpe-central-on-premises-21-cves-hard-coded-ssh-credentials
- published 2026-12-02/microsoft-ai-assisted-linux-intrusions-isp-cyberstrikeai
- published 2026-12-02/pxecute-cve-2026-97631-edk2-pxe-icmp-overflow-secure-boot
- published 2026-12-02/unit42-pplhost-admin-to-ppl-bypass-edr-termination-lsass
- updated 2026-10-28/deadtag-expired-tag-domains-coruna-darksword-iphone-kits
- updated 2026-11-05/vaud-m365-device-code-phishing-campaign-romandie
- updated 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce
- updated 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws
- updated 2026-11-29/wp-rocket-cve-2026-125812-unauthenticated-php-file-write
- updated 2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol
- final-iteration findings (fix applied after the last pass, never re-read):
  - (run record) F3: (low confidence) WP Rocket Exposure clause stated the vendor range 3.15 through 3.24.1 under a Patchstack-only citation. | applied: The WP Rocket advisory citation was added to the clause.
  - (run record) F8: (low confidence) Java4Shell listed Desigo CC Advanced Reporting beside Siveillance with no fix and none of Siemens own lower-impact statement. | applied: One cited clause added to the 2026-12-02 section: the reporting engine is isolated via loopback and needs authenticated access, so only authenticated users who…
  - (run record) F11: (low confidence) PXECUTE Detection line was uncited and not marked as inferred. | applied: Prefixed "from the mechanism".
  - (run record) F11: (low confidence) PXECUTE sourcing_note said the writeups confirm the mechanism rather than judge reach, which is inaccurate. | applied: Clause dropped; the note keeps the score provenance and the unpatched-advisory fact.
  - (run record) F11: (low confidence) Java4Shell 2026-11-19 section cited Tenable for a distro status the live page no longer carries. | applied: The sentence now says Tenable's first version added it; the 2026-11-22 section already supersedes it.

## 2026-12-02T1135Z-intel (intel): NEEDS_FIXES at iteration 2, residual 1 (early exit or cap)
- published 2026-12-02/pcloud-pass-intrusion-attackers-gained-access-to-an-encrypte
- published 2026-12-02/shibboleth-sp-opensaml-c-critical-forged-session-flaw-in-the
- updated 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection
- updated 2026-11-24/babidighost-jailbroken-ai-agent-belgium-france-switzerland
- updated 2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland
- final-iteration findings (fix applied after the last pass, never re-read):
  - 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection F3: actions[0] drops NCSC-NL's hedge. The CSAF record (https://advisories.ncsc.nl/csaf/v2/2026/ncsc-2026-0514.json) says "signalen dat kwaadwillenden er mogelijk in geslaagd zijn om ook systemen die reeds upgedate zijn te c… | applied: Mitel: the action says NCSC-NL reports signals that updated systems may also have been compromised, as the CSAF record words it.
  - 2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland F3: (low confidence) The same wording sits in the main-analysis USI sentence (claim 63900bfffc) and the 2026-12-02 section (claim d0b3998ac2). SRF (https://www.srf.ch/news/wirtschaft/cyberangriffe-zehn-gemeldete-faelle-ki-h… | applied: BACS: the Lugano sentence now says the system logs showed simultaneous, very fast access to all files and that the attacker also left clear traces by altering…
  - 2026-12-02/shibboleth-sp-opensaml-c-critical-forged-session-flaw-in-the F4: (low confidence) Uncited premise that forged messages need no IdP authentication. The advisory says only that the attacker is unauthenticated and that forged messages can "appear to come from any trusted Identity Provid… | applied: Shibboleth: the sentence about sessions with no matching authentication event at the Identity Provider is removed from Detection.
  - 2026-12-02/shibboleth-sp-opensaml-c-critical-forged-session-flaw-in-the F4: (low confidence) Cited to the FAQ, which gives the endpoint paths but no such hunt. For the SOAP paths the discriminator does not follow: the FAQ's own IdP section lists SOAP among the bindings an IdP uses to send logou… | applied: Shibboleth: the hunt now names only the ECP endpoint path, since SOAP endpoints also carry normal Identity Provider logout traffic.
  - 2026-12-02/pcloud-pass-intrusion-attackers-gained-access-to-an-encrypte F11: Routine incident with no vector, actor or behaviour beyond the impact: the floor is two narrative sentences, the constituency ground and a short takeaway. The takeaway runs three sentences and relays consumer account-re… | applied: pCloud: the takeaway is shortened to the two decisions its sources support, and the sourcing note drops the sentence about a pCloud statement the body no longe…
  - 2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland F11: The summary was corrected to attribute the counts to SRF relaying BACS, but the title and headline lead with BACS and give the ten, the six and 'three successful' with no source named. The sourcing_note says BACS's page… | applied: BACS: title and headline now say per SRF for the ten-institution counts.

## 2026-12-02T1611Z-intel (intel): NEEDS_FIXES at iteration 2, residual 2 (early exit or cap)
- published 2026-12-02/sophos-ctu-an-exposed-artex-operator-server-shows-about-100
- updated 2026-10-02/zammad-cve-2026-102489-102490-exploited-divd-breach
- updated 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root
- final-iteration findings (fix applied after the last pass, never re-read):
  - 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root F3: Read fresh on 2026-12-02, the Red Hat CVE page carries public_date 2026-11-19T14:22:44Z (the Security Data API for the same CVE, relabelled to 2026-11-19 in this run, agrees) and a later 2026-12-02T15:43:17Z timestamp;… | applied: Red Hat CVE page relabelled to its public_date 2026-11-19 in sources[] and every citation (Exposure, takeaway, mitigation sentence), confirmed in the cached pa…
  - 2026-12-02/sophos-ctu-an-exposed-artex-operator-server-shows-about-100 F8: Two source-supported points dropped out. (1) The page says 'the campaign produced an inventory of validated access paths, credentials, and internal network maps across approximately 100 organizations, and that inventory… | applied: Sophos entry now carries the page's two dropped points: the access paths, credentials and network maps are usable by whoever holds them and reachable by third…
  - 2026-12-02/sophos-ctu-an-exposed-artex-operator-server-shows-about-100 F3: (low confidence) The page's sentence 'All stages were chained by the framework without operator direction, and each step was conditioned on the previous result' closes its single-engagement example (Figure 3); the page'… | applied: Sophos lead clause scoped: the attacks used old configuration weaknesses, and in the best-evidenced case the framework chained every stage without operator dir…
  - 2026-12-02/sophos-ctu-an-exposed-artex-operator-server-shows-about-100 F3: (low confidence) After 'One branch went from an exposed administration console ...' (the page's 'separate branch of the same engagement'), 'Other branches' reads as further branches of that engagement. The page lists th… | applied: Sophos "Other branches" sentence now says "Other techniques CTU confirmed in the dataset include", as the page lists them in its technique table.
  - 2026-12-02/sophos-ctu-an-exposed-artex-operator-server-shows-about-100 F11: sourcing_note should be two sentences of provenance; the third sentence is composition rationale for what the entry leaves out, which the reader does not need. | applied: Sophos sourcing_note cut to two sentences of provenance.
  - 2026-10-02/zammad-cve-2026-102489-102490-exploited-divd-breach F11: The run added the realtime-session, bundled-Ruby and email-intake detail to the Exposure paragraph and then repeated it in the 2026-12-02 section, so the new material sits twice in the entry while the analysis stays 471… | applied: Declined: The Zammad Exposure paragraph must read as today's truth on its own after the supersession sweep, and the section carries only the delta. The main an…
  - runs/2026-12-02/2026-12-02T1611Z-intel F11: (low confidence) All seven advisories on the 7.3.1 release page read 'CVE ID: No known CVE' on their GitHub records (GHSA-825g-fp4p-9rf5, -58gc-x37j-xv3x, -c35r-vv88-685j, -ccjp-rj44-j9v2, -hwmj-jrcp-hw9q, -w3cx-rmmc-mv… | applied: Run-record wording changed to seven advisories, none with a CVE id, three of which matter here.

## 2026-12-02T1823Z-intel (intel): NEEDS_FIXES at iteration 5, residual 2 (early exit or cap)
- published 2026-12-02/vbulletin2shell-cve-2026-137330-unauthenticated-one-request
- published 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws
- updated 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection
- updated 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws
- final-iteration findings (fix applied after the last pass, never re-read):
  - 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection F3: The NCSC-NL CSAF page does not carry the APEX statement; the sentence chains an APEX claim and an NCSC-NL claim and ends the chain on the NCSC-NL link. The words are on the APEX page only ('APEX Labs assesses patching a… | applied: Mitel Defender takeaway: the APEX clause now carries its own APEX citation, the NCSC-NL link stays on the NCSC-NL clause
  - 2026-12-02/vbulletin2shell-cve-2026-137330-unauthenticated-one-request F5: The EUVD record is named in the sourcing note but sources[] holds only the write-up, the vBulletin patch note and VulnCheck, so a reader cannot check that date claim. The fact is true (https://euvdservices.enisa.europa.… | applied: vBulletin sourcing note no longer names the EUVD record, it says VulnCheck's advisory dates the CVE 2 December 2026
  - 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection F3: (low confidence) CERT-FR's 'Recherches de compromission' section is a bare indicator list (an IP, an sslip.io host, two URLs, /var/lib/.cache/.sysd, two hashes, seven C:\\Windows\\Temp files). It states neither that the… | applied: Mitel section and Detection now say indicator list, a raw IP address and a hidden file in a Linux cache directory, without the direction or appliance wording t…
  - 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection F3: (low confidence) Same gap as the Update section sentence: the CERT-FR page lists indicators to search for and does not say 'connections' or 'appliance'. Same fix. | applied: same fix as 3 for the Detection line
  - 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection F11: File-name indicators from CERT-FR's IOC list sit in the Detection line, the 2026-12-02 section, the record summary and actions[0]; the style rule is zero file-name indicators. The earlier decision to keep them (generic… | applied: Declined: Mitel file names stay, advisory F11, decision recorded in remediation.iter3.txt line 9 and iter4 line 6

## 2026-12-02T2049Z-intel (intel): NEEDS_FIXES at iteration 3, residual 1 (early exit or cap)
- updated 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves
- updated 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce
- updated 2026-11-25/unit42-agentic-ai-attackers-web-shell-footholds
- final-iteration findings (fix applied after the last pass, never re-read):
  - 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves F3: The Bishop Fox post is about Service Provider Console only: a fresh read finds no mention of CVE-2026-64633 or Veeam ONE (0 occurrences) and it supports just the CVE-2026-58073 plus CVE-2026-58072 chain. The clause that… | applied: the takeaway sentence is split: CVE-2026-64633 on the Veeam ONE agent host is cited to Veeam KB4892, and the CVE-2026-58073 chain with CVE-2026-58072 stays on…
  - 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves F11: sourcing_note is reader-facing and should be two sentences of provenance; it now runs to five and carries composition rationale ('not carried as an exploited status on the CVE records', 'so Veeam's builds are used for v… | applied: sourcing_note cut to the provenance (Veeam's KB, the CERT-FR and NCSC-NL restatement, the single-source CCCS claim, the version and date discrepancy), 'sole as…
  - 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves F9: (low confidence) CVE-2026-58072 is recorded auth: post-auth (kb4893 vector PR:L), so it falls under this sentence, yet the sentence before it says CVE-2026-58073 chains with CVE-2026-58072 into unauthenticated code exec… | applied: 'The remaining post-authentication flaws', since CVE-2026-58072 is addressed in the sentence before
  - 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves F11: (low confidence) The record summary calls CVE-2026-64632 'an eleventh CVE', but the section it summarises says only 'lists seven CVEs, among them CVE-2026-64632' and never states that the entry previously carried ten or… | applied: the record summary says the Veeam ONE bulletin lists seven CVEs including CVE-2026-64632
  - 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce F11: The newest section copies the page's own date format '2026-DEC-02' while every other date in the entry is ISO (2026-12-02, 2026-11-30). Cisco's revision table prints '2026-DEC-02' and the date is correct, so this is sty… | no fix applied

## 2026-12-02T2329Z-intel (intel): NEEDS_FIXES at iteration 2, residual 1 (early exit or cap)
- published 2026-12-02/jetbrains-teamcity-on-premises-cve-2026-136858
- final-iteration findings (fix applied after the last pass, never re-read):
  - 2026-12-02/jetbrains-teamcity-on-premises-cve-2026-136858 F8: (recurs from iteration 1 finding 4, remediation partial) The CNA's per-CVE score was read this iteration and exists: ENISA EUVD record EUVD-2026-141890 (https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-1418… | applied: Re-read the EUVD record (assigner JetBrains, baseScore 9.1, vector CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:N, published 2026-12-02): added it to sources[] a…

## 2026-12-03T0356Z-intel (intel): NEEDS_FIXES at iteration 2, residual 1 (early exit, the fix-check's own findings)
- updated 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root
- updated 2026-11-27/softwareok-q-dir-desktopok-tampered-installers-python-rat
- updated 2026-12-02/jetbrains-teamcity-on-premises-cve-2026-136858
- final-iteration findings (fix applied after the last pass, never re-read):
  - runs/2026-12-03/2026-12-03T0356Z-intel F4: The run record's note says the SoftwareOK update moves the entry to Admiralty B1, but the entry on disk now carries classification reliability B, credibility 2 (the iteration 1 fix set credibility 1 back to 2, so B2). T… | applied: run-record note carried a stale Admiralty code; the code is dropped from the note.
  - 2026-11-27/softwareok-q-dir-desktopok-tampered-installers-python-rat F3: (low confidence) Microsoft says the Run value and the scheduled task relaunch the packaged interpreter at sign-in, and that 'the bundled DeviceSync Python runtime launch[ed] cmd.exe with commands including ver, whoami /… | applied: Detection now reads: the bundled interpreter, started by the installer, a Run value or a task, launching discovery shells.
  - 2026-11-27/softwareok-q-dir-desktopok-tampered-installers-python-rat F11: The 2026-12-03T04:14:35Z record names classification as changed, but after the iteration 1 fix (credibility 1 back to 2) the classification block equals the run's base (reliability B, credibility 2) and the word diff sh… | applied: classification removed from the record's fields (the block equals the base after the iteration 1 fix).
