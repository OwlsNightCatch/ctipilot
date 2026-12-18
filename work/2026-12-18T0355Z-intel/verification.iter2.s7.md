**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-18T05:08:27Z · ended_at=2026-12-18T05:12:26Z · duration_seconds=239

## Verification report: 2026-12-18T0355Z-intel (iter2.s7, role post-fix)

### Deltas

- 35 (Joomla sourcing_note, ENISA exploited-in-the-wild statement): the sourcing note now states ENISA repeats the CNA's exploited statement; the added clause 'rests on the same report' is an inference no page states, see new low-confidence F13
- 37 (Joomla Detection, SEF route and rlatt_): confirmed fixed; mySites.guru gives 'Requests with option=com_ajax&plugin=regularlabs, or to /component/ajax/, whose query string has rlatt_ parameters and a &+ sequence.'
- 48 (ARTEX section, most common initial access): confirmed fixed; wording now 'most commonly' plus Okta's MFA-bypass and broken-access-control compromises, matching Okta's Executive Summary
- 49 (ARTEX section, System Log telemetry and client-secret persistence): confirmed fixed; the System Log event, repeated failures, machine-speed access and persistence-if-rotated are each on the Okta page

### F8 Needs more research

#1 · 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse · "Okta notes that some of its TTPs and infrastructure are similar to CrowdStrike's reporting on VAPOR PANDA, but it clusters the activity on its own visibility and cannot attribute it to any entity"
  The 2026-12-18 section drops the sentence that follows on the same Okta page (https://www.okta.com/blog/threat-intelligence/state-aligned-artex-operator-targets-chipmakers-and-newsmakers/): 'In addition to CrowdStrike’s prior research that shows TTP overlaps, several IP addresses identified by Wiz are also part of our O-UNC-103 cluster.' The Wiz post Okta links is https://www.wiz.io/blog/agentic-attacks-artex-offensive-ai-frameworks, which this entry already cites (ARTEX-Harvester, 2026-11-23), so Okta's own infrastructure link between O-UNC-103 and a cluster already described in this entry is missing and the cluster reads as unrelated. Add that sentence to the section (and the o-unc-103 registry note if the main agent wishes).
  class: attribution

### F11 Editorial / less-is-more flags

#3 · 2026-12-18/cve-2026-149344-regular-labs-library-for-joomla-3 · "techniques: [T1190, T1505.003]"
  mySites.guru (https://mysites.guru/blog/regular-labs-library-joomla-3-file-include-cve-2026-149344/) describes 'an IMAP password-guessing script against a third-party mailbox' started from the compromised server (981 attempts), which the entry narrates and its Detection line tells defenders to watch for, but T1110.001 (Password Guessing) is not in techniques[]. Advisory: map it or leave as is.

#4 · 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse · "similar to CrowdStrike's reporting on VAPOR PANDA"
  The new section names VAPOR PANDA with no pointer to the store's own entry 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries (CrowdStrike, VAPOR PANDA runs ARTEX), which is not in references[]. Advisory: add it to references[] so a reader can follow the overlap.

### F13 Analytical link as fact

#2 · 2026-12-18/cve-2026-149344-regular-labs-library-for-joomla-3 · claim a9cf194ed3 · "ENISA's record repeats the CNA's statement that the issue has been exploited in the wild and rests on the same report"
  (low confidence) ENISA's record (https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-159596) says only 'The issue has been exploited in the wild.' and names no basis; mySites.guru says 'We forwarded the report to the Joomla Security Strike Team and to Regular Labs the same morning. The Strike Team assigned the CVE that day, because the Joomla 3 line is end of life and the flaw is being exploited.' Neither page states that the CNA's exploitation statement rests on the mySites.guru report. Fix: say the CNA record was published the same day as the report that mySites.guru says it forwarded to the Strike Team, and that it names no other exploitation source.
  class: exploitation

### Verdict

NEEDS_FIXES (truth: 0, editorial: 1, advisory: 3)

Coverage: no missed angle found (shard s7; whole-run checks 19 and 20 belong to s1)
Claims: 34 in scope, 34 with a verdict row (F13 1, ok 33)

### Findings summary (machine-readable)

```yaml
- code: F8
  category: needs-more-research
  class: attribution
  entry: 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse
  url_or_quote: "Okta notes that some of its TTPs and infrastructure are similar to CrowdStrike's reporting on VAPOR PANDA, but it clusters the activity on its own visibility and cannot attribute it to any entity"
  summary: "The 2026-12-18 section drops the sentence that follows on the same Okta page (https://www.okta.com/blog/threat-intelligence/state-aligned-artex-operator-targets-chipmakers-and-newsmakers/): 'In addition to CrowdStrike’s prior research that shows TTP overlaps, several IP addresses identified by Wiz are also part of our O-UNC-103 cluster.' The Wiz post Okta links is https://www.wiz.io/blog/agentic-attacks-artex-offensive-ai-frameworks, which this entry already cites (ARTEX-Harvester, 2026-11-23), so Okta's own infrastructure link between O-UNC-103 and a cluster already described in this entry is missing and the cluster reads as unrelated. Add that sentence to the section (and the o-unc-103 registry note if the main agent wishes)."
- code: F13
  category: analytical-link-as-fact
  class: exploitation
  entry: 2026-12-18/cve-2026-149344-regular-labs-library-for-joomla-3
  claim_id: "a9cf194ed3"
  url_or_quote: "ENISA's record repeats the CNA's statement that the issue has been exploited in the wild and rests on the same report"
  summary: "(low confidence) ENISA's record (https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-159596) says only 'The issue has been exploited in the wild.' and names no basis; mySites.guru says 'We forwarded the report to the Joomla Security Strike Team and to Regular Labs the same morning. The Strike Team assigned the CVE that day, because the Joomla 3 line is end of life and the flaw is being exploited.' Neither page states that the CNA's exploitation statement rests on the mySites.guru report. Fix: say the CNA record was published the same day as the report that mySites.guru says it forwarded to the Strike Team, and that it names no other exploitation source."
- code: F11
  category: editorial-advisory
  entry: 2026-12-18/cve-2026-149344-regular-labs-library-for-joomla-3
  url_or_quote: "techniques: [T1190, T1505.003]"
  summary: "mySites.guru (https://mysites.guru/blog/regular-labs-library-joomla-3-file-include-cve-2026-149344/) describes 'an IMAP password-guessing script against a third-party mailbox' started from the compromised server (981 attempts), which the entry narrates and its Detection line tells defenders to watch for, but T1110.001 (Password Guessing) is not in techniques[]. Advisory: map it or leave as is."
- code: F11
  category: editorial-advisory
  entry: 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse
  url_or_quote: "similar to CrowdStrike's reporting on VAPOR PANDA"
  summary: "The new section names VAPOR PANDA with no pointer to the store's own entry 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries (CrowdStrike, VAPOR PANDA runs ARTEX), which is not in references[]. Advisory: add it to references[] so a reader can follow the overlap."
```

## Retro

The scope file and cached bodies covered every page; a living-page cache read was enough for all 34 claims.
The scope's passages did not surface the sentence after the VAPOR PANDA clause on the Okta page (Wiz IP overlap); an adjacent-sentence window on registry absence claims would have shown it sooner.
none
