# Spawn brief: truth-TC (retrospective truth pass), quality audit 2026-12-06T1406Z-audit

Read `work/2026-12-06T1406Z-audit/truth-envelope.md` first: it is the full contract for this pass. You are `truth-TC`: stamp `work/2026-12-06T1406Z-audit/truth-TC.started_at` first, append a line per entry to `truth-TC.progress`, write `truth-TC.claims.yaml` and `truth-TC.yaml`, stamp `truth-TC.ended_at` last.

- **Run id:** `2026-12-06T1406Z-audit`. **Today:** 2026-12-06 (UTC). **Window:** 2026-11-29T14:07Z → 2026-12-06T14:06Z.
- **Claim ledger:** `work/2026-12-06T1406Z-audit/truth-TC.ledger.yaml` (6 entries).
- **Entries (verify each whole):**
  - `entries/2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline.md`
  - `entries/2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection.md`
  - `entries/2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities.md`
  - `entries/2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws.md`
  - `entries/2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve.md`
  - `entries/2026-11-24/azure-api-management-classic-secrets-exposed-nsm-advisory.md`

## Pre-pass leads (`page-checks.txt`)

- `source-date`: 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline: `sources[]` dates https://www.n-able.com/blog/n-able-vulnerability-remediation-update 2026-11-13, but the page's JSON-LD datePublished is 2026-11-20 and the page prints no date. Decide which date the page supports (a later re-publication of a 2026-11-13 post, or a wrong date) and whether the inline citations agree.

## Carry-forward leads (check only the named claim; record under `leads_carry`)

none for this batch

## Step 6a leads (fixes no verifier re-read; record under each entry's `leads_6a`)

Each block is one fire that ended without a confirmed CLEAN: its final verifier iteration's findings and the fix applied after that pass. Lines tagged `(run record)` name their entry in the text: decide those that concern your entries and ignore the rest.

## 2026-12-01T0356Z-intel (intel): NEEDS_FIXES at iteration 3, residual 1 (early exit or cap)
- your entries from this fire: 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline
- other entries of this fire (not yours): 2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol, 2026-12-01/react2keys-react2shell-credential-harvest-cloudsek, 2026-12-01/unit42-cyberav3ngers-tgr-sta-1128-vps-staging-exposed-plcs
  - (run record) F3: (low confidence) Unit 42 entry said the actor "changed and deleted" controller logic in the Detection line and the Defender takeaway; Unit 42 states a hedged capability ("could ... modify and delete") and relays only CI… | applied: both clauses now say Unit 42 says the actor "could change and delete" controller logic
  - (run record) F11: React2Keys said the GitHub search looks for "AI keys, AWS secrets and private keys"; CloudSEK says "Anthropic keys, AWS secrets, private keys and mnemonic phrases". | applied: wording changed to CloudSEK's list
  - (run record) F11: CODESYS cves[].status carried only patch-available although the Linux, ARM and PLC-vendor runtimes have no fixed release until December 2026. | applied: mitigation-only added to the status list

## 2026-12-02T1135Z-intel (intel): NEEDS_FIXES at iteration 2, residual 1 (early exit or cap)
- your entries from this fire: 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection
- other entries of this fire (not yours): 2026-12-02/pcloud-pass-intrusion-attackers-gained-access-to-an-encrypte, 2026-12-02/shibboleth-sp-opensaml-c-critical-forged-session-flaw-in-the, 2026-11-24/babidighost-jailbroken-ai-agent-belgium-france-switzerland, 2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland
  - 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection F3: actions[0] drops NCSC-NL's hedge. The CSAF record (https://advisories.ncsc.nl/csaf/v2/2026/ncsc-2026-0514.json) says "signalen dat kwaadwillenden er mogelijk in geslaagd zijn om ook systemen die reeds upgedate zijn te c… | applied: Mitel: the action says NCSC-NL reports signals that updated systems may also have been compromised, as the CSAF record words it.

## 2026-12-02T1823Z-intel (intel): NEEDS_FIXES at iteration 5, residual 2 (early exit or cap)
- your entries from this fire: 2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws, 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection
- other entries of this fire (not yours): 2026-12-02/vbulletin2shell-cve-2026-137330-unauthenticated-one-request, 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws
  - 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection F3: The NCSC-NL CSAF page does not carry the APEX statement; the sentence chains an APEX claim and an NCSC-NL claim and ends the chain on the NCSC-NL link. The words are on the APEX page only ('APEX Labs assesses patching a… | applied: Mitel Defender takeaway: the APEX clause now carries its own APEX citation, the NCSC-NL link stays on the NCSC-NL clause
  - 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection F3: (low confidence) CERT-FR's 'Recherches de compromission' section is a bare indicator list (an IP, an sslip.io host, two URLs, /var/lib/.cache/.sysd, two hashes, seven C:\\Windows\\Temp files). It states neither that the… | applied: Mitel section and Detection now say indicator list, a raw IP address and a hidden file in a Linux cache directory, without the direction or appliance wording t…
  - 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection F3: (low confidence) Same gap as the Update section sentence: the CERT-FR page lists indicators to search for and does not say 'connections' or 'appliance'. Same fix. | applied: same fix as 3 for the Detection line
  - 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection F11: File-name indicators from CERT-FR's IOC list sit in the Detection line, the 2026-12-02 section, the record summary and actions[0]; the style rule is zero file-name indicators. The earlier decision to keep them (generic… | applied: Declined: Mitel file names stay, advisory F11, decision recorded in remediation.iter3.txt line 9 and iter4 line 6
