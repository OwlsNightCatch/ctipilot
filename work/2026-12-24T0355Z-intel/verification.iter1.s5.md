**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-24T04:53:58Z · ended_at=2026-12-24T04:59:11Z · duration_seconds=313

## Verification report: 2026-12-24T0355Z-intel (iter1.s5, role first)

### F3 Citation does not support the claim

#1 · 2026-12-24/ai-agent-attacks-on-us-state-unemployment-portals-kansas · claim 31833016ca · "title: Kansas confirms SSNs and bank data taken"
  The Kansas release confirms only that "some degree of personal information" was accessed and obtained; "The information accessed may include a combination of name, date of birth, contact information, Social Security number, or banking information." The hedge is dropped, so SSNs and bank data are not confirmed. Fix: e.g. "Kansas says SSNs and bank data may have been taken".
  class: modality

#2 · 2026-12-24/ai-agent-attacks-on-us-state-unemployment-portals-kansas · claim 2db3657359 · "headline: Kansas says an AI agent took unemployment claimants' personal and banking data"
  Kansas says the information involved "may have included" banking information; the headline states banking data was taken. Fix: keep the hedge (personal data, possibly including banking details).
  class: modality

#3 · 2026-12-24/ai-agent-attacks-on-us-state-unemployment-portals-kansas · claim e2fac46bf8 · "Kansas says an AI agent obtained personal data, including Social Security numbers and banking details"
  The page says the information "may include" SSN or banking information and that it "varies by individual". Fix: "personal data that may include Social Security numbers and banking details".
  class: modality

#4 · 2026-12-24/ai-agent-attacks-on-us-state-unemployment-portals-kansas · claim c523bb4e86 · "registry incident:us-state-unemployment-portals-ai-attacks-2026-12: obtained personal data including Social Security numbers and banking details"
  Same dropped hedge in the registry summary the entity page shows: the Kansas page says "may include". Fix: add "may include".
  class: modality

#5 · 2026-12-24/ai-agent-attacks-on-us-state-unemployment-portals-kansas · claim 23a9be1695 · "accessed and obtained personal information that may include ..., for claimants from 1 July 2018 to 9 December 2026"
  (low confidence) The page says people who filed in that range "may have had information accessed by the AI agent"; the entry's "for claimants from" reads as the confirmed affected population. Fix: "claimants who filed from 1 July 2018 to 9 December 2026 may be affected".
  class: modality

#6 · 2026-12-24/ai-agent-attacks-on-us-state-unemployment-portals-kansas · claim 57eaa02c39 · "later delayed the planned relaunch after testing turned up critical issues, with the Social Security Administration having temporarily shut down its verification system"
  The CTDOL page gives testing concerns as the reason for the delay. The SSA shutdown is tied to something else: "New claim applications will be available at a later date; CTDOL is currently working to find alternatives to meet federally required claims verification after the Social Security Administration temporarily shut down its verification system." As written it reads as part of the relaunch delay. Fix: say new claim applications remain unavailable for that reason, or cut the clause.
  class: attribution

#7 · 2026-12-24/ai-agent-attacks-on-us-state-unemployment-portals-kansas · claim f11941effe · "spikes in claims, notably for people recorded as deceased"
  AP reports "spikes in unemployment insurance claims from deceased people", not a general claim spike of which deceased claimants are a notable part. Fix: "spikes in claims filed in the names of deceased people".
  class: scope

#9 · 2026-12-24/ai-agent-attacks-on-us-state-unemployment-portals-kansas · claim 6340177763 · "event_date: "2026-12-21""
  21 December is the governor's release date; the primary dates the incident itself ("On December 7, 2026, KDOL cybersecurity staff identified suspicious activity"), and the body says the same. Set event_date 2026-12-07.
  class: date

#10 · 2026-12-24/starface-phone-systems-takeover-without-login-hotfixes-do · claim 47c64c8e82 · "restore only backups made on 19 December or earlier, and only then change every stored credential, SIP trunks, ... included"
  Fluxpunkt's step 2 is immediate, before evidence capture and cleanup: "Lassen Sie bei einem Befall die bisherigen Zugangsdaten sofort beim Provider sperren. Neue tragen Sie erst nach der Bereinigung ein." (heise says the same.) The entry drops the immediate block and tells the reader to leave SIP credentials, which were confirmed read out and allow calls without access to the system, until after reinstall and restore. Fix: add "have the provider block the SIP trunk credentials at once; issue new ones after cleanup", also in actions[1].
  class: actions

### F8 Needs more research

#11 · 2026-12-24/starface-phone-systems-takeover-without-login-hotfixes-do · "install hotfix 9.0.3.13, 10.0.2.10 or 11.0.0.19 / malicious modules were also found on systems older than version 9"
  Hotfixes exist only for branches 9, 10 and 11, yet the entry says pre-9 systems are affected and never says what to do with them. The cached Fluxpunkt page says for "STARFACE 9 und älter" to isolate the system and upgrade to STARFACE 11; BornCity's copy of STARFACE's mail says to update to 11. Add one clause: no hotfix below version 9, keep it offline and upgrade.
  class: fix

#12 · 2026-12-24/starface-phone-systems-takeover-without-login-hotfixes-do · "sourcing_note: it sells the protection module it recommends / on a compromised system plan a reinstall"
  The sourcing note refers to a "protection module it recommends" that the entry never mentions, and the compromised-system path jumps to reinstall with no immediate cleaning step. Fluxpunkt says "Bereinigen Sie die Anlage sofort mit Shield ... Planen Sie danach eine Neuinstallation ein", STARFACE's release notes require cleanup of affected systems, and STARFACE's partner mail (on BornCity) tells version 10+ users to install Shield. Name the cleanup tool and its vendor interest in the body, or drop the dangling reference.
  class: actions

### F11 Editorial / less-is-more flags

#13 · 2026-12-24/starface-phone-systems-takeover-without-login-hotfixes-do · "evidence[].quote: In den vergangenen Tagen kam es zu gezielten Angriffen auf STARFACE-Telefonanlagen."
  Both evidence quotes are left in German in the reader-facing quote field (quote equals original). Translate each into English with "(translated from German)" and keep the German in original.

### F17 Classification missing or inconsistent

#8 · 2026-12-24/ai-agent-attacks-on-us-state-unemployment-portals-kansas · claim 6340177763 · "classification: {reliability: A, credibility: 2}"
  The primaries are Kansas's and Connecticut's statements about intrusions into their own unemployment systems, which are victim statements and rate B under the organisation's rule, not A. Set reliability B.

### Verdict

NEEDS_FIXES (truth: 8, editorial: 3, advisory: 2)

Coverage: no missed angle found in this shard (whole-run checks 19 and 20 belong to shard s1)
Claims: 37 in scope, 37 with a verdict row (F17 1, F3 8, ok 28)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-24/ai-agent-attacks-on-us-state-unemployment-portals-kansas
  claim_id: "31833016ca"
  url_or_quote: "title: Kansas confirms SSNs and bank data taken"
  summary: >-
    The Kansas release confirms only that "some degree of personal information" was accessed and obtained; "The information accessed may include a combination of name, date of birth, contact information, Social Security number, or banking information." The hedge is dropped, so SSNs and bank data are not confirmed. Fix: e.g. "Kansas says SSNs and bank data may have been taken".
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-24/ai-agent-attacks-on-us-state-unemployment-portals-kansas
  claim_id: "2db3657359"
  url_or_quote: "headline: Kansas says an AI agent took unemployment claimants' personal and banking data"
  summary: >-
    Kansas says the information involved "may have included" banking information; the headline states banking data was taken. Fix: keep the hedge (personal data, possibly including banking details).
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-24/ai-agent-attacks-on-us-state-unemployment-portals-kansas
  claim_id: "e2fac46bf8"
  url_or_quote: "Kansas says an AI agent obtained personal data, including Social Security numbers and banking details"
  summary: >-
    The page says the information "may include" SSN or banking information and that it "varies by individual". Fix: "personal data that may include Social Security numbers and banking details".
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-24/ai-agent-attacks-on-us-state-unemployment-portals-kansas
  claim_id: "c523bb4e86"
  url_or_quote: "registry incident:us-state-unemployment-portals-ai-attacks-2026-12: obtained personal data including Social Security numbers and banking details"
  summary: >-
    Same dropped hedge in the registry summary the entity page shows: the Kansas page says "may include". Fix: add "may include".
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-24/ai-agent-attacks-on-us-state-unemployment-portals-kansas
  claim_id: "23a9be1695"
  url_or_quote: "accessed and obtained personal information that may include ..., for claimants from 1 July 2018 to 9 December 2026"
  summary: >-
    (low confidence) The page says people who filed in that range "may have had information accessed by the AI agent"; the entry's "for claimants from" reads as the confirmed affected population. Fix: "claimants who filed from 1 July 2018 to 9 December 2026 may be affected".
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-12-24/ai-agent-attacks-on-us-state-unemployment-portals-kansas
  claim_id: "57eaa02c39"
  url_or_quote: "later delayed the planned relaunch after testing turned up critical issues, with the Social Security Administration having temporarily shut down its verification system"
  summary: >-
    The CTDOL page gives testing concerns as the reason for the delay. The SSA shutdown is tied to something else: "New claim applications will be available at a later date; CTDOL is currently working to find alternatives to meet federally required claims verification after the Social Security Administration temporarily shut down its verification system." As written it reads as part of the relaunch delay. Fix: say new claim applications remain unavailable for that reason, or cut the clause.
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-24/ai-agent-attacks-on-us-state-unemployment-portals-kansas
  claim_id: "f11941effe"
  url_or_quote: "spikes in claims, notably for people recorded as deceased"
  summary: >-
    AP reports "spikes in unemployment insurance claims from deceased people", not a general claim spike of which deceased claimants are a notable part. Fix: "spikes in claims filed in the names of deceased people".
- code: F17
  category: classification
  entry: 2026-12-24/ai-agent-attacks-on-us-state-unemployment-portals-kansas
  claim_id: "6340177763"
  url_or_quote: "classification: {reliability: A, credibility: 2}"
  summary: >-
    The primaries are Kansas's and Connecticut's statements about intrusions into their own unemployment systems, which are victim statements and rate B under the organisation's rule, not A. Set reliability B.
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-12-24/ai-agent-attacks-on-us-state-unemployment-portals-kansas
  claim_id: "6340177763"
  url_or_quote: "event_date: \"2026-12-21\""
  summary: >-
    21 December is the governor's release date; the primary dates the incident itself ("On December 7, 2026, KDOL cybersecurity staff identified suspicious activity"), and the body says the same. Set event_date 2026-12-07.
- code: F3
  category: claim-not-supported
  class: actions
  entry: 2026-12-24/starface-phone-systems-takeover-without-login-hotfixes-do
  claim_id: "47c64c8e82"
  url_or_quote: "restore only backups made on 19 December or earlier, and only then change every stored credential, SIP trunks, ... included"
  summary: >-
    Fluxpunkt's step 2 is immediate, before evidence capture and cleanup: "Lassen Sie bei einem Befall die bisherigen Zugangsdaten sofort beim Provider sperren. Neue tragen Sie erst nach der Bereinigung ein." (heise says the same.) The entry drops the immediate block and tells the reader to leave SIP credentials, which were confirmed read out and allow calls without access to the system, until after reinstall and restore. Fix: add "have the provider block the SIP trunk credentials at once; issue new ones after cleanup", also in actions[1].
- code: F8
  category: needs-more-research
  class: fix
  entry: 2026-12-24/starface-phone-systems-takeover-without-login-hotfixes-do
  url_or_quote: "install hotfix 9.0.3.13, 10.0.2.10 or 11.0.0.19 / malicious modules were also found on systems older than version 9"
  summary: >-
    Hotfixes exist only for branches 9, 10 and 11, yet the entry says pre-9 systems are affected and never says what to do with them. The cached Fluxpunkt page says for "STARFACE 9 und älter" to isolate the system and upgrade to STARFACE 11; BornCity's copy of STARFACE's mail says to update to 11. Add one clause: no hotfix below version 9, keep it offline and upgrade.
- code: F8
  category: needs-more-research
  class: actions
  entry: 2026-12-24/starface-phone-systems-takeover-without-login-hotfixes-do
  url_or_quote: "sourcing_note: it sells the protection module it recommends / on a compromised system plan a reinstall"
  summary: >-
    The sourcing note refers to a "protection module it recommends" that the entry never mentions, and the compromised-system path jumps to reinstall with no immediate cleaning step. Fluxpunkt says "Bereinigen Sie die Anlage sofort mit Shield ... Planen Sie danach eine Neuinstallation ein", STARFACE's release notes require cleanup of affected systems, and STARFACE's partner mail (on BornCity) tells version 10+ users to install Shield. Name the cleanup tool and its vendor interest in the body, or drop the dangling reference.
- code: F11
  category: editorial-advisory
  entry: 2026-12-24/starface-phone-systems-takeover-without-login-hotfixes-do
  url_or_quote: "evidence[].quote: In den vergangenen Tagen kam es zu gezielten Angriffen auf STARFACE-Telefonanlagen."
  summary: >-
    Both evidence quotes are left in German in the reader-facing quote field (quote equals original). Translate each into English with "(translated from German)" and keep the German in original.
```

## Retro

The STARFACE release-notes page is 727 KB and marked fresh; the extract cap meant reading only its head, which a passage pinned to the 23.12.2026 entries would spare.
Change: have the scope file quote the hedge sentence (may include) as a passage on headline, title and summary claims of breach entries.
