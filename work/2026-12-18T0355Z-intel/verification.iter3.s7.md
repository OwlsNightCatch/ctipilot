**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-18T05:20:06Z · ended_at=2026-12-18T05:24:03Z · duration_seconds=237

## Verification report: 2026-12-18T0355Z-intel (iter3.s7, role post-fix)

### Deltas

- 28 (ARTEX section, Okta's statement that several IP addresses from Wiz's ARTEX research are in the O-UNC-103 cluster): confirmed fixed. The section's third Okta sentence matches the page's 'several IP addresses identified by Wiz are also part of our O-UNC-103 cluster'.
- 29 (Joomla sourcing_note, ENISA exploitation basis): confirmed fixed. ENISA's record says only 'The issue has been exploited in the wild.' and names no basis, as the note now states.
- 30 (Joomla T1110.001): confirmed fixed. T1110.001 is Password Guessing and mySites.guru describes an IMAP password-guessing script run from the compromised server (981 attempts).
- 31 (ARTEX references[] gains the VAPOR PANDA entry): confirmed fixed. entries/2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries.md exists and is listed in references[]; no new defect introduced.

### F11 Editorial / less-is-more flags

#1 · 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws · claim 7534bbfbbd · "HPE Networking revised HPESBNW05199 to revision 2 on 2026-12-18 and now names fixed releases for Central On-Premises and ArubaOS-CX, the AOS-CX builds due in the last week of December 2026."
  advisory: the section also states that the revision adds the 10.19 branch to the affected ArubaOS-CX list (10.19.0002 and below; the page's Affected Products list now carries it), a scope change for 10.19 users that the record summary omits, so it states less than the section does (check 10d).
  class: revision

#2 · 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse · claim 01c7daa0e6 · "Okta notes that some of its TTPs and infrastructure are similar to CrowdStrike's reporting on VAPOR PANDA"
  advisory: with Okta as the subject of the sentence, 'its TTPs and infrastructure' reads as Okta's own; the page's words are 'some TTPs and infrastructure of this activity are similar to reporting from CrowdStrike on VAPOR PANDA'. Write 'the cluster's TTPs and infrastructure'.
  class: attribution

#3 · 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse · claim a8893e7dc7 · "Unit 42 says Com-affiliated clusters typically gain initial access through vishing and phish kits tailored to victim login portals"
  advisory: placed after the ARTEX link it can be read as the access vector of the ARTEX intrusions, yet The Register (https://www.theregister.com/cyber-crime/2026/12/17/inception-joins-the-artex-hacking-party/5317534) says 'the threat hunters don't know whether the digital intruders accessed the victim's environment via a fake IT help-desk call ... or used the agentic framework to find and exploit vulnerabilities'. One clause saying the vector in the ARTEX case is not yet established would close it.
  class: scope

### Verdict

CLEAN

Coverage: no missed angle found (shard s7 covers three entries; whole-run checks belong to s1)
Claims: 36 in scope, 36 with a verdict row (ok 36)

### Findings summary (machine-readable)

```yaml
- code: F11
  category: editorial-advisory
  class: revision
  entry: 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws
  claim_id: "7534bbfbbd"
  url_or_quote: "HPE Networking revised HPESBNW05199 to revision 2 on 2026-12-18 and now names fixed releases for Central On-Premises and ArubaOS-CX, the AOS-CX builds due in the last week of December 2026."
  summary: "advisory: the section also states that the revision adds the 10.19 branch to the affected ArubaOS-CX list (10.19.0002 and below; the page's Affected Products list now carries it), a scope change for 10.19 users that the record summary omits, so it states less than the section does (check 10d)."
- code: F11
  category: editorial-advisory
  class: attribution
  entry: 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse
  claim_id: "01c7daa0e6"
  url_or_quote: "Okta notes that some of its TTPs and infrastructure are similar to CrowdStrike's reporting on VAPOR PANDA"
  summary: "advisory: with Okta as the subject of the sentence, 'its TTPs and infrastructure' reads as Okta's own; the page's words are 'some TTPs and infrastructure of this activity are similar to reporting from CrowdStrike on VAPOR PANDA'. Write 'the cluster's TTPs and infrastructure'."
- code: F11
  category: editorial-advisory
  class: scope
  entry: 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse
  claim_id: "a8893e7dc7"
  url_or_quote: "Unit 42 says Com-affiliated clusters typically gain initial access through vishing and phish kits tailored to victim login portals"
  summary: "advisory: placed after the ARTEX link it can be read as the access vector of the ARTEX intrusions, yet The Register (https://www.theregister.com/cyber-crime/2026/12/17/inception-joins-the-artex-hacking-party/5317534) says 'the threat hunters don't know whether the digital intruders accessed the victim's environment via a fake IT help-desk call ... or used the agentic framework to find and exploit vulnerabilities'. One clause saying the vector in the ARTEX case is not yet established would close it."
```

## Retro

The scope listed all 36 claims with passages and a pages block, so one grep or cat per page settled each claim; no extra lookups were needed.
The cached Okta and Unit 42 bodies were truncated in grep windows on long lines, so the executive-summary line needed a second sed read; a --grep window wide enough for a 700-character line would save that call.
