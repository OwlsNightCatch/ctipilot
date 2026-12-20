**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-20T04:51:07Z · ended_at=2026-12-20T04:57:03Z · duration_seconds=356

## Verification report: 2026-12-20T0355Z-intel (iter2.s2, role post-fix)

### Deltas

- 6 Red Hat Quay CSAF citation label and sources[] date: confirmed fixed (initial_release_date 2026-11-11T14:00:00+00:00; revision 3 named in the prose).
- 7 Red Hat Quay body-clause CSAF label: confirmed fixed (2026-11-11).
- 8 Red Hat Quay ten errata: confirmed fixed (vendor_fix lists RHSA-2026:99019, 99021 to 99027, RHEA-2026:102634, RHSA-2026:100818).
- 9 Red Hat Quay action: confirmed fixed (log review and rationale cut; update plus interim /keys restriction from the vendor mitigation remain, concrete).
- 10 Red Hat Quay gated-page clause in the action: confirmed gone from the action; the same gated KB article still carries three unchanged body/Exposure/Detection clauses (low-confidence pre-existing F4 raised).
- 11 Red Hat Quay 'only assessor': confirmed fixed (CVE record: CNA redhat scores 9.8 and 9.9, ADP SSVC present; wording now 'source of both flaws' scores').
- 12 BTEE opener: confirmed fixed (no link of the archives to the 18/19 December announcement; opener hedges Ven0m's same-infrastructure claim as FrenchBreaches writes it).
- 13 BTEE record summary: confirmed fixed ('no access vector is disclosed' dropped from the record summary).
- 14 BTEE headline: confirmed fixed (Valais state-staff federation, matches FMEP alert).
- 15 BTEE sourcing note: partly fixed; claims originate with Ven0m is right, but the new word 'samples' is on none of the three analysis pages (low-confidence F3).
- 16 BTEE Exposure line: confirmed fixed ('BTEE has not named the developer').
- 17 SIG length: partly fixed, still about 313 words for a routine entry (F11 advisory restated); section content and cited facts check out.

### F3 Citation does not support the claim

#1 · 2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting · claim 918aad7ed4 · "In the samples FrenchBreaches analysed, a 43.7 MB archive that Ven0m says it released after compromising JM Contactless SA carries data it attributes to the federation"
  (low confidence) None of the cited pages says samples: the FMEP alert reads "FrenchBreaches a analysé l'archive diffusée par les pirates, d'une taille de 43,7 Mo", the Kimai alert "a analysé six fichiers de bases de données", Cyberattaque.org "a analysé une archive de 30,9 Mo contenant 3 241 fichiers". The word recasts a full-archive analysis as a partial one. Write "In the archive FrenchBreaches analysed" (and "the archives" in the sourcing note).
  class: scope

#2 · 2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting · claim 9f16ee2e7f · "FrenchBreaches and, for the tunnel archive, Cyberattaque.org later analysed samples of the released files"
  (low confidence) Same word as the section: the three cited analyses say they analysed the archive ("a analysé l'archive diffusée par les pirates", "a analysé six fichiers de bases de données", "a analysé une archive de 30,9 Mo"), never samples. Say "later analysed the released archives".
  class: scope

### F4 Unsupported / hallucinated facts

#4 · 2026-11-14/red-hat-quay-signing-key-takeover-cve-2026-123710 · "(pre-existing) anonymous access is on by default, and turning it off does not protect, because any valid Quay account can still exploit the flaw ([Red Hat, 2026-11-13](https://access.redhat.com/solutions/7149923))"
  (low confidence) (pre-existing) The cited KB article is subscriber-gated: its readable text stops at "Anyone holding a trusted key can create their own tokens and use them on any repository on the registry, incl" and then "Subscriber Exclusive Content" (cached extract, a fresh node/7149923 extract and WebFetch agree). No readable page carries "on by default" or that turning anonymous access off does not protect; NCSC Switzerland says only "network access to Quay /keys endpoint, anonymous or any valid account". The same gated page is the sole citation of the Detection sentence "A planted signing key survives password resets and robot-token regeneration" and of the standalone/Operator deployments in Exposure. Re-cite to a readable page or narrow to the NCSC wording.
  class: uncited

### F11 Editorial / less-is-more flags

#5 · 2026-12-18/sig-geneva-s-public-utility-reports-theft-of-customer-data · "priority: routine"
  The entry is still about 313 words (185 in the main analysis, 126 in the update section, links collapsed) against the routine bound of about 120 words. The hedged press-reported online-form flaw and the unconfirmed N0M suggestion take it out of the strict no-vector, no-actor class, so the length can stand, but then the entry's body could be cut to the count, the hedged vector and the unconfirmed lead, or the priority and length reconciled.

### F13 Analytical link as fact

#3 · 2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting · claim 195f7ee4f0 · "Ven0m has released archives that FrenchBreaches and Cyberattaque.org analysed and that they attribute to the Swiss provider JM Contactless SA"
  (low confidence) The record summary gives the outlets as the party attributing the archives to JM Contactless SA, while the pages give it as Ven0m's claim: Cyberattaque.org "Selon Ven0m, cette fuite serait une conséquence de la compromission de JM Contactless SA", FrenchBreaches (FMEP) "Ven0m affirme avoir diffusé la base de données ... à la suite du piratage de JM Contactless SA" and "La FMEP serait une nouvelle victime indirecte". The section and the entry summary correctly say Ven0m attributes. Reword to "that Ven0m attributes to".
  class: attribution

### Verdict

CLEAN

Coverage: no missed angle found
Claims: 30 in scope, 30 with a verdict row (F13 1, F3 2, ok 27)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting
  claim_id: "918aad7ed4"
  url_or_quote: "In the samples FrenchBreaches analysed, a 43.7 MB archive that Ven0m says it released after compromising JM Contactless SA carries data it attributes to the federation"
  summary: >-
    (low confidence) None of the cited pages says samples: the FMEP alert reads "FrenchBreaches a analysé l'archive
    diffusée par les pirates, d'une taille de 43,7 Mo", the Kimai alert "a analysé six fichiers de bases de données",
    Cyberattaque.org "a analysé une archive de 30,9 Mo contenant 3 241 fichiers". The word recasts a full-archive
    analysis as a partial one. Write "In the archive FrenchBreaches analysed" (and "the archives" in the sourcing note).
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting
  claim_id: "9f16ee2e7f"
  url_or_quote: "FrenchBreaches and, for the tunnel archive, Cyberattaque.org later analysed samples of the released files"
  summary: >-
    (low confidence) Same word as the section: the three cited analyses say they analysed the archive ("a analysé
    l'archive diffusée par les pirates", "a analysé six fichiers de bases de données", "a analysé une archive de
    30,9 Mo"), never samples. Say "later analysed the released archives".
- code: F13
  category: analytical-link-as-fact
  class: attribution
  entry: 2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting
  claim_id: "195f7ee4f0"
  url_or_quote: "Ven0m has released archives that FrenchBreaches and Cyberattaque.org analysed and that they attribute to the Swiss provider JM Contactless SA"
  summary: >-
    (low confidence) The record summary gives the outlets as the party attributing the archives to JM Contactless SA,
    while the pages give it as Ven0m's claim: Cyberattaque.org "Selon Ven0m, cette fuite serait une conséquence de la
    compromission de JM Contactless SA", FrenchBreaches (FMEP) "Ven0m affirme avoir diffusé la base de données ... à
    la suite du piratage de JM Contactless SA" and "La FMEP serait une nouvelle victime indirecte". The section and
    the entry summary correctly say Ven0m attributes. Reword to "that Ven0m attributes to".
- code: F4
  category: hallucinated-fact
  class: uncited
  entry: 2026-11-14/red-hat-quay-signing-key-takeover-cve-2026-123710
  url_or_quote: "(pre-existing) anonymous access is on by default, and turning it off does not protect, because any valid Quay account can still exploit the flaw ([Red Hat, 2026-11-13](https://access.redhat.com/solutions/7149923))"
  summary: >-
    (low confidence) (pre-existing) The cited KB article is subscriber-gated: its readable text stops at "Anyone holding a
    trusted key can create their own tokens and use them on any repository on the registry, incl" and then "Subscriber
    Exclusive Content" (cached extract, a fresh node/7149923 extract and WebFetch agree). No readable page carries "on by
    default" or that turning anonymous access off does not protect; NCSC Switzerland says only "network access to Quay
    /keys endpoint, anonymous or any valid account". The same gated page is the sole citation of the Detection sentence "A
    planted signing key survives password resets and robot-token regeneration" and of the standalone/Operator
    deployments in Exposure. Re-cite to a readable page or narrow to the NCSC wording.
- code: F11
  category: editorial-advisory
  entry: 2026-12-18/sig-geneva-s-public-utility-reports-theft-of-customer-data
  url_or_quote: "priority: routine"
  summary: >-
    The entry is still about 313 words (185 in the main analysis, 126 in the update section, links collapsed) against
    the routine bound of about 120 words. The hedged press-reported online-form flaw and the unconfirmed N0M suggestion
    take it out of the strict no-vector, no-actor class, so the length can stand, but then the entry's body could be
    cut to the count, the hedged vector and the unconfirmed lead, or the priority and length reconciled.
```

## Retro

The scope and review views were enough; the one cost was the gated Red Hat KB page, which no transport reads (cached, fresh node URL and WebFetch all stop at Subscriber Exclusive Content).
A ledger row for unchanged body clauses that cite a gated page would let a pass settle them without a side search.
