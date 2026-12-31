**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-29T05:09:05Z · ended_at=2026-12-29T05:14:38Z · duration_seconds=333

## Verification report: 2026-12-29T0355Z-intel (iter1.s4, role first)

### F3 Citation does not support the claim

#2 · 2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated · claim 1d886cdae3 · "Orange Cyberdefense, which assigned the CVE, lists the fixed Evolution 10 HotFix builds for each patch level in its public advisory"
  The cited Orange record (https://advisories.orangecyberdefense.com/api/advisories/170/) carries the CVE id, credit and builds but no statement that Orange assigned the CVE. The assigner is on ENISA EUVD ('Assigner: OCD.'), already cited in the entry. Fix: cut 'which assigned the CVE,' or cite ENISA for that clause.
  class: attribution

#3 · 2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated · claim 822d9afa29 · "Fixed builds are public. Install the 9.0.10 Evolution 10 HotFix for your patch level, then revoke FIDO2 keys no user enrolled."
  The change line is wider than its section: the 2026-12-29T04:45:02Z section says nothing about revoking FIDO2 keys. Fix: add to the section 'then revoke FIDO2 credentials no user enrolled', cited to the Centre for Cybersecurity Belgium ('Evidian also recommends auditing the WebAuthn credential store and revoking any illegitimate FIDO2 credentials.'), or cut the second half of the line.
  class: fix

### F4 Unsupported / hallucinated facts

#1 · 2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated · claim c268ddae1a · "ENISA gives the description and score, CERT-FR alone reports exploitation, and Orange Cyberdefense, the CNA, lists the fixed builds"
  False: two other cited sources report exploitation. ENISA EUVD-2026-165033 (updated 2026-12-28) says 'This vulnerability has been exploited in the wild.' and the Orange Cyberdefense record this fire added has '"is_exploited_in_the_wild": true' (https://advisories.orangecyberdefense.com/api/advisories/170/). Fix: drop 'alone', for example 'CERT-FR dates the exploitation; ENISA and Orange Cyberdefense, the CNA, also report it, and Orange lists the fixed builds.'
  class: exploitation

### F8 Needs more research

#5 · 2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated · "Orange Cyberdefense's advisory, revised 2026-12-28, lists a 9.0.10 Evolution 10 HotFix for each patch level."
  The news of this update is the fixed builds, yet no surface names them (only one appears, inside an evidence quote), so a reader cannot tell whether an install is fixed. Orange record (https://advisories.orangecyberdefense.com/api/advisories/170/): 9.0.10.8 HotFix 2, 9.0.10.9 PL1 HotFix 4, 9.0.10.12 PL2 HotFix 8, 9.0.10.14 PL3 HotFix 6, 9.0.10.15 PL4 HotFix 2 (all Evolution 10). Fix: list them in the section sentence and in cves[].fixed, replacing 'listed in Orange Cyberdefense advisory 170'.
  class: fix

#7 · 2026-12-29/cve-2026-160357-hitachi-content-platform · "No fixed version is named: disable the API and check for planted files."
  The entry gives only one of the vendor's two mitigations. The advisory (https://security.hitachivantara.com/api/v1/security-advisories/29294) also says to restrict gateway forwarded headers and external XML access on every node ('Apply this mitigation in addition to Mitigation 1, not instead of it. It adds a second layer of protection.'), with GSC support, and 'If your environment cannot disable the metadata query API, contact GSC before applying any changes.' Both change what a team does, above all one whose applications need HCP search. Fix: one sentence after the Search API trade-off naming the second mitigation and the GSC route, and the second step in actions[0].

#9 · 2026-12-29/unit-42-rogue-screenconnect-and-anydesk-hunting · "**Detection:** Windows process creation and service installs: `curl.exe`, `bitsadmin.exe`, `certutil.exe` or quiet `msiexec` installs outside known deployment tooling."
  The main observed sign for the rogue-ScreenConnect case is missing from Detection. Unit 42: 'defense tampering and payload delivery, carried out by PowerShell running as a LOLBin child of the ScreenConnect client', and the script 'disables Microsoft Defender, logging and Windows Update'; delivery sign: a signed executable from a download-folder archive side-loading a DLL. The narrative ('It weakens the host's defences ...') also drops that an operator-pushed PowerShell script does this. Fix: add a bullet 'PowerShell or cmd spawned by the RMM client that disables Defender or logging, or adds Run keys and scheduled tasks' (it can replace the 'installed from inside another's session' bullet if length matters).

#10 · 2026-12-29/unit-42-rogue-screenconnect-and-anydesk-hunting · "and launches its payload, the Digger RAT and miner manager, from a one-shot scheduled task"
  Drops that Digger steals credentials ('a previously unknown RAT that manages cryptominers and steals credentials'), which changes the response: credentials on an infected host must be rotated, not only the miner removed. Fix: 'the Digger RAT, which manages miners and steals credentials'.

#11 · 2026-12-29/unit-42-rogue-screenconnect-and-anydesk-hunting · "attackers holding web shells on a Southeast Asian government web server"
  The access vector in the government case is missing, and it says who is exposed: an internet-facing IIS 'document upload portal' whose 'upload feature did not validate file types. It accepted server-side script files and ran them with SYSTEM privileges.' Fix: say the web shells came through that unvalidated upload form, running as SYSTEM, and add T1190 to techniques[].

### F9 Surface contradiction

#6 · 2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated · "The listed affected range ends at 9.0.9.10, so older installs move to the 9.0.10 line."
  Unstated gap between sources: ENISA and the CVE record end the on-premise range at 9.0.9.10 (the record: 'default unaffected'), but the fixes Orange lists are HotFixes on 9.0.10 patch levels up to PL4, which points to 9.0.10 builds without them being exposed. The Exposure line ('on-premise in the listed range') and this sentence read as if a 9.0.10 install without the HotFix were safe. Fix: say that the range stops at 9.0.9.10 while fixes ship as HotFixes on 9.0.10, and that a 9.0.10 build below its listed HotFix should be patched (or that the sources do not say whether it is affected).
  class: version

### F11 Editorial / less-is-more flags

#8 · 2026-12-29/cve-2026-160357-hitachi-content-platform · "Review gateway access logs for requests to `/query`"
  The advisory says 'suspicious requests to the query endpoint (/query)'; without 'suspicious' every legitimate search call matches. Fix: restore 'suspicious' (the advisory's validation step also expects unauthenticated requests to the endpoint to be rejected).
  class: modality

#12 · 2026-12-29/unit-42-rogue-screenconnect-and-anydesk-hunting · "references: []"
  The store already holds what looks like the same campaign: entries/2026-05-28/microsoft-defender-experts-ai-chatbot-search-poisoning-exten.md (ZIP with side-loaded DLL, msiexec ScreenConnect installer 'named to mimic Visual C++ Redistributable', Run keys, scheduled tasks, Defender exclusions, GPU miners). Unit 42 does not name Microsoft's report, so assert no link in prose; list 2026-05-28/microsoft-defender-experts-ai-chatbot-search-poisoning-exten in references[] as related coverage.

### F18 Action-item discipline

#4 · 2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated · claim 7379701922 · "or apply the interim workaround CERT-FR points to until then"
  Not executable without opening CERT-FR and then a JSON record: no surface of the entry says what the workaround is, and this fire removed '(published in the CVE record)'. The CVE record (https://www.cve.org/CVERecord?id=CVE-2026-146670, citable for a workaround) gives two steps: a rewrite rule that refuses '.*xpadmin/webauthn/api/.*' on each WAM Authentication Server, and setting the service 'WebAuthn registration' to Locked; 'While this workaround is in place, WebAuthn is not available', so WebAuthn users need another sign-in method. Fix: name the two steps and that trade-off in the action or one body sentence, cited to the record.
  class: actions

### Verdict

NEEDS_FIXES (truth: 3, editorial: 7, advisory: 2)

Coverage: no missed angle found on the shard's entries (whole-run checks belong to s1)
Claims: 42 in scope, 42 with a verdict row (F18 1, F3 2, F4 1, ok 38)

### Findings summary (machine-readable)

```yaml
- code: F4
  category: hallucinated-fact
  class: exploitation
  entry: 2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated
  claim_id: c268ddae1a
  url_or_quote: ENISA gives the description and score, CERT-FR alone reports exploitation, and Orange Cyberdefense, the CNA, lists the fixed builds
  summary: 'False: two other cited sources report exploitation. ENISA EUVD-2026-165033 (updated 2026-12-28) says ''This vulnerability has been exploited in the wild.'' and the Orange Cyberdefense record this fire added has ''"is_exploited_in_the_wild": true'' (https://advisories.orangecyberdefense.com/api/advisories/170/). Fix: drop ''alone'', for example ''CERT-FR dates the exploitation; ENISA and Orange Cyberdefense, the CNA, also report it, and Orange lists the fixed builds.'''
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated
  claim_id: 1d886cdae3
  url_or_quote: Orange Cyberdefense, which assigned the CVE, lists the fixed Evolution 10 HotFix builds for each patch level in its public advisory
  summary: 'The cited Orange record (https://advisories.orangecyberdefense.com/api/advisories/170/) carries the CVE id, credit and builds but no statement that Orange assigned the CVE. The assigner is on ENISA EUVD (''Assigner: OCD.''), already cited in the entry. Fix: cut ''which assigned the CVE,'' or cite ENISA for that clause.'
- code: F3
  category: claim-not-supported
  class: fix
  entry: 2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated
  claim_id: 822d9afa29
  url_or_quote: Fixed builds are public. Install the 9.0.10 Evolution 10 HotFix for your patch level, then revoke FIDO2 keys no user enrolled.
  summary: 'The change line is wider than its section: the 2026-12-29T04:45:02Z section says nothing about revoking FIDO2 keys. Fix: add to the section ''then revoke FIDO2 credentials no user enrolled'', cited to the Centre for Cybersecurity Belgium (''Evidian also recommends auditing the WebAuthn credential store and revoking any illegitimate FIDO2 credentials.''), or cut the second half of the line.'
- code: F18
  category: action-item-discipline
  class: actions
  entry: 2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated
  claim_id: '7379701922'
  url_or_quote: or apply the interim workaround CERT-FR points to until then
  summary: 'Not executable without opening CERT-FR and then a JSON record: no surface of the entry says what the workaround is, and this fire removed ''(published in the CVE record)''. The CVE record (https://www.cve.org/CVERecord?id=CVE-2026-146670, citable for a workaround) gives two steps: a rewrite rule that refuses ''.*xpadmin/webauthn/api/.*'' on each WAM Authentication Server, and setting the service ''WebAuthn registration'' to Locked; ''While this workaround is in place, WebAuthn is not available'', so WebAuthn users need another sign-in method. Fix: name the two steps and that trade-off in the action or one body sentence, cited to the record.'
- code: F8
  category: needs-more-research
  class: fix
  entry: 2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated
  url_or_quote: Orange Cyberdefense's advisory, revised 2026-12-28, lists a 9.0.10 Evolution 10 HotFix for each patch level.
  summary: 'The news of this update is the fixed builds, yet no surface names them (only one appears, inside an evidence quote), so a reader cannot tell whether an install is fixed. Orange record (https://advisories.orangecyberdefense.com/api/advisories/170/): 9.0.10.8 HotFix 2, 9.0.10.9 PL1 HotFix 4, 9.0.10.12 PL2 HotFix 8, 9.0.10.14 PL3 HotFix 6, 9.0.10.15 PL4 HotFix 2 (all Evolution 10). Fix: list them in the section sentence and in cves[].fixed, replacing ''listed in Orange Cyberdefense advisory 170''.'
- code: F9
  category: surface-contradiction
  class: version
  entry: 2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated
  url_or_quote: The listed affected range ends at 9.0.9.10, so older installs move to the 9.0.10 line.
  summary: 'Unstated gap between sources: ENISA and the CVE record end the on-premise range at 9.0.9.10 (the record: ''default unaffected''), but the fixes Orange lists are HotFixes on 9.0.10 patch levels up to PL4, which points to 9.0.10 builds without them being exposed. The Exposure line (''on-premise in the listed range'') and this sentence read as if a 9.0.10 install without the HotFix were safe. Fix: say that the range stops at 9.0.9.10 while fixes ship as HotFixes on 9.0.10, and that a 9.0.10 build below its listed HotFix should be patched (or that the sources do not say whether it is affected).'
- code: F8
  category: needs-more-research
  entry: 2026-12-29/cve-2026-160357-hitachi-content-platform
  url_or_quote: 'No fixed version is named: disable the API and check for planted files.'
  summary: 'The entry gives only one of the vendor''s two mitigations. The advisory (https://security.hitachivantara.com/api/v1/security-advisories/29294) also says to restrict gateway forwarded headers and external XML access on every node (''Apply this mitigation in addition to Mitigation 1, not instead of it. It adds a second layer of protection.''), with GSC support, and ''If your environment cannot disable the metadata query API, contact GSC before applying any changes.'' Both change what a team does, above all one whose applications need HCP search. Fix: one sentence after the Search API trade-off naming the second mitigation and the GSC route, and the second step in actions[0].'
- code: F11
  category: editorial-advisory
  class: modality
  entry: 2026-12-29/cve-2026-160357-hitachi-content-platform
  url_or_quote: Review gateway access logs for requests to `/query`
  summary: 'The advisory says ''suspicious requests to the query endpoint (/query)''; without ''suspicious'' every legitimate search call matches. Fix: restore ''suspicious'' (the advisory''s validation step also expects unauthenticated requests to the endpoint to be rejected).'
- code: F8
  category: needs-more-research
  entry: 2026-12-29/unit-42-rogue-screenconnect-and-anydesk-hunting
  url_or_quote: '**Detection:** Windows process creation and service installs: `curl.exe`, `bitsadmin.exe`, `certutil.exe` or quiet `msiexec` installs outside known deployment tooling.'
  summary: 'The main observed sign for the rogue-ScreenConnect case is missing from Detection. Unit 42: ''defense tampering and payload delivery, carried out by PowerShell running as a LOLBin child of the ScreenConnect client'', and the script ''disables Microsoft Defender, logging and Windows Update''; delivery sign: a signed executable from a download-folder archive side-loading a DLL. The narrative (''It weakens the host''s defences ...'') also drops that an operator-pushed PowerShell script does this. Fix: add a bullet ''PowerShell or cmd spawned by the RMM client that disables Defender or logging, or adds Run keys and scheduled tasks'' (it can replace the ''installed from inside another''s session'' bullet if length matters).'
- code: F8
  category: needs-more-research
  entry: 2026-12-29/unit-42-rogue-screenconnect-and-anydesk-hunting
  url_or_quote: and launches its payload, the Digger RAT and miner manager, from a one-shot scheduled task
  summary: 'Drops that Digger steals credentials (''a previously unknown RAT that manages cryptominers and steals credentials''), which changes the response: credentials on an infected host must be rotated, not only the miner removed. Fix: ''the Digger RAT, which manages miners and steals credentials''.'
- code: F8
  category: needs-more-research
  entry: 2026-12-29/unit-42-rogue-screenconnect-and-anydesk-hunting
  url_or_quote: attackers holding web shells on a Southeast Asian government web server
  summary: 'The access vector in the government case is missing, and it says who is exposed: an internet-facing IIS ''document upload portal'' whose ''upload feature did not validate file types. It accepted server-side script files and ran them with SYSTEM privileges.'' Fix: say the web shells came through that unvalidated upload form, running as SYSTEM, and add T1190 to techniques[].'
- code: F11
  category: editorial-advisory
  entry: 2026-12-29/unit-42-rogue-screenconnect-and-anydesk-hunting
  url_or_quote: 'references: []'
  summary: 'The store already holds what looks like the same campaign: entries/2026-05-28/microsoft-defender-experts-ai-chatbot-search-poisoning-exten.md (ZIP with side-loaded DLL, msiexec ScreenConnect installer ''named to mimic Visual C++ Redistributable'', Run keys, scheduled tasks, Defender exclusions, GPU miners). Unit 42 does not name Microsoft''s report, so assert no link in prose; list 2026-05-28/microsoft-defender-experts-ai-chatbot-search-poisoning-exten in references[] as related coverage.'
```

## Retro

The Hitachi and Orange advisories are raw one-line JSON, so grep windows were little use; pretty-printing each once was the cheapest read.
Scope gave one cited row for the Hitachi advisory's mitigations; a row or passage listing the page's headings would surface an omitted second mitigation sooner.
none further
