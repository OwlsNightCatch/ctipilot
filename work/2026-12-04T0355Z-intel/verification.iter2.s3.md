**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-04T04:48:40Z · ended_at=2026-12-04T04:52:38Z · duration_seconds=238

## Verification report: 2026-12-04T0355Z-intel (iter2.s3, role post-fix)

### Deltas

- 15 (APIM headline): confirmed fixed, headline now reads 'NSM: rotate every secret, Microsoft: on exposed instances', matching NSM page and MSRC 'For exposed instances, rotate'.
- 16 (APIM summary): confirmed fixed, summary says Microsoft tells Classic-tier customers with exposed instances to rotate; v2 and Consumption not affected (MSRC).
- 17 (APIM record summary): confirmed fixed, carries the exposed-instance bound and states what the section states.
- 18 (APIM CVE-to-NSM link): applied, section says the record does not name NSM or victims, but the new sentence attributes the Classic scope and the 2026-11-19 date to NSM's report, which NSM's page does not carry (F13 low confidence); the title and body keep CVE and NSM victims as separate attributions.
- 19 (APIM fixed vs RuntimeVersion): confirmed fixed, section surfaces that the record names no RuntimeVersion check and describes a platform-side fix; both stated openly.
- 22 (APIM record summary narration): confirmed fixed, record summary trimmed, fields list matches the word diff.
- 27 (Mitel as-of): summary and body now carry 'as of 2026-12-04 still revision 1.0' and the page confirms it fresh; title and headline still undated (F11 advisory). 14 (Acquia run-record F10) belongs to shard s1.

### F3 Citation does not support the claim

#1 · 2026-11-24/azure-api-management-classic-secrets-exposed-nsm-advisory · claim 3fb015b544 · "Equinor reported its attack on 2026-11-17 and said on 2026-11-20 that it had been stopped ([Equinor, 2026-11-20](https://www.equinor.com/news/20261711-equinor-detected-cyber-attack))"
  The Equinor page's metadata prints date_published 2026-11-17 (JSON-LD datePublished) and date_modified 2026-11-20, and the page body opens 'Original news item, 17 November 2026, 18.55 CET'. The label and sources[].date carry the revision date 2026-11-20, three days off the publication date; the old sourcing_note sentence that explained this ('its citation carries the last update date') was deleted in this update, so it is now unexplained. The clause already names 2026-11-20 in prose as the stop update, so relabel the citation and sources[].date 2026-11-17.
  class: date

### F9 Surface contradiction

#3 · 2026-11-24/azure-api-management-classic-secrets-exposed-nsm-advisory · "**Defender takeaway:** patching is not the end: treat every APIM instance as having lost the secrets it held, rotate them all and then hunt for their use"
  Supersession (check 10h): the new state says Microsoft tells only customers with exposed Classic instances to rotate ('For exposed instances, rotate credentials and secrets stored in APIM'; 'Azure API Management v2 and Consumption tiers are not affected', MSRC record), and the headline and actions[0] were narrowed to Classic and to exposure, but the takeaway still says 'every APIM instance' lost its secrets. The body also says v2 tiers are not affected. Scope the line to Classic instances and name the Microsoft exposure condition beside NSM's blanket rotation advice, with the MSRC citation.
  class: scope

### F11 Editorial / less-is-more flags

#4 · 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities · "title: '... are actively exploited, no CVE ids, no update yet'; headline: 'Mitel MiCollab and MiVB SVI flaws exploited with no update; ...'"
  Delta 27 only half applied: the summary and body now carry 'as of 2026-12-04 ... still revision 1.0', but the title ('no update yet') and headline ('exploited with no update') still state a status that can change with no as-of date. The advisory page read fresh on 2026-12-04 still prints Revision 1.0, Last Updated 2026-12-02, so the text is true today; advisory only. Optional fix: 'no update as of 2026-12-04' in the title, or drop 'no update yet' from title and headline.
  class: date

### F13 Analytical link as fact

#2 · 2026-11-24/azure-api-management-classic-secrets-exposed-nsm-advisory · claim 26d145973c · "it matches the exposure NSM reported by the Classic-tier scope and the 2026-11-19 remediation date ([Microsoft, 2026-12-03](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-139934))"
  (low confidence) The sentence compares the Microsoft record with what NSM reported, but cites only the Microsoft page. NSM's page (https://nsm.no/aktuelt/nsm-deler-tiltak-mot-sarbarhet-i-azure-api-management) never says 'Classic' and gives no remediation date: it says 'Nå skal sårbarheten være lukket' and that 'V2 eller Consumption tier ... er ikke sårbar'. The Classic scope and the 2026-11-18/19 dates come from SecurityWeek's quotation of Microsoft's customer notice. Reword so each basis carries its source, for example: it fits the exposure NSM reported (secrets and named values in APIM, v2 and Consumption not vulnerable) and the 2026-11-19 closure Microsoft's notice gave SecurityWeek, with the NSM and SecurityWeek citations attached.
  class: attribution

### F14 Quantifier without source

#5 · 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities · claim aeeb0cd3cc · "apply the hardening scripts from KB000129466 now on every such system reachable from untrusted networks"
  (low confidence) Mitel's advisory addresses all customers with the affected systems, with untrusted-network exposure as the priority: 'Partners and customers with MiCollab and MiVB SVI systems, particularly for systems accessible from untrusted networks, should apply the available mitigations to reduce exposure to exploitation without delay'. The takeaway narrows this to systems reachable from untrusted networks only, while the Exposure line says 'above all', which keeps the others in. Phrase it as every affected system, those reachable from untrusted networks first.
  class: scope

#6 · 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities · claim abf7cb5723 · "on every MiCollab 10.3 (10.3.0.18) or earlier and MiVB SVI R2.1.0.9-2 or earlier system that is reachable from untrusted networks"
  (low confidence) Same narrowing as the takeaway: the Mitel page says 'Partners and customers with MiCollab and MiVB SVI systems, particularly for systems accessible from untrusted networks, should apply the available mitigations', so 'particularly' prioritises rather than limits. Reword to every affected system, starting with those reachable from untrusted networks.
  class: scope

### Verdict

NEEDS_FIXES (truth: 1, editorial: 1, advisory: 4)

Coverage: no missed angle found (shard s3 reads two entries; whole-run checks 19 and 20 belong to shard s1)
Claims: 29 in scope, 29 with a verdict row (F13 1, F14 2, F3 1, ok 25)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-11-24/azure-api-management-classic-secrets-exposed-nsm-advisory
  claim_id: 3fb015b544
  url_or_quote: "Equinor reported its attack on 2026-11-17 and said on 2026-11-20 that it had been stopped ([Equinor, 2026-11-20](https://www.equinor.com/news/20261711-equinor-detected-cyber-attack))"
  summary: "The Equinor page's metadata prints date_published 2026-11-17 (JSON-LD datePublished) and date_modified 2026-11-20, and the page body opens 'Original news item, 17 November 2026, 18.55 CET'. The label and sources[].date carry the revision date 2026-11-20, three days off the publication date; the old sourcing_note sentence that explained this ('its citation carries the last update date') was deleted in this update, so it is now unexplained. The clause already names 2026-11-20 in prose as the stop update, so relabel the citation and sources[].date 2026-11-17."
- code: F13
  category: analytical-link-as-fact
  class: attribution
  entry: 2026-11-24/azure-api-management-classic-secrets-exposed-nsm-advisory
  claim_id: 26d145973c
  url_or_quote: "it matches the exposure NSM reported by the Classic-tier scope and the 2026-11-19 remediation date ([Microsoft, 2026-12-03](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-139934))"
  summary: "(low confidence) The sentence compares the Microsoft record with what NSM reported, but cites only the Microsoft page. NSM's page (https://nsm.no/aktuelt/nsm-deler-tiltak-mot-sarbarhet-i-azure-api-management) never says 'Classic' and gives no remediation date: it says 'Nå skal sårbarheten være lukket' and that 'V2 eller Consumption tier ... er ikke sårbar'. The Classic scope and the 2026-11-18/19 dates come from SecurityWeek's quotation of Microsoft's customer notice. Reword so each basis carries its source, for example: it fits the exposure NSM reported (secrets and named values in APIM, v2 and Consumption not vulnerable) and the 2026-11-19 closure Microsoft's notice gave SecurityWeek, with the NSM and SecurityWeek citations attached."
- code: F9
  category: surface-contradiction
  class: scope
  entry: 2026-11-24/azure-api-management-classic-secrets-exposed-nsm-advisory
  url_or_quote: "**Defender takeaway:** patching is not the end: treat every APIM instance as having lost the secrets it held, rotate them all and then hunt for their use"
  summary: "Supersession (check 10h): the new state says Microsoft tells only customers with exposed Classic instances to rotate ('For exposed instances, rotate credentials and secrets stored in APIM'; 'Azure API Management v2 and Consumption tiers are not affected', MSRC record), and the headline and actions[0] were narrowed to Classic and to exposure, but the takeaway still says 'every APIM instance' lost its secrets. The body also says v2 tiers are not affected. Scope the line to Classic instances and name the Microsoft exposure condition beside NSM's blanket rotation advice, with the MSRC citation."
- code: F11
  category: editorial-advisory
  class: date
  entry: 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities
  url_or_quote: "title: '... are actively exploited, no CVE ids, no update yet'; headline: 'Mitel MiCollab and MiVB SVI flaws exploited with no update; ...'"
  summary: "Delta 27 only half applied: the summary and body now carry 'as of 2026-12-04 ... still revision 1.0', but the title ('no update yet') and headline ('exploited with no update') still state a status that can change with no as-of date. The advisory page read fresh on 2026-12-04 still prints Revision 1.0, Last Updated 2026-12-02, so the text is true today; advisory only. Optional fix: 'no update as of 2026-12-04' in the title, or drop 'no update yet' from title and headline."
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities
  claim_id: aeeb0cd3cc
  url_or_quote: "apply the hardening scripts from KB000129466 now on every such system reachable from untrusted networks"
  summary: "(low confidence) Mitel's advisory addresses all customers with the affected systems, with untrusted-network exposure as the priority: 'Partners and customers with MiCollab and MiVB SVI systems, particularly for systems accessible from untrusted networks, should apply the available mitigations to reduce exposure to exploitation without delay'. The takeaway narrows this to systems reachable from untrusted networks only, while the Exposure line says 'above all', which keeps the others in. Phrase it as every affected system, those reachable from untrusted networks first."
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities
  claim_id: abf7cb5723
  url_or_quote: "on every MiCollab 10.3 (10.3.0.18) or earlier and MiVB SVI R2.1.0.9-2 or earlier system that is reachable from untrusted networks"
  summary: "(low confidence) Same narrowing as the takeaway: the Mitel page says 'Partners and customers with MiCollab and MiVB SVI systems, particularly for systems accessible from untrusted networks, should apply the available mitigations', so 'particularly' prioritises rather than limits. Reword to every affected system, starting with those reachable from untrusted networks."
```

## Retro

Scope file listed one MSRC extract for twelve claims, good; the Equinor label date mismatch was not in any claim passage and needed the page metadata read.
Defender takeaway and other unchanged labelled lines of an updated entry are outside the scope file, so supersession (10h) depends on the review file read; none
