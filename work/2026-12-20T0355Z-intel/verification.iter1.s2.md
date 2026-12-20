**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-20T04:39:11Z · ended_at=2026-12-20T04:47:15Z · duration_seconds=484

## Verification report: 2026-12-20T0355Z-intel (iter1.s2, role first)

### F3 Citation does not support the claim

#1 · 2026-11-14/red-hat-quay-signing-key-takeover-cve-2026-123710 · claim 32206654df · "Red Hat's CSAF record for CVE-2026-123710, revision 3 of 2026-11-26, lists both as fixed ([Red Hat, 2026-11-13](https://security.access.redhat.com/data/csaf/v2/vex/2026/cve-2026-123710.json))"
  The CSAF prints "initial_release_date": "2026-11-11T14:00:00+00:00"; 2026-11-13T20:19:37Z is only its revision 2 ("Current version"), and revision 3 is 2026-11-26. The citation label 2026-11-13 is therefore not the page's publication date (two days off). Label it 2026-11-11 (the revision is already named in the prose). The same label sits in the body clause (claim fd9e672bdd) and in the sources[] record date for this URL.
  class: date

#2 · 2026-11-14/red-hat-quay-signing-key-takeover-cve-2026-123710 · claim fd9e672bdd · "in revision 3 of 2026-11-26, lists both products as fixed ([Red Hat, 2026-11-13](https://security.access.redhat.com/data/csaf/v2/vex/2026/cve-2026-123710.json))"
  Same label as the section clause: the CSAF's own initial_release_date is 2026-11-11T14:00:00+00:00, and 2026-11-13 is only revision 2's date. Re-label 2026-11-11 and set the sources[] date for the CSAF to match.
  class: date

#3 · 2026-11-14/red-hat-quay-signing-key-takeover-cve-2026-123710 · claim fd9e672bdd · "Red Hat's CSAF record for the first flaw links eight Quay errata, RHSA-2026:99019 and 99021 to 99027, and, in revision 3 of 2026-11-26, lists both products as fixed"
  (low confidence) At revision 3 the CSAF's vendor_fix remediations link ten errata: those eight plus RHEA-2026:102634 (Quay 5.0) and RHSA-2026:100818 (mirror registry 2.0). The sentence reads as the record's whole errata list. Say it links ten errata, the eight for the Quay 3 branches and the two for Quay 5.0 and the mirror registry.
  class: count

### F4 Unsupported / hallucinated facts

#5 · 2026-11-14/red-hat-quay-signing-key-takeover-cve-2026-123710 · claim 884ad4ac4c · "resetting passwords or regenerating robot tokens does not revoke it"
  (low confidence) Neither Red Hat CVE page the action rests on says this. The only cited page that could is access.redhat.com/solutions/7149923, which is subscriber-gated: its visible text stops at "Anyone holding a trusted key can create their own tokens and use them on any repository on the registry, incl" and WebFetch could not read more. NCSC 13178 says only "Planted signing key persists across restarts". The same gated page carries the unchanged Detection sentence ("survives password resets and robot-token regeneration") and the "anonymous access is on by default" clause in the first paragraph. Re-point to a page that can be read, or narrow to the CVE page's "Deleting a rogue key is not durable until a fixed build is deployed".
  class: actions

### F11 Editorial / less-is-more flags

#11 · 2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting · "**Exposure:** Swiss bodies whose applications a developer builds or hosts on shared dedicated servers; BTEE says other clients of the same developer sit on the affected infrastructure, and the developer is not named."
  The unchanged Exposure line says the developer is not named, while the update has Ven0m naming JM Contactless SA as the compromised provider on the same infrastructure. Both are true, but the line reads stale beside the update. Say "BTEE has not named it".

#12 · 2026-12-18/sig-geneva-s-public-utility-reports-theft-of-customer-data · "priority: routine"
  The entry is `routine` and runs about 330 words (about 185 in the main analysis, 145 in the update section, links collapsed), against the routine bound of about 120 words. The update's hedged form flaw and actor suggestion take it out of the "no vector, no actor" class, so either trim the update section and the repeated hedges or defend a higher priority.

### F13 Analytical link as fact

#7 · 2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting · claim 4f0585037e · "Ven0m has published archives it announced."
  (low confidence) The entry's earlier text says Ven0m "announced a possible publication for 18 and 19 December 2026" of the BTEE-claimed data (FrenchBreaches BTEE report: "Les pirates ont annoncé une possible publication des données les 18 et 19 décembre 2026"). The cited pages say Ven0m "annonce la diffusion d'une nouvelle archive attribuée à JM Contactless" and "affirme avoir diffusé" the FMEP database; none says these are the archives announced for 18 and 19 December. Drop "it announced" or state only what each page says (Ven0m released archives it attributes to JM Contactless).
  class: attribution

#8 · 2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting · claim a8018630f1 · "Ven0m has published the archives it announced: FrenchBreaches and Cyberattaque.org analysed samples it attributes to the Swiss provider JM Contactless SA"
  (low confidence) Same link as the section opener: no cited page ties the released JM Contactless, FMEP, Kimai and tunnel archives to the publication Ven0m announced for 18 and 19 December in the BTEE claim. The record summary also adds "no access vector is disclosed", which the section does not state.
  class: attribution

### F14 Quantifier without source

#6 · 2026-11-14/red-hat-quay-signing-key-takeover-cve-2026-123710 · claim b739c4cf5a · "Red Hat is the CNA and the only assessor of both flaws"
  (low confidence) The CVE Program records for both ids (fetch_source.py cve-record, a lookup) carry a second assessment, "ADP CISA-ADP SSVC: Exploitation none, Automatable yes, Technical Impact total" for CVE-2026-123710 and the same for CVE-2026-110697, besides Red Hat's CVSS. No cited page says Red Hat is the only assessor. Say Red Hat is the CNA and the source of the scores, without "only".
  class: scope

#9 · 2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting · claim cc901492b4 · "Ven0m publishes archives naming Valais public bodies after its BTEE SA claim; unconfirmed"
  (low confidence) The cited pages name one body, the FMEP, which FrenchBreaches describes as a federation representing state staff, and the tunnel (Cyberattaque.org). The two communal administrations are not named ("Deux administrations communales") and are only "potentiellement concernées". "Valais public bodies" overstates what is named. The summary's wording is more careful: "a Valais state-staff federation and, as potentially concerned, two communal administrations and the Grand-Saint-Bernard tunnel".
  class: scope

#10 · 2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting · claim 6dd83fd579 · "Every claim about the stolen data comes from Ven0m, relayed by FrenchBreaches and, for the tunnel archive, by Cyberattaque.org, each of which analysed samples of the released files"
  (low confidence) "Every claim ... comes from Ven0m" does not fit the entry's own body: the counts (19,975 e-mail strings, 8,373 on the Valais domain, 446 addresses, 445 bcrypt hashes, a 33-table database) are FrenchBreaches' and Cyberattaque.org's own findings from the files ("FrenchBreaches a analysé l'archive ... identifié 19 975 chaînes distinctes"). FrenchBreaches' BTEE report analysed no files ("could not confirm the extent of the claimed access"), so "each of which analysed samples" also holds only for the later reports. Reword: the claims originate with Ven0m, and the later reports add their own sample analysis.
  class: scope

### F18 Action-item discipline

#4 · 2026-11-14/red-hat-quay-signing-key-takeover-cve-2026-123710 · claim 884ad4ac4c · "on any instance whose /keys endpoint untrusted clients could reach, review audit logs for service_key_rotate and service_key_delete events with a null expiration_date and remove unrecognised approved service keys"
  The log review restates the entry's Detection line almost verbatim ("service_key_rotate and service_key_delete events with a null expiration_date and approved service keys nobody recognises"). The compromise-check exception covers an exploited flaw, and the entry cites no exploitation (NCSC lists it as UNKNOWN). The action is also one 130-word compound sentence with a rationale tail. Keep the update to the fixed release and the interim /keys restriction, and cut the audit-log review and the "because ..." clause.
  class: actions

### Verdict

NEEDS_FIXES (truth: 2, editorial: 1, advisory: 9)

Coverage: no missed angle found
Claims: 34 in scope, 34 with a verdict row (F13 2, F14 3, F18 1, F3 2, ok 26)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-11-14/red-hat-quay-signing-key-takeover-cve-2026-123710
  claim_id: "32206654df"
  url_or_quote: "Red Hat's CSAF record for CVE-2026-123710, revision 3 of 2026-11-26, lists both as fixed ([Red Hat, 2026-11-13](https://security.access.redhat.com/data/csaf/v2/vex/2026/cve-2026-123710.json))"
  summary: >-
    The CSAF prints "initial_release_date": "2026-11-11T14:00:00+00:00"; 2026-11-13T20:19:37Z is only its
    revision 2 ("Current version"), and revision 3 is 2026-11-26. The citation label 2026-11-13 is therefore not the
    page's publication date (two days off). Label it 2026-11-11 (the revision is already named in the prose). The same
    label sits in the body clause (claim fd9e672bdd) and in the sources[] record date for this URL.
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-11-14/red-hat-quay-signing-key-takeover-cve-2026-123710
  claim_id: "fd9e672bdd"
  url_or_quote: "in revision 3 of 2026-11-26, lists both products as fixed ([Red Hat, 2026-11-13](https://security.access.redhat.com/data/csaf/v2/vex/2026/cve-2026-123710.json))"
  summary: >-
    Same label as the section clause: the CSAF's own initial_release_date is 2026-11-11T14:00:00+00:00, and
    2026-11-13 is only revision 2's date. Re-label 2026-11-11 and set the sources[] date for the CSAF to match.
- code: F3
  category: claim-not-supported
  class: count
  entry: 2026-11-14/red-hat-quay-signing-key-takeover-cve-2026-123710
  claim_id: "fd9e672bdd"
  url_or_quote: "Red Hat's CSAF record for the first flaw links eight Quay errata, RHSA-2026:99019 and 99021 to 99027, and, in revision 3 of 2026-11-26, lists both products as fixed"
  summary: >-
    (low confidence) At revision 3 the CSAF's vendor_fix remediations link ten errata: those eight plus RHEA-2026:102634
    (Quay 5.0) and RHSA-2026:100818 (mirror registry 2.0). The sentence reads as the record's whole errata list. Say it
    links ten errata, the eight for the Quay 3 branches and the two for Quay 5.0 and the mirror registry.
- code: F18
  category: action-item-discipline
  class: actions
  entry: 2026-11-14/red-hat-quay-signing-key-takeover-cve-2026-123710
  claim_id: "884ad4ac4c"
  url_or_quote: "on any instance whose /keys endpoint untrusted clients could reach, review audit logs for service_key_rotate and service_key_delete events with a null expiration_date and remove unrecognised approved service keys"
  summary: >-
    The log review restates the entry's Detection line almost verbatim ("service_key_rotate and service_key_delete
    events with a null expiration_date and approved service keys nobody recognises"). The compromise-check exception
    covers an exploited flaw, and the entry cites no exploitation (NCSC lists it as UNKNOWN). The action is also one
    130-word compound sentence with a rationale tail. Keep the update to the fixed release and the interim /keys
    restriction, and cut the audit-log review and the "because ..." clause.
- code: F4
  category: hallucinated-fact
  class: actions
  entry: 2026-11-14/red-hat-quay-signing-key-takeover-cve-2026-123710
  claim_id: "884ad4ac4c"
  url_or_quote: "resetting passwords or regenerating robot tokens does not revoke it"
  summary: >-
    (low confidence) Neither Red Hat CVE page the action rests on says this. The only cited page that could is
    access.redhat.com/solutions/7149923, which is subscriber-gated: its visible text stops at "Anyone holding a trusted key
    can create their own tokens and use them on any repository on the registry, incl" and WebFetch could not read more.
    NCSC 13178 says only "Planted signing key persists across restarts". The same gated page carries the unchanged
    Detection sentence ("survives password resets and robot-token regeneration") and the "anonymous access is on by
    default" clause in the first paragraph. Re-point to a page that can be read, or narrow to the CVE page's "Deleting a rogue
    key is not durable until a fixed build is deployed".
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-11-14/red-hat-quay-signing-key-takeover-cve-2026-123710
  claim_id: "b739c4cf5a"
  url_or_quote: "Red Hat is the CNA and the only assessor of both flaws"
  summary: >-
    (low confidence) The CVE Program records for both ids (fetch_source.py cve-record, a lookup) carry a second assessment,
    "ADP CISA-ADP SSVC: Exploitation none, Automatable yes, Technical Impact total" for CVE-2026-123710 and the same
    for CVE-2026-110697, besides Red Hat's CVSS. No cited page says Red Hat is the only assessor. Say Red Hat is the CNA
    and the source of the scores, without "only".
- code: F13
  category: analytical-link-as-fact
  class: attribution
  entry: 2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting
  claim_id: "4f0585037e"
  url_or_quote: "Ven0m has published archives it announced."
  summary: >-
    (low confidence) The entry's earlier text says Ven0m "announced a possible publication for 18 and 19 December 2026"
    of the BTEE-claimed data (FrenchBreaches BTEE report: "Les pirates ont annoncé une possible publication des
    données les 18 et 19 décembre 2026"). The cited pages say Ven0m "annonce la diffusion d'une nouvelle archive attribuée
    à JM Contactless" and "affirme avoir diffusé" the FMEP database; none says these are the archives announced
    for 18 and 19 December. Drop "it announced" or state only what each page says (Ven0m released archives it attributes to
    JM Contactless).
- code: F13
  category: analytical-link-as-fact
  class: attribution
  entry: 2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting
  claim_id: "a8018630f1"
  url_or_quote: "Ven0m has published the archives it announced: FrenchBreaches and Cyberattaque.org analysed samples it attributes to the Swiss provider JM Contactless SA"
  summary: >-
    (low confidence) Same link as the section opener: no cited page ties the released JM Contactless, FMEP, Kimai and tunnel
    archives to the publication Ven0m announced for 18 and 19 December in the BTEE claim. The record summary also adds "no
    access vector is disclosed", which the section does not state.
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting
  claim_id: "cc901492b4"
  url_or_quote: "Ven0m publishes archives naming Valais public bodies after its BTEE SA claim; unconfirmed"
  summary: >-
    (low confidence) The cited pages name one body, the FMEP, which FrenchBreaches describes as a federation representing
    state staff, and the tunnel (Cyberattaque.org). The two communal administrations are not named ("Deux administrations
    communales") and are only "potentiellement concernées". "Valais public bodies" overstates what is named. The summary's wording
    is more careful: "a Valais state-staff federation and, as potentially concerned, two communal administrations and the
    Grand-Saint-Bernard tunnel".
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting
  claim_id: "6dd83fd579"
  url_or_quote: "Every claim about the stolen data comes from Ven0m, relayed by FrenchBreaches and, for the tunnel archive, by Cyberattaque.org, each of which analysed samples of the released files"
  summary: >-
    (low confidence) "Every claim ... comes from Ven0m" does not fit the entry's own body: the counts (19,975 e-mail strings,
    8,373 on the Valais domain, 446 addresses, 445 bcrypt hashes, a 33-table database) are FrenchBreaches' and
    Cyberattaque.org's own findings from the files ("FrenchBreaches a analysé l'archive ... identifié 19 975 chaînes distinctes").
    FrenchBreaches' BTEE report analysed no files ("could not confirm the extent of the claimed access"), so "each of which analysed samples" also
    holds only for the later reports. Reword: the claims originate with Ven0m, and the later reports add their own sample analysis.
- code: F11
  category: editorial-advisory
  entry: 2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting
  url_or_quote: "**Exposure:** Swiss bodies whose applications a developer builds or hosts on shared dedicated servers; BTEE says other clients of the same developer sit on the affected infrastructure, and the developer is not named."
  summary: >-
    The unchanged Exposure line says the developer is not named, while the update has Ven0m naming JM Contactless SA as the
    compromised provider on the same infrastructure. Both are true, but the line reads stale beside the update. Say
    "BTEE has not named it".
- code: F11
  category: editorial-advisory
  entry: 2026-12-18/sig-geneva-s-public-utility-reports-theft-of-customer-data
  url_or_quote: "priority: routine"
  summary: >-
    The entry is `routine` and runs about 330 words (about 185 in the main analysis, 145 in the update section, links
    collapsed), against the routine bound of about 120 words. The update's hedged form flaw and actor suggestion take it
    out of the "no vector, no actor" class, so either trim the update section and the repeated hedges or defend a higher priority.
```

## Retro

The scope's cve-record and url reads dump whole CSAF product lists into context; a --summary mode for the csaf/vex recipe (revision history, product_status counts, remediation urls) would save a call and a lot of output.
Gated Red Hat solution articles (subscriber content) cannot be read by any rung; a scope marker for gated pages would let verifiers mark their claims low-confidence at once.
