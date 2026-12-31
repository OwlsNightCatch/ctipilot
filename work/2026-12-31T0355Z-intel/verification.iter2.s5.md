**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-31T05:42:59Z · ended_at=2026-12-31T05:50:18Z · duration_seconds=439

## Verification report: 2026-12-31T0355Z-intel (iter2.s5, role post-fix)

### Deltas

- 1 (XWiki Exposure): confirmed fixed; names the OpenID Connect flaw (CVE-2026-160938), matching GHSA-89rh.
- 16 (XWiki 16.10.18): confirmed fixed; the section attributes the three releases to the package tables, which both list them.
- 38 (DarkSword Deadtag sentence): wording matches ReconX's forgotten-tag row, but the sentence carries no page citation (F5).
- 39 (DarkSword iOS 26): confirmed fixed.
- 40 (DarkSword headline tense): tense fixed; the headline drops 'or scripts leading to it' (F3, low confidence).
- 41 (DarkSword date): confirmed fixed, sentence removed.
- 42 (DarkSword Detection): confirmed fixed; in-page frames and third-party scripts are named.
- 84 (US takeaway): confirmed fixed.
- 85 (Edge sentence): confirmed fixed; the Edge page, raw copy included, states no private-PKI exemption.
- 86 (BSI 18 December): confirmed fixed.
- 87 (Windows validation check): confirmed fixed; action and Exposure match BSI's wording.
- 141 (Blackboard integrations bound): confirmed fixed, section and record summary.
- 142 (Blackboard date label): confirmed fixed.
- 143 (Blackboard restore status): confirmed fixed in the section and actions[0]; the record summary still omits it (F11).

### F3 Citation does not support the claim

#2 · 2026-12-31/us-agencies-name-public-key-algorithms-to-migrate-first · claim 7727650833, f6818ce7a3 · ""Chrome stops trusting publicly rooted chains with a P-256 CA key from 15 March 2027" / summary "Windows removes P-256 roots on 23 February 2027, and Chrome and Edge stop trusting P-256 CA chains in March""
  Announced plans are stated as fixed. Chrome: "As of March 15, 2027, Chrome intends to stop trusting" (https://blog.google/security/keeping-https-connections-safe-in-chrome/). Microsoft: "The planned removal implementation timeline is as follows". Fix: "Chrome intends to stop trusting ..." in the Exposure line, and in the summary "Windows plans to remove trust in P-256 roots on 23 February 2027, and Chrome and Edge plan to stop trusting P-256 CA chains in March."
  class: modality

#4 · 2026-12-31/darksword-and-coruna-iphone-exploit-code-planted-on-more · claim 75f69d88ec · ""DarkSword takes iOS 18.4 to 18.7.2 and Coruna takes iOS 13 to 17.2.1 as soon as an infected page opens" (https://reconx.io/research/darksword-iphone-hack-infected-websites)"
  The "can" is dropped. The page says "DarkSword can attack an iPhone as soon as it opens an infected page" and "The version has to fit, and the attack can fail." Fix: "DarkSword (iOS 18.4 to 18.7.2) and Coruna (iOS 13 to 17.2.1) can attack as soon as an infected page opens".
  class: modality

#5 · 2026-12-31/darksword-and-coruna-iphone-exploit-code-planted-on-more · claim 6453d10806 · ""The malware waits for iPhones, so a check from a computer shows nothing" (https://reconx.io/research/darksword-iphone-hack-infected-websites)"
  Wider than the page: "a site owner who checks the page on a computer sees nothing wrong" is about looking at the page. The same page tells owners to search page source and every script file, and ReconX found the code that way. As written, a reader may think that inspecting from a workstation is useless, which undercuts the entry's own source and script check. Fix: "viewing the site on a computer shows nothing wrong".
  class: scope

#8 · 2026-12-31/darksword-and-coruna-iphone-exploit-code-planted-on-more · claim 376e363fbd · "headline: "DarkSword or Coruna iPhone exploit code found on over 2,000 sites; update iPhones, check scripts""
  (low confidence) The headline drops "or scripts leading to it", which the title, summary, body and ReconX all keep ("the malware or a script that leads to it on more than 2,000 websites"). Fix: "DarkSword or Coruna iPhone exploit links found on over 2,000 sites; update iPhones, check scripts".
  class: scope

### F5 Claims missing inline citation

#3 · 2026-12-31/us-agencies-name-public-key-algorithms-to-migrate-first · claim 6b65691994 · ""No attack is reported.""
  No cited page says this, and the sentence follows the paragraph's last citation. The pages say less or something else (BSI: "Eine akute Gefährdung ergibt sich aus den Veröffentlichungen nach derzeitiger Einschätzung nicht", already stated in the entry). Fix: delete the sentence.
  class: uncited

#7 · 2026-12-31/darksword-and-coruna-iphone-exploit-code-planted-on-more · claim 8ff3d4cf1a, 9d10984ea4 · ""ReconX does not know how the code got in or who runs it. One hiding place ReconX found, a re-registered expired script tag, is the route of the [Deadtag campaign](...).""
  Both sentences follow the paragraph's last citation and carry only an internal link. ReconX has both facts ("How the code got into the websites." / "Who runs the attacks" under What is still unknown; the "A forgotten tag" table row). Fix: end the paragraph with the ReconX citation.
  class: uncited

### F8 Needs more research

#1 · 2026-12-31/us-agencies-name-public-key-algorithms-to-migrate-first · ""**Defender takeaway:** treat 23 February 2027 as the certificate deadline" (https://www.bsi.bund.de/DE/Service-Navi/Presse/Alle-Meldungen-News/Meldungen/2026/KI-Modelle_Kryptografie_261215.html)"
  Misses the most urgent case on the cited BSI page: "Ein Fall mit dringlichem Handlungsbedarf ist Google Trust Services. Die Zertifizierungsstelle plant, ihre P-256-Zwischenzertifikate innerhalb von 90 Tagen nach der Ankündigung vom 3. Dezember 2026 zu widerrufen." That is a CA revocation, so it is not limited to Windows, Chrome or Edge, and it may come before 23 February. Google's notice (https://developers.google.com/public-key-infrastructure/updates/december2026-ecdsa-intermediate-revocation, read now): "plans to revoke its ECDSA intermediate Certificate Authorities (CAs) that use NIST P-256 keys in the near future ... should replace them as soon as possible". Fix: say in the takeaway or the action to replace certificates issued by GTS P-256 intermediates now (revocation within 90 days of 3 December), and others before 23 February. This can replace the takeaway's "treat 23 February 2027 as the certificate deadline".
  class: actions

#6 · 2026-12-31/darksword-and-coruna-iphone-exploit-code-planted-on-more · "actions[1] "Check your public websites' served pages for hidden off-screen frames, and every script they load" (https://reconx.io/research/darksword-iphone-hack-infected-websites)"
  The website compromise check leaves out two conditions the cited page gives for running it: "Look at files changed on 13 August, 26 August and 3 September 2026" (its largest waves), and "check the page again the way an iPhone sees it" (one listed site adds its frame only for iPhones and iPads). Without them a desktop fetch can pass an infected site. The page also gives "Search for your domain in ReconX Radar". Fix: replace the takeaway, which largely repeats actions[1], with "fetch pages as an iPhone would, and start with script files changed on 13 August, 26 August and 3 September".
  class: actions

### F11 Editorial / less-is-more flags

#9 · 2026-12-31/cve-2026-162357-and-two-9-6-flaws-ubiquiti-unifi-os · "cves[CVE-2026-162355] and cves[CVE-2026-162356]: affected: "as above""
  The site shows each cves[] record on its own, including on the CVE's entity page, where "as above" points at nothing. Fix: repeat "UniFi OS 6.1.12 and earlier; Express 7 5.2.17 and earlier; UniFi OS Server 6.0.24 and earlier" in both records.

#10 · 2026-12-28/blackboard-lms-unauthorised-access-to-some-customer · "updates[] 2026-12-31T04:48:33Z summary: "... technical integrations were not part of the vector.""
  The record summary states less than its section: it omits that the platform is restored for the vast majority and that customers not on the new SAML configuration still have steps to take, which is why actions changed. Add that sentence.

#11 · 2026-12-29/cve-2026-160819-and-cve-2026-160938-xwiki-guest-code · "updates[] 2026-12-31T04:50:55Z summary"
  The record summary omits the fixed releases the section states (16.10.18, 17.10.9, 18.4.0). Add them.

### Verdict

NEEDS_FIXES (truth: 3, editorial: 4, advisory: 4)

Coverage: No missed-angle pass: whole-run checks 19 and 20 belong to shard s1.
Claims: 61 in scope, 61 with a verdict row (F3 5, F5 3, ok 53)

### Findings summary (machine-readable)

```yaml
- code: F8
  category: needs-more-research
  class: actions
  entry: 2026-12-31/us-agencies-name-public-key-algorithms-to-migrate-first
  url_or_quote: '"**Defender takeaway:** treat 23 February 2027 as the certificate deadline" (https://www.bsi.bund.de/DE/Service-Navi/Presse/Alle-Meldungen-News/Meldungen/2026/KI-Modelle_Kryptografie_261215.html)'
  summary: 'Misses the most urgent case on the cited BSI page: "Ein Fall mit dringlichem Handlungsbedarf ist Google Trust Services. Die Zertifizierungsstelle plant, ihre P-256-Zwischenzertifikate innerhalb von 90 Tagen nach der Ankündigung vom 3. Dezember 2026 zu widerrufen." That is a CA revocation, so it is not limited to Windows, Chrome or Edge, and it may come before 23 February. Google''s notice (https://developers.google.com/public-key-infrastructure/updates/december2026-ecdsa-intermediate-revocation, read now): "plans to revoke its ECDSA intermediate Certificate Authorities (CAs) that use NIST P-256 keys in the near future ... should replace them as soon as possible". Fix: say in the takeaway or the action to replace certificates issued by GTS P-256 intermediates now (revocation within 90 days of 3 December), and others before 23 February. This can replace the takeaway''s "treat 23 February 2027 as the certificate deadline".'
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-31/us-agencies-name-public-key-algorithms-to-migrate-first
  claim_id: ["7727650833", "f6818ce7a3"]
  url_or_quote: '"Chrome stops trusting publicly rooted chains with a P-256 CA key from 15 March 2027" / summary "Windows removes P-256 roots on 23 February 2027, and Chrome and Edge stop trusting P-256 CA chains in March"'
  summary: 'Announced plans are stated as fixed. Chrome: "As of March 15, 2027, Chrome intends to stop trusting" (https://blog.google/security/keeping-https-connections-safe-in-chrome/). Microsoft: "The planned removal implementation timeline is as follows". Fix: "Chrome intends to stop trusting ..." in the Exposure line, and in the summary "Windows plans to remove trust in P-256 roots on 23 February 2027, and Chrome and Edge plan to stop trusting P-256 CA chains in March."'
- code: F5
  category: missing-citation
  class: uncited
  entry: 2026-12-31/us-agencies-name-public-key-algorithms-to-migrate-first
  claim_id: "6b65691994"
  url_or_quote: '"No attack is reported."'
  summary: 'No cited page says this, and the sentence follows the paragraph''s last citation. The pages say less or something else (BSI: "Eine akute Gefährdung ergibt sich aus den Veröffentlichungen nach derzeitiger Einschätzung nicht", already stated in the entry). Fix: delete the sentence.'
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-31/darksword-and-coruna-iphone-exploit-code-planted-on-more
  claim_id: "75f69d88ec"
  url_or_quote: '"DarkSword takes iOS 18.4 to 18.7.2 and Coruna takes iOS 13 to 17.2.1 as soon as an infected page opens" (https://reconx.io/research/darksword-iphone-hack-infected-websites)'
  summary: 'The "can" is dropped. The page says "DarkSword can attack an iPhone as soon as it opens an infected page" and "The version has to fit, and the attack can fail." Fix: "DarkSword (iOS 18.4 to 18.7.2) and Coruna (iOS 13 to 17.2.1) can attack as soon as an infected page opens".'
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-31/darksword-and-coruna-iphone-exploit-code-planted-on-more
  claim_id: "6453d10806"
  url_or_quote: '"The malware waits for iPhones, so a check from a computer shows nothing" (https://reconx.io/research/darksword-iphone-hack-infected-websites)'
  summary: 'Wider than the page: "a site owner who checks the page on a computer sees nothing wrong" is about looking at the page. The same page tells owners to search page source and every script file, and ReconX found the code that way. As written, a reader may think that inspecting from a workstation is useless, which undercuts the entry''s own source and script check. Fix: "viewing the site on a computer shows nothing wrong".'
- code: F8
  category: needs-more-research
  class: actions
  entry: 2026-12-31/darksword-and-coruna-iphone-exploit-code-planted-on-more
  url_or_quote: 'actions[1] "Check your public websites'' served pages for hidden off-screen frames, and every script they load" (https://reconx.io/research/darksword-iphone-hack-infected-websites)'
  summary: 'The website compromise check leaves out two conditions the cited page gives for running it: "Look at files changed on 13 August, 26 August and 3 September 2026" (its largest waves), and "check the page again the way an iPhone sees it" (one listed site adds its frame only for iPhones and iPads). Without them a desktop fetch can pass an infected site. The page also gives "Search for your domain in ReconX Radar". Fix: replace the takeaway, which largely repeats actions[1], with "fetch pages as an iPhone would, and start with script files changed on 13 August, 26 August and 3 September".'
- code: F5
  category: missing-citation
  class: uncited
  entry: 2026-12-31/darksword-and-coruna-iphone-exploit-code-planted-on-more
  claim_id: ["8ff3d4cf1a", "9d10984ea4"]
  url_or_quote: '"ReconX does not know how the code got in or who runs it. One hiding place ReconX found, a re-registered expired script tag, is the route of the [Deadtag campaign](...)."'
  summary: 'Both sentences follow the paragraph''s last citation and carry only an internal link. ReconX has both facts ("How the code got into the websites." / "Who runs the attacks" under What is still unknown; the "A forgotten tag" table row). Fix: end the paragraph with the ReconX citation.'
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-31/darksword-and-coruna-iphone-exploit-code-planted-on-more
  claim_id: "376e363fbd"
  url_or_quote: 'headline: "DarkSword or Coruna iPhone exploit code found on over 2,000 sites; update iPhones, check scripts"'
  summary: '(low confidence) The headline drops "or scripts leading to it", which the title, summary, body and ReconX all keep ("the malware or a script that leads to it on more than 2,000 websites"). Fix: "DarkSword or Coruna iPhone exploit links found on over 2,000 sites; update iPhones, check scripts".'
- code: F11
  category: editorial-advisory
  entry: 2026-12-31/cve-2026-162357-and-two-9-6-flaws-ubiquiti-unifi-os
  url_or_quote: 'cves[CVE-2026-162355] and cves[CVE-2026-162356]: affected: "as above"'
  summary: 'The site shows each cves[] record on its own, including on the CVE''s entity page, where "as above" points at nothing. Fix: repeat "UniFi OS 6.1.12 and earlier; Express 7 5.2.17 and earlier; UniFi OS Server 6.0.24 and earlier" in both records.'
- code: F11
  category: editorial-advisory
  entry: 2026-12-28/blackboard-lms-unauthorised-access-to-some-customer
  url_or_quote: 'updates[] 2026-12-31T04:48:33Z summary: "... technical integrations were not part of the vector."'
  summary: 'The record summary states less than its section: it omits that the platform is restored for the vast majority and that customers not on the new SAML configuration still have steps to take, which is why actions changed. Add that sentence.'
- code: F11
  category: editorial-advisory
  entry: 2026-12-29/cve-2026-160819-and-cve-2026-160938-xwiki-guest-code
  url_or_quote: 'updates[] 2026-12-31T04:50:55Z summary'
  summary: 'The record summary omits the fixed releases the section states (16.10.18, 17.10.9, 18.4.0). Add them.'
```

## Retro

Costliest read: the ReconX page (42 KB), about a fifth of it an identifier table no claim needs.
community.ui.com is a script shell and the jina credit is exhausted, so Ubiquiti's bulletin 075 could not be read on any rung tried.
Change: none for the scope file.
