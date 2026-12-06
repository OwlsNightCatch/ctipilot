# Spawn brief: truth-TE (retrospective truth pass), quality audit 2026-12-06T1406Z-audit

Read `work/2026-12-06T1406Z-audit/truth-envelope.md` first: it is the full contract for this pass. You are `truth-TE`: stamp `work/2026-12-06T1406Z-audit/truth-TE.started_at` first, append a line per entry to `truth-TE.progress`, write `truth-TE.claims.yaml` and `truth-TE.yaml`, stamp `truth-TE.ended_at` last.

- **Run id:** `2026-12-06T1406Z-audit`. **Today:** 2026-12-06 (UTC). **Window:** 2026-11-29T14:07Z → 2026-12-06T14:06Z.
- **Claim ledger:** `work/2026-12-06T1406Z-audit/truth-TE.ledger.yaml` (11 entries).
- **Entries (verify each whole):**
  - `entries/2026-11-30/tpg-geneva-webshop-data-leak-phishing-wave.md`
  - `entries/2026-12-01/react2keys-react2shell-credential-harvest-cloudsek.md`
  - `entries/2026-12-01/unit42-cyberav3ngers-tgr-sta-1128-vps-staging-exposed-plcs.md`
  - `entries/2026-12-02/accenture-apex-labs-an-intrusion-at-a-us-financial.md`
  - `entries/2026-12-02/datadog-entra-id-governance-access-package-escalation.md`
  - `entries/2026-12-02/pcloud-pass-intrusion-attackers-gained-access-to-an-encrypte.md`
  - `entries/2026-12-02/unit42-pplhost-admin-to-ppl-bypass-edr-termination-lsass.md`
  - `entries/2026-12-05/infomaniak-web-hosting-unauthorised-download-of-daily.md`
  - `entries/2026-11-23/glinet-goodcloud-exploited-routers-kvm-malware-survives-fix.md`
  - `entries/2026-11-27/softwareok-q-dir-desktopok-tampered-installers-python-rat.md`
  - `entries/2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol.md`

## Pre-pass leads (`page-checks.txt`)

none for this batch

## Carry-forward leads (check only the named claim; record under `leads_carry`)

- 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack (outside the window, carried watch item): the entry dates Midnight Blue's post 2026-11-11, while the page reportedly prints only 'November, 2026'. Which date does the page (or its metadata) support, and does the entry's wording match?

## Step 6a leads (fixes no verifier re-read; record under each entry's `leads_6a`)

Each block is one fire that ended without a confirmed CLEAN: its final verifier iteration's findings and the fix applied after that pass. Lines tagged `(run record)` name their entry in the text: decide those that concern your entries and ignore the rest.

## 2026-11-30T0355Z-intel (intel): NEEDS_FIXES at iteration 2, residual 2 (early exit or cap)
- your entries from this fire: 2026-11-30/tpg-geneva-webshop-data-leak-phishing-wave
- other entries of this fire (not yours): 2026-11-28/hunt-io-open-directories-swiss-tax-office-ntds-ifm
  - (run record) F3: TPG body cited the 2026-11-24 start date of the phishing wave to watson.ch, which does not carry it (low confidence). | applied: date cited to Libnanews, which carries it; watson cited for the visual-identity clause only
  - (run record) F3: Hunt.io Exposure line lost its Hunt.io citation after the rewrite and carried only a CloudSEK citation for the Java JAR clause (low confidence). | applied: Hunt.io citation added after the first clause
  - (run record) F11: Hunt.io record summary said the Defender, Veeam and AzCopy tooling is added while the Update section no longer states it. | applied: summary amended to the overlap, the attribution and the Swiss-victim caveat, as the section states
  - (run record) F11: Hunt.io sourcing_note ran five sentences and ended with a composition rationale. | applied: cut to two sentences of provenance
  - (run record) F11: "Victim roster" overstated a chart image; the Update and the takeaway disagreed on whether the Swiss victim rests on one or two vendors (low confidence). | applied: roster wording removed and the takeaway aligned to Hunt.io's recovered files
  - (run record) F11: TPG evidence quote 4 (the 2026-11-26 "no intrusion detected" position) predates the disclosure and is unused in the body (low confidence). | applied: quote removed from evidence[]
  - (run record) F11: TPG narrative longer than the triage disposition (low confidence). | applied: narrative cut to three sentences

## 2026-12-01T0356Z-intel (intel): NEEDS_FIXES at iteration 3, residual 1 (early exit or cap)
- your entries from this fire: 2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol, 2026-12-01/react2keys-react2shell-credential-harvest-cloudsek, 2026-12-01/unit42-cyberav3ngers-tgr-sta-1128-vps-staging-exposed-plcs
- other entries of this fire (not yours): 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline
  - (run record) F3: (low confidence) Unit 42 entry said the actor "changed and deleted" controller logic in the Detection line and the Defender takeaway; Unit 42 states a hedged capability ("could ... modify and delete") and relays only CI… | applied: both clauses now say Unit 42 says the actor "could change and delete" controller logic
  - (run record) F11: React2Keys said the GitHub search looks for "AI keys, AWS secrets and private keys"; CloudSEK says "Anthropic keys, AWS secrets, private keys and mnemonic phrases". | applied: wording changed to CloudSEK's list
  - (run record) F11: CODESYS cves[].status carried only patch-available although the Linux, ARM and PLC-vendor runtimes have no fixed release until December 2026. | applied: mitigation-only added to the status list

## 2026-12-02T0355Z-intel (intel): NEEDS_FIXES at iteration 4, residual 2 (early exit or cap)
- your entries from this fire: 2026-12-02/datadog-entra-id-governance-access-package-escalation, 2026-12-02/unit42-pplhost-admin-to-ppl-bypass-edr-termination-lsass, 2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol
- other entries of this fire (not yours): 2026-12-02/hpe-central-on-premises-21-cves-hard-coded-ssh-credentials, 2026-12-02/microsoft-ai-assisted-linux-intrusions-isp-cyberstrikeai, 2026-12-02/pxecute-cve-2026-97631-edk2-pxe-icmp-overflow-secure-boot, 2026-10-28/deadtag-expired-tag-domains-coruna-darksword-iphone-kits, 2026-11-05/vaud-m365-device-code-phishing-campaign-romandie, 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce, 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws, 2026-11-29/wp-rocket-cve-2026-125812-unauthenticated-php-file-write
  - (run record) F3: (low confidence) WP Rocket Exposure clause stated the vendor range 3.15 through 3.24.1 under a Patchstack-only citation. | applied: The WP Rocket advisory citation was added to the clause.
  - (run record) F8: (low confidence) Java4Shell listed Desigo CC Advanced Reporting beside Siveillance with no fix and none of Siemens own lower-impact statement. | applied: One cited clause added to the 2026-12-02 section: the reporting engine is isolated via loopback and needs authenticated access, so only authenticated users who…
  - (run record) F11: (low confidence) PXECUTE Detection line was uncited and not marked as inferred. | applied: Prefixed "from the mechanism".
  - (run record) F11: (low confidence) PXECUTE sourcing_note said the writeups confirm the mechanism rather than judge reach, which is inaccurate. | applied: Clause dropped; the note keeps the score provenance and the unpatched-advisory fact.
  - (run record) F11: (low confidence) Java4Shell 2026-11-19 section cited Tenable for a distro status the live page no longer carries. | applied: The sentence now says Tenable's first version added it; the 2026-11-22 section already supersedes it.

## 2026-12-02T1135Z-intel (intel): NEEDS_FIXES at iteration 2, residual 1 (early exit or cap)
- your entries from this fire: 2026-12-02/pcloud-pass-intrusion-attackers-gained-access-to-an-encrypte
- other entries of this fire (not yours): 2026-12-02/shibboleth-sp-opensaml-c-critical-forged-session-flaw-in-the, 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection, 2026-11-24/babidighost-jailbroken-ai-agent-belgium-france-switzerland, 2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland
  - 2026-12-02/pcloud-pass-intrusion-attackers-gained-access-to-an-encrypte F11: Routine incident with no vector, actor or behaviour beyond the impact: the floor is two narrative sentences, the constituency ground and a short takeaway. The takeaway runs three sentences and relays consumer account-re… | applied: pCloud: the takeaway is shortened to the two decisions its sources support, and the sourcing note drops the sentence about a pCloud statement the body no longe…

## 2026-12-03T0356Z-intel (intel): NEEDS_FIXES at iteration 2, residual 1 (early exit, the fix-check's own findings)
- your entries from this fire: 2026-11-27/softwareok-q-dir-desktopok-tampered-installers-python-rat
- other entries of this fire (not yours): 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root, 2026-12-02/jetbrains-teamcity-on-premises-cve-2026-136858
  - runs/2026-12-03/2026-12-03T0356Z-intel F4: The run record's note says the SoftwareOK update moves the entry to Admiralty B1, but the entry on disk now carries classification reliability B, credibility 2 (the iteration 1 fix set credibility 1 back to 2, so B2). T… | applied: run-record note carried a stale Admiralty code; the code is dropped from the note.
  - 2026-11-27/softwareok-q-dir-desktopok-tampered-installers-python-rat F3: (low confidence) Microsoft says the Run value and the scheduled task relaunch the packaged interpreter at sign-in, and that 'the bundled DeviceSync Python runtime launch[ed] cmd.exe with commands including ver, whoami /… | applied: Detection now reads: the bundled interpreter, started by the installer, a Run value or a task, launching discovery shells.
  - 2026-11-27/softwareok-q-dir-desktopok-tampered-installers-python-rat F11: The 2026-12-03T04:14:35Z record names classification as changed, but after the iteration 1 fix (credibility 1 back to 2) the classification block equals the run's base (reliability B, credibility 2) and the word diff sh… | applied: classification removed from the record's fields (the block equals the base after the iteration 1 fix).
