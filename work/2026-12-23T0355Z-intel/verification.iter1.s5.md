**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-23T04:39:55Z · ended_at=2026-12-23T04:45:52Z · duration_seconds=357

## Verification report: 2026-12-23T0355Z-intel (iter1.s5, role first)

### F3 Citation does not support the claim

#1 · 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code · claim 2988252202 · "summary: 'copying hashed account passwords and staff and board mailboxes' :: https://www.w3.org/blog/2026/security-incident-of-19-20-december-2026/"
  The page says 'a number of staff and board mailboxes were copied or read'. The summary drops both bounds ('a number of' and 'or read'), so it reads as every staff and board mailbox being copied. Write 'copying hashed account passwords and copying or reading a number of staff and board mailboxes'.
  class: scope

#2 · 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code · claim b41ee71438 · "registry incident:w3c-infrastructure-intrusion-2026-12: 'copied hashed account passwords and staff and board mailboxes'"
  Same defect on the registry record the entity page shows: the page says 'a number of staff and board mailboxes were copied or read'. Carry both bounds.
  class: scope

#3 · 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code · claim 381e5e6f5a · "body: 'staff and board mailboxes were copied or read'"
  The page says 'a number of staff and board mailboxes were copied or read'; the body drops 'a number of', which reads as all of them. Insert it.
  class: scope

#4 · 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code · claim 9d68b2ef31 · "headline: 'W3C: attackers entered through its HTML validator'"
  W3C reports one actor ('an attacker gained unauthorized access'; 'The attacker got in through a vulnerability'). The plural is not the source's and also disagrees with the summary and body. Write 'an attacker entered'.
  class: count

#5 · 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code · claim d2921d84ff · "Defender takeaway: 'upgrade, or keep the service away from untrusted clients and reject every other `schema` or `preset` value in query strings and POST bodies'"
  The advisory gives these as alternatives: 'either don't expose the checker service to untrusted clients, or have a reverse proxy in front of it reject every request whose schema or preset parameter is non-empty and isn't exactly one of the values in the presets file'. The entry joins them with 'and' and 'every other' has no antecedent in the sentence. Write 'upgrade; until then, either keep the service away from untrusted clients or have a reverse proxy reject every schema or preset value not in the presets file, in query strings and POST bodies'.
  class: modality

#6 · 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code · claim 03ada9b9f4 · "actions[0]: 'Find every Nu HTML Checker run as a web service ... and rotate every credential the checker's service user could read.' / 'other than the built-in presets'"
  The advisory asks for rotation only under 'If you run a public instance' / 'Treat a server that's been reachable this way as possibly compromised'; the action orders it for every web instance, internal ones included. It also says 'built-in presets' where the workaround allows 'exactly one of the values in the presets file'. Limit rotation and the log check to instances reachable by untrusted clients and say 'presets file'.
  class: scope

#7 · 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code · claim 43f2f1d75f · "Exposure: 'for example for accessibility or markup validation in public web teams or build pipelines' :: https://github.com/validator/validator/security/advisories/GHSA-h42g-x9f9-rgvr"
  The advisory (fresh read) names no accessibility use, public web teams or build pipelines; the illustration sits inside a clause cited to it. Cut it, or move it outside the cited clause and phrase it as the brief's own assessment.
  class: scope

#11 · 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack · claim e4a7d4d4f0 · "body: 'CCB says the research also finds a flaw in session control, so Strict mode does not remove the risk on unpatched firmware' :: https://ccb.belgium.be/advisories/warning-six-new-danfoss-vulnerabilities-refrigeration-controllers-risk-immediate-action"
  CCB (fresh read) says 'strict mode does not eliminate the risk' with no 'on unpatched firmware' (the word appears nowhere); it wrote on 12 November when no patch existed. This fire added the qualifier, which tells a reader CCB considers patched firmware plus Strict mode safe. Neither CCB nor Danfoss says 5.5.2 closes the session-control flaw by name. Drop the qualifier and date the statement, e.g. 'CCB, writing before any fix on 12 November, said ... Strict mode does not remove the risk'.
  class: scope

#12 · 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack · claim 5558ad5f32 · "body: 'Midnight Blue says it registered them together as CVE-2026-129713' :: https://www.midnightblue.nl/blog/multiple-rce-danfoss-aksm800a"
  (low confidence) The page says 'These vulnerabilities have been collectively registered as CVE-2026-129713, also acknowledged by Danfoss' in the passive; it does not say Midnight Blue registered them. The same wording is in the summary and the record summary ('the id under which Midnight Blue registered its ...'). Write 'Midnight Blue says they are registered together as'.
  class: attribution

#15 · 2026-12-12/czech-interior-ministry-shuts-down-its-network-after · claim b8196c23fd · "record 2026-12-23 summary: 'an intrusion that ran from October 2023 to February 2025'"
  Lupa gives October 2023 as the start and says the attacker moved undetected until February 2025, with presence confirmed only in June 2025 (access 'at least 17 months'), so February 2025 is when indications first appeared, not the end. The section says 'ran undetected until February 2025'; make the record say the same.
  class: date

### F8 Needs more research

#9 · 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code · "https://www.w3.org/blog/2026/security-incident-of-19-20-december-2026/ :: 'Internal databases, including member and participant records' / 'Watch for phishing. Messages may quote real W3C conversations.'"
  The entry omits that member and participant records were exposed and that W3C warns of phishing quoting real conversations and of bank-detail or urgent-payment requests; these are what affect outside organisations (public-sector staff in W3C groups included) and the entry only tells account holders to change passwords. Add one sentence to the body or takeaway.

### F9 Surface contradiction

#16 · 2026-12-12/czech-interior-ministry-shuts-down-its-network-after · "section 2026-12-23: 'The government dismissed NÚKIB director Lukáš Kintr on 2026-12-21 ... Kintr says he warned ... insufficiently separated' :: https://www.ceskenoviny.cz/zpravy/kyberutok-na-vnitro-nebyl-podle-babise-hlavnim-duvodem-odvolani-kintra/2918793"
  The cited CTK page's headline and first paragraph say the attack was not the main reason for the dismissal: PM Babiš says they differed on how the office should work ('Nedávný kybernetický útok na ministerstvo vnitra nebyl hlavním důvodem'), and Interior Minister Metnar answers Kintr that the current leadership did work on network segmentation. The section omits both, so it reads as a dismissal over the attack. Add the stated reason and Metnar's answer (the page also says the government will appoint Krejčí permanently, not only 'meanwhile').

### F11 Editorial / less-is-more flags

#10 · 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code · claim 64811d5552 · "techniques: [T1190, T1552.001, T1552.004, T1021.004, T1114.002]"
  W3C states the attacker 'used it to run commands on the servers' (T1059) and took over accounts it later locked (T1078), neither mapped; T1114.002 (remote collection) is more specific than 'copied or read'. Add T1059 and T1078 and consider T1114.
  class: scope

#13 · 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack · claim fc3f2e465c · "main analysis and Defender takeaway: 'Danfoss's advisory lists as fixed in AK-SM 8xxA software 5.5.2 (Danfoss, 2026-11-20)' / 'which Danfoss says fixes CVE-2026-129713'"
  The fix appeared in the 22 December revision but both main-text clauses carry only the 2026-11-20 label, which reads as a November fix (the 2026-12-20 section says no fix was then confirmed). Name the revision in the clause ('revised 22 December').
  class: revision

#14 · 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack · claim de767da022 · "actions[1]: 'On every such controller that was reachable from the internet, ... and update the AK-SM 800A to software 5.5.2'"
  The newly added update step sits under 'every such controller that was reachable from the internet', so AK-SM 800A units never exposed are not told to patch; the takeaway says update the AK-SM 800A without that condition. Make the update step apply to every AK-SM 800A.
  class: actions

#17 · 2026-12-12/czech-interior-ministry-shuts-down-its-network-after · "techniques: [T1190]"
  The fire's section states the attack came through an outside organisation's application placed in police infrastructure and used an old account (Lupa: 'Využit byl účet'): T1078 (valid accounts) and arguably T1199 (trusted relationship) are described but unmapped, while T1190 rests only on the unconfirmed Deník N claim. The same section's three-month log gap and continued use of compromised infrastructure are transferable lessons the takeaway does not carry.

### F17 Classification missing or inconsistent

#8 · 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code · claim 64811d5552 · "classification: {reliability: A, credibility: 2}; primary source W3C's own post on the intrusion into its infrastructure"
  The primary is a victim's statement about an intrusion into its own systems, which the profile rates B, not A ('A on a victim's statement about an intrusion into its own systems, which is B'). Set reliability B.

### Verdict

NEEDS_FIXES (truth: 9, editorial: 3, advisory: 5)

Coverage: no missed angle found in this shard's three entries (checks 19 and 20 belong to shard s1)
Claims: 37 in scope, 37 with a verdict row (F17 1, F3 10, ok 26)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code
  claim_id: "2988252202"
  url_or_quote: "summary: 'copying hashed account passwords and staff and board mailboxes' :: https://www.w3.org/blog/2026/security-incident-of-19-20-december-2026/"
  summary: "The page says 'a number of staff and board mailboxes were copied or read'. The summary drops both bounds ('a number of' and 'or read'), so it reads as every staff and board mailbox being copied. Write 'copying hashed account passwords and copying or reading a number of staff and board mailboxes'."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code
  claim_id: "b41ee71438"
  url_or_quote: "registry incident:w3c-infrastructure-intrusion-2026-12: 'copied hashed account passwords and staff and board mailboxes'"
  summary: "Same defect on the registry record the entity page shows: the page says 'a number of staff and board mailboxes were copied or read'. Carry both bounds."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code
  claim_id: "381e5e6f5a"
  url_or_quote: "body: 'staff and board mailboxes were copied or read'"
  summary: "The page says 'a number of staff and board mailboxes were copied or read'; the body drops 'a number of', which reads as all of them. Insert it."
- code: F3
  category: claim-not-supported
  class: count
  entry: 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code
  claim_id: "9d68b2ef31"
  url_or_quote: "headline: 'W3C: attackers entered through its HTML validator'"
  summary: "W3C reports one actor ('an attacker gained unauthorized access'; 'The attacker got in through a vulnerability'). The plural is not the source's and also disagrees with the summary and body. Write 'an attacker entered'."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code
  claim_id: "d2921d84ff"
  url_or_quote: "Defender takeaway: 'upgrade, or keep the service away from untrusted clients and reject every other `schema` or `preset` value in query strings and POST bodies'"
  summary: "The advisory gives these as alternatives: 'either don't expose the checker service to untrusted clients, or have a reverse proxy in front of it reject every request whose schema or preset parameter is non-empty and isn't exactly one of the values in the presets file'. The entry joins them with 'and' and 'every other' has no antecedent in the sentence. Write 'upgrade; until then, either keep the service away from untrusted clients or have a reverse proxy reject every schema or preset value not in the presets file, in query strings and POST bodies'."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code
  claim_id: "03ada9b9f4"
  url_or_quote: "actions[0]: 'Find every Nu HTML Checker run as a web service ... and rotate every credential the checker's service user could read.' / 'other than the built-in presets'"
  summary: "The advisory asks for rotation only under 'If you run a public instance' / 'Treat a server that's been reachable this way as possibly compromised'; the action orders it for every web instance, internal ones included. It also says 'built-in presets' where the workaround allows 'exactly one of the values in the presets file'. Limit rotation and the log check to instances reachable by untrusted clients and say 'presets file'."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code
  claim_id: "43f2f1d75f"
  url_or_quote: "Exposure: 'for example for accessibility or markup validation in public web teams or build pipelines' :: https://github.com/validator/validator/security/advisories/GHSA-h42g-x9f9-rgvr"
  summary: "The advisory (fresh read) names no accessibility use, public web teams or build pipelines; the illustration sits inside a clause cited to it. Cut it, or move it outside the cited clause and phrase it as the brief's own assessment."
- code: F17
  category: classification
  entry: 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code
  claim_id: "64811d5552"
  url_or_quote: "classification: {reliability: A, credibility: 2}; primary source W3C's own post on the intrusion into its infrastructure"
  summary: "The primary is a victim's statement about an intrusion into its own systems, which the profile rates B, not A ('A on a victim's statement about an intrusion into its own systems, which is B'). Set reliability B."
- code: F8
  category: needs-more-research
  entry: 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code
  url_or_quote: "https://www.w3.org/blog/2026/security-incident-of-19-20-december-2026/ :: 'Internal databases, including member and participant records' / 'Watch for phishing. Messages may quote real W3C conversations.'"
  summary: "The entry omits that member and participant records were exposed and that W3C warns of phishing quoting real conversations and of bank-detail or urgent-payment requests; these are what affect outside organisations (public-sector staff in W3C groups included) and the entry only tells account holders to change passwords. Add one sentence to the body or takeaway."
- code: F11
  category: editorial-advisory
  class: scope
  entry: 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code
  claim_id: "64811d5552"
  url_or_quote: "techniques: [T1190, T1552.001, T1552.004, T1021.004, T1114.002]"
  summary: "W3C states the attacker 'used it to run commands on the servers' (T1059) and took over accounts it later locked (T1078), neither mapped; T1114.002 (remote collection) is more specific than 'copied or read'. Add T1059 and T1078 and consider T1114."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack
  claim_id: "e4a7d4d4f0"
  url_or_quote: "body: 'CCB says the research also finds a flaw in session control, so Strict mode does not remove the risk on unpatched firmware' :: https://ccb.belgium.be/advisories/warning-six-new-danfoss-vulnerabilities-refrigeration-controllers-risk-immediate-action"
  summary: "CCB (fresh read) says 'strict mode does not eliminate the risk' with no 'on unpatched firmware' (the word appears nowhere); it wrote on 12 November when no patch existed. This fire added the qualifier, which tells a reader CCB considers patched firmware plus Strict mode safe. Neither CCB nor Danfoss says 5.5.2 closes the session-control flaw by name. Drop the qualifier and date the statement, e.g. 'CCB, writing before any fix on 12 November, said ... Strict mode does not remove the risk'."
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack
  claim_id: "5558ad5f32"
  url_or_quote: "body: 'Midnight Blue says it registered them together as CVE-2026-129713' :: https://www.midnightblue.nl/blog/multiple-rce-danfoss-aksm800a"
  summary: "(low confidence) The page says 'These vulnerabilities have been collectively registered as CVE-2026-129713, also acknowledged by Danfoss' in the passive; it does not say Midnight Blue registered them. The same wording is in the summary and the record summary ('the id under which Midnight Blue registered its ...'). Write 'Midnight Blue says they are registered together as'."
- code: F11
  category: editorial-advisory
  class: revision
  entry: 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack
  claim_id: "fc3f2e465c"
  url_or_quote: "main analysis and Defender takeaway: 'Danfoss's advisory lists as fixed in AK-SM 8xxA software 5.5.2 (Danfoss, 2026-11-20)' / 'which Danfoss says fixes CVE-2026-129713'"
  summary: "The fix appeared in the 22 December revision but both main-text clauses carry only the 2026-11-20 label, which reads as a November fix (the 2026-12-20 section says no fix was then confirmed). Name the revision in the clause ('revised 22 December')."
- code: F11
  category: editorial-advisory
  class: actions
  entry: 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack
  claim_id: "de767da022"
  url_or_quote: "actions[1]: 'On every such controller that was reachable from the internet, ... and update the AK-SM 800A to software 5.5.2'"
  summary: "The newly added update step sits under 'every such controller that was reachable from the internet', so AK-SM 800A units never exposed are not told to patch; the takeaway says update the AK-SM 800A without that condition. Make the update step apply to every AK-SM 800A."
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-12-12/czech-interior-ministry-shuts-down-its-network-after
  claim_id: "b8196c23fd"
  url_or_quote: "record 2026-12-23 summary: 'an intrusion that ran from October 2023 to February 2025'"
  summary: "Lupa gives October 2023 as the start and says the attacker moved undetected until February 2025, with presence confirmed only in June 2025 (access 'at least 17 months'), so February 2025 is when indications first appeared, not the end. The section says 'ran undetected until February 2025'; make the record say the same."
- code: F9
  category: surface-contradiction
  entry: 2026-12-12/czech-interior-ministry-shuts-down-its-network-after
  url_or_quote: "section 2026-12-23: 'The government dismissed NÚKIB director Lukáš Kintr on 2026-12-21 ... Kintr says he warned ... insufficiently separated' :: https://www.ceskenoviny.cz/zpravy/kyberutok-na-vnitro-nebyl-podle-babise-hlavnim-duvodem-odvolani-kintra/2918793"
  summary: "The cited CTK page's headline and first paragraph say the attack was not the main reason for the dismissal: PM Babiš says they differed on how the office should work ('Nedávný kybernetický útok na ministerstvo vnitra nebyl hlavním důvodem'), and Interior Minister Metnar answers Kintr that the current leadership did work on network segmentation. The section omits both, so it reads as a dismissal over the attack. Add the stated reason and Metnar's answer (the page also says the government will appoint Krejčí permanently, not only 'meanwhile')."
- code: F11
  category: editorial-advisory
  entry: 2026-12-12/czech-interior-ministry-shuts-down-its-network-after
  url_or_quote: "techniques: [T1190]"
  summary: "The fire's section states the attack came through an outside organisation's application placed in police infrastructure and used an old account (Lupa: 'Využit byl účet'): T1078 (valid accounts) and arguably T1199 (trusted relationship) are described but unmapped, while T1190 rests only on the unconfirmed Deník N claim. The same section's three-month log gap and continued use of compromised infrastructure are transferable lessons the takeaway does not carry."
```

## Retro

Cost most: reading the Midnight Blue post for the session-control and registration wording; the scope passages did not reach it, so two greps of the raw page were needed.
A cheaper next pass: add to the pages block the raw-page sentence that holds the registration or attribution verb for attribution-tagged claims.
