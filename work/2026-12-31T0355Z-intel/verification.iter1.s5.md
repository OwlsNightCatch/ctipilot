**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-31T05:08:08Z · ended_at=2026-12-31T05:17:06Z · duration_seconds=538

## Verification report: 2026-12-31T0355Z-intel (iter1.s5, role first)

### F3 Citation does not support the claim

#1 · 2026-12-29/ansible-galaxy-compromised-through-a-zero-day · claim f38f875337 · ""The Ansible Community says it took the site offline, rotated credentials and invalidated all Galaxy sessions" (https://forum.ansible.com/t/galaxy-ansible-com-currently-down/47041)"
  The cited post, as revised 30 December, says neither that the site was taken offline nor that credentials were rotated: "During Ansible Community Galaxy service unavailability, we took the following security actions: Invalidated all Web UI sessions. Invalidated all sessions used by the GalaxyNG GitHub App. [...] Invalidated all GALAXY_TOKENS." Those two statements come from the earlier revision. Fix: cite Lava Security 29 December (https://lava.security/blog/ansible-galaxy-zero-day-breach: "said credentials had been rotated and all Galaxy sessions invalidated"; "Galaxy has been offline since") or drop them.
  class: revision

#2 · 2026-12-29/ansible-galaxy-compromised-through-a-zero-day · claim e0266a2dda · ""Keep CI and repository caches that synced from Galaxy without purging or re-syncing them until you have compared their content with a source outside Galaxy" (https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure)"
  The page states no such release condition. It says "Preserve evidence. Keep CI caches, Artifactory or Nexus remotes and private Automation Hub caches that synced from Galaxy. Do not purge or re-sync them yet." A comparison against an outside source is its verification step (Step 2), not permission to purge evidence. Fix: "Keep ... as evidence and do not purge or re-sync them yet", and keep the outside-source comparison as a separate sentence.
  class: modality

#6 · 2026-12-29/ansible-galaxy-compromised-through-a-zero-day · claim 9db5a6248d · "change line: "Galaxy is back with uploads off and all tokens invalidated: issue new publishing tokens; the team found no tampered artifacts.""
  Wider than the section and the page: the forum invalidated sessions and "all GALAXY_TOKENS" only, while the same section reports that public import logs exposed 62 GitHub tokens. "All tokens invalidated" tells a reader those are dead too. Fix: "all Galaxy API tokens invalidated".
  class: scope

#8 · 2026-12-31/us-agencies-name-public-key-algorithms-to-migrate-first · claim cdad469962 · ""**Defender takeaway:** treat the TLS date as fixed, DSA and IKE groups 22 to 24 as the immediate migration, and P-256 and Ed25519 keys as planned work.""
  "Planned work" drops the urgency the cited pages put on these curves: NSA says "Elliptic curve cryptography should be quickly transitioned" on an accelerated timeline, NIST says P-256 and Ed25519 are deprecated and "recommends migrating off these curves now", BSI says replace 256-bit curves "zeitnah". "The TLS date" also has two referents (23 February, 15 March), and Microsoft calls its timeline "planned". Fix: "name 23 February 2027 as the certificate deadline; start moving off P-256 and Ed25519 now".
  class: modality

#9 · 2026-12-31/us-agencies-name-public-key-algorithms-to-migrate-first · claim 6483f8c436 · ""Edge does the same, including WebView2 apps" (https://blogs.windows.com/msedgedev/2026/12/04/post-quantum-certificate-changes-coming-to-microsoft-edge/)"
  "The same" follows Chrome's sentence, so it carries the exemption "locally trusted private PKIs are not blocked" over to Edge. The Edge post states no such exemption and says "Edge will stop trusting any site certificate that chains to a CA with an ECDSA P-256 key". A team with an internal P-256 CA could wrongly assume Edge is unaffected. Fix: "Edge stops trusting P-256 CA chains from the same date, including in WebView2 apps; its post states no private-PKI exemption."
  class: scope

#10 · 2026-12-31/us-agencies-name-public-key-algorithms-to-migrate-first · claim eb82a3677c · ""BSI advises replacing 256-bit curves and sees no acute danger ([BSI, 2026-12-15])""
  The 256-bit replacement advice is not in the 15 December text: it sits under "Update vom 18. Dezember 2026" on the page. The clause names no revision, so it dates the advice to 15 December. Fix: "BSI's 18 December update advises replacing 256-bit curves ...".
  class: revision

#12 · 2026-12-31/ncsc-nl-ai-tool-probing-of-account-onboarding-apis-at-dutch · claim f9ee831631 · ""Attackers use AI tools such as [ARTEX] to register customer accounts through APIs, skip onboarding steps through a hidden function and probe systems.""
  Attempts are stated as done: NCSC-NL says "aanvallers proberen met behulp van AI-tools zoals ARTEX nieuwe klantaccounts te registreren, onboardingflows te omzeilen en systemen te verkennen" and "In veel gevallen zijn de aanvallen niet succesvol". Fix: "Attackers try to ... ; NCSC-NL says many attempts fail."
  class: modality

#13 · 2026-12-31/ncsc-nl-ai-tool-probing-of-account-onboarding-apis-at-dutch · claim 12aa3d08bd · ""Municipalities found other ways to pay" (https://www.binnenlandsbestuur.nl/financien/liveblog-bng-bank-ook-woensdag-nog-geen-herstel-verwacht)"
  The page is narrower and hedged: "Inmiddels hebben veel gemeenten een manier gevonden om het geld toch over te kunnen maken, zo lijkt het" and "Veel gemeenten melden inmiddels een oplossing te hebben gevonden". Fix: "Many municipalities report having found other ways to pay."
  class: scope

#19 · 2026-12-31/mobiliar-raises-data-exposure-to-nearly-700-000-customers · claim 6cac882ee4 · ""names, customer numbers and e-mail addresses could be viewed, in some cases also contract and claims documents""
  (low confidence) The page bounds this "nach aktuellem Kenntnisstand" (as far as currently known). "The insurer now says" carries the date but not that the scope is provisional, after the count already rose from 10,000 to 700,000. Fix: add "on current knowledge".
  class: modality

### F4 Unsupported / hallucinated facts

#4 · 2026-12-29/ansible-galaxy-compromised-through-a-zero-day · ""dates the attack to 7 December and is withholding technical details while it coordinates with Red Hat ([Lava Security, 2026-12-28])""
  False now, and disproved by the source this fire added: Lava published "Ansible Galaxy Registry Breach: Full Technical Details" on 29 December, and the cited 28 December post itself carries "Update, December 29: We've published the full technical details of this attack". Fix: replace "is withholding technical details ..." with "published full technical details on 29 December" (cite the 29 December post) or cut the clause.
  class: revision

#5 · 2026-12-29/ansible-galaxy-compromised-through-a-zero-day · "title: "Ansible Galaxy compromised through a zero-day; the collection registry is offline""
  Superseded by this fire's own section and summary ("downloads work, uploads are off" since 30 December). The forum post says "Collection and role downloads are enabled". The most read field still states a falsehood. Fix: retitle (for example "... the registry is back with uploads disabled") and add title to the record's fields.
  class: revision

#18 · 2026-12-31/mobiliar-raises-data-exposure-to-nearly-700-000-customers · claim f64e5053fd · "techniques: [T1190]"
  (low confidence) Neither cited page states a flaw or exploitation: cash.ch reports "ungewöhnliche Zugriffe auf eine technische Schnittstelle zur Kundenidentifikation", SRF names no method. Netzwoche of 11 December (https://www.netzwoche.ch/news/2026-12-11/mobiliar-sperrt-kundenportal-und-app-nach-cyberangriff, not cited) reports the restriction lasting until the "Sicherheitslücke" is closed. Cite it or drop T1190.

### F8 Needs more research

#11 · 2026-12-31/us-agencies-name-public-key-algorithms-to-migrate-first · "action: "Inventory every public TLS chain, root included, for ECDSA P-256 CA keys" / headline: "Check public TLS chains ...""
  Misses who else is exposed. The cited BSI page tells Windows IT and application owners to check whether applications rely on Windows for certificate validation and need a path to a public P-256 root ("Windows IT- und Anwendungsverantwortliche sollten schnellstmöglich prüfen, ob Anwendungen ... einen Pfad zu einer öffentlichen P-256-Root-CA benötigen"). The Microsoft removal hits Windows clients and apps, not only your own servers' chains. Fix: extend the action or the Exposure line with that check.

#14 · 2026-12-31/ncsc-nl-ai-tool-probing-of-account-onboarding-apis-at-dutch · ""**Detection:** registration and onboarding endpoint logs for bursts per IP address or device, accounts created without a valid identity check, and temporary e-mail accounts""
  Drops the one distinctive sign on the cited NCSC-NL page: "Soms worden e-mailadressen met daarin namen van medewerkers met vakspecifieke kennis gebruikt (bijv. naam met een cijfer erachter)", that is, sign-ups with addresses built from names of staff with specialist knowledge, often followed by a digit. A defender can match this against staff names. Add it to the Detection line.

#20 · 2026-12-25/cve-2026-126983-windows-smb-signing-nonce-reuse-with-no · ""Debian has a bookworm fix for the Samba side of this flaw, samba 2:4.17.12+dfsg-0+deb12u5" / actions[1] "(Debian bookworm 2:4.17.12+dfsg-0+deb12u5)""
  The cited Debian tracker page also lists the trixie fix, "samba | source | trixie | 2:4.22.11+dfsg-0+deb13u2 | DSA-6701-1". A Debian 13 admin reading only bookworm and upstream 4.25.3, 4.24.10, 4.23.14 cannot tell that the 4.22 package is fixed. Add the trixie version to the action, cves[].fixed and the section.
  class: version

### F10 Missed angles

#3 · 2026-12-29/ansible-galaxy-compromised-through-a-zero-day · "cut by this fire: "and do not re-download from Galaxy until Red Hat says which versions, if any, were affected""
  The sentence is still true on the cited page (read fresh): "Do not re-download from Galaxy when it returns until Red Hat publishes which versions, if any, were affected. Keep using the copies you already have." Galaxy has now returned with downloads enabled, Red Hat has published no list on that page, and nothing in the entry says what replaces the advice. Fix: restore it, attributed to StepSecurity, beside the Community no-tampering finding. Suggested query: "Red Hat Ansible Galaxy affected collection versions statement".

### F11 Editorial / less-is-more flags

#7 · 2026-12-29/ansible-galaxy-compromised-through-a-zero-day · "record summary: "Galaxy has been in limited functionality since 30 December 2026: [...] saw no corruption or tampering in any artifact.""
  The record summary states less than its section, which also reports Lava's finding that import logs exposed 31 Galaxy tokens and 62 GitHub tokens. Add that sentence to the summary.

#15 · 2026-12-31/ncsc-nl-ai-tool-probing-of-account-onboarding-apis-at-dutch · "regions: [europe, switzerland]"
  No cited page and no sentence of the entry names Switzerland. NCSC-NL says other sectors without naming a country. Drop "switzerland" unless the tag is meant as constituency relevance.

#16 · 2026-12-31/ncsc-nl-ai-tool-probing-of-account-onboarding-apis-at-dutch · "references: "2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net""
  Neither the body nor any cited page connects the Dutch activity to NemesIIS or CVE-2026-142748: the only shared element is the ARTEX tool. A related link suggests a connection nobody states. Drop it and keep the ARTEX reference.

#17 · 2026-12-31/mobiliar-raises-data-exposure-to-nearly-700-000-customers · "sourcing_note: "Both reports relay Mobiliar's own release, which no transport could read.""
  "No transport could read" is fetch workflow language in a reader-facing field. Fix: "Both reports rest on Mobiliar's own statements. The company release itself was not available."

### Verdict

NEEDS_FIXES (truth: 10, editorial: 4, advisory: 6)

Coverage: 1 F10 finding (a still-true sentence this fire cut from the Ansible Galaxy entry); whole-run coverage belongs to shard s1.
Claims: 54 in scope, 54 with a verdict row (F3 9, F4 1, ok 44)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: revision
  entry: 2026-12-29/ansible-galaxy-compromised-through-a-zero-day
  claim_id: f38f875337
  url_or_quote: '"The Ansible Community says it took the site offline, rotated credentials and invalidated all Galaxy sessions" (https://forum.ansible.com/t/galaxy-ansible-com-currently-down/47041)'
  summary: 'The cited post, as revised 30 December, says neither that the site was taken offline nor that credentials were rotated: "During Ansible Community Galaxy service unavailability, we took the following security actions: Invalidated all Web UI sessions. Invalidated all sessions used by the GalaxyNG GitHub App. [...] Invalidated all GALAXY_TOKENS." Those two statements come from the earlier revision. Fix: cite Lava Security 29 December (https://lava.security/blog/ansible-galaxy-zero-day-breach: "said credentials had been rotated and all Galaxy sessions invalidated"; "Galaxy has been offline since") or drop them.'
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-29/ansible-galaxy-compromised-through-a-zero-day
  claim_id: e0266a2dda
  url_or_quote: '"Keep CI and repository caches that synced from Galaxy without purging or re-syncing them until you have compared their content with a source outside Galaxy" (https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure)'
  summary: 'The page states no such release condition. It says "Preserve evidence. Keep CI caches, Artifactory or Nexus remotes and private Automation Hub caches that synced from Galaxy. Do not purge or re-sync them yet." A comparison against an outside source is its verification step (Step 2), not permission to purge evidence. Fix: "Keep ... as evidence and do not purge or re-sync them yet", and keep the outside-source comparison as a separate sentence.'
- code: F10
  category: missed-angle
  entry: 2026-12-29/ansible-galaxy-compromised-through-a-zero-day
  url_or_quote: 'cut by this fire: "and do not re-download from Galaxy until Red Hat says which versions, if any, were affected"'
  summary: 'The sentence is still true on the cited page (read fresh): "Do not re-download from Galaxy when it returns until Red Hat publishes which versions, if any, were affected. Keep using the copies you already have." Galaxy has now returned with downloads enabled, Red Hat has published no list on that page, and nothing in the entry says what replaces the advice. Fix: restore it, attributed to StepSecurity, beside the Community no-tampering finding. Suggested query: "Red Hat Ansible Galaxy affected collection versions statement".'
- code: F4
  category: hallucinated-fact
  class: revision
  entry: 2026-12-29/ansible-galaxy-compromised-through-a-zero-day
  url_or_quote: '"dates the attack to 7 December and is withholding technical details while it coordinates with Red Hat ([Lava Security, 2026-12-28])"'
  summary: 'False now, and disproved by the source this fire added: Lava published "Ansible Galaxy Registry Breach: Full Technical Details" on 29 December, and the cited 28 December post itself carries "Update, December 29: We''ve published the full technical details of this attack". Fix: replace "is withholding technical details ..." with "published full technical details on 29 December" (cite the 29 December post) or cut the clause.'
- code: F4
  category: hallucinated-fact
  class: revision
  entry: 2026-12-29/ansible-galaxy-compromised-through-a-zero-day
  url_or_quote: 'title: "Ansible Galaxy compromised through a zero-day; the collection registry is offline"'
  summary: 'Superseded by this fire''s own section and summary ("downloads work, uploads are off" since 30 December). The forum post says "Collection and role downloads are enabled". The most read field still states a falsehood. Fix: retitle (for example "... the registry is back with uploads disabled") and add title to the record''s fields.'
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-29/ansible-galaxy-compromised-through-a-zero-day
  claim_id: 9db5a6248d
  url_or_quote: 'change line: "Galaxy is back with uploads off and all tokens invalidated: issue new publishing tokens; the team found no tampered artifacts."'
  summary: 'Wider than the section and the page: the forum invalidated sessions and "all GALAXY_TOKENS" only, while the same section reports that public import logs exposed 62 GitHub tokens. "All tokens invalidated" tells a reader those are dead too. Fix: "all Galaxy API tokens invalidated".'
- code: F11
  category: editorial-advisory
  entry: 2026-12-29/ansible-galaxy-compromised-through-a-zero-day
  url_or_quote: 'record summary: "Galaxy has been in limited functionality since 30 December 2026: [...] saw no corruption or tampering in any artifact."'
  summary: The record summary states less than its section, which also reports Lava's finding that import logs exposed 31 Galaxy tokens and 62 GitHub tokens. Add that sentence to the summary.
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-31/us-agencies-name-public-key-algorithms-to-migrate-first
  claim_id: cdad469962
  url_or_quote: '"**Defender takeaway:** treat the TLS date as fixed, DSA and IKE groups 22 to 24 as the immediate migration, and P-256 and Ed25519 keys as planned work."'
  summary: '"Planned work" drops the urgency the cited pages put on these curves: NSA says "Elliptic curve cryptography should be quickly transitioned" on an accelerated timeline, NIST says P-256 and Ed25519 are deprecated and "recommends migrating off these curves now", BSI says replace 256-bit curves "zeitnah". "The TLS date" also has two referents (23 February, 15 March), and Microsoft calls its timeline "planned". Fix: "name 23 February 2027 as the certificate deadline; start moving off P-256 and Ed25519 now".'
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-31/us-agencies-name-public-key-algorithms-to-migrate-first
  claim_id: 6483f8c436
  url_or_quote: '"Edge does the same, including WebView2 apps" (https://blogs.windows.com/msedgedev/2026/12/04/post-quantum-certificate-changes-coming-to-microsoft-edge/)'
  summary: '"The same" follows Chrome''s sentence, so it carries the exemption "locally trusted private PKIs are not blocked" over to Edge. The Edge post states no such exemption and says "Edge will stop trusting any site certificate that chains to a CA with an ECDSA P-256 key". A team with an internal P-256 CA could wrongly assume Edge is unaffected. Fix: "Edge stops trusting P-256 CA chains from the same date, including in WebView2 apps; its post states no private-PKI exemption."'
- code: F3
  category: claim-not-supported
  class: revision
  entry: 2026-12-31/us-agencies-name-public-key-algorithms-to-migrate-first
  claim_id: eb82a3677c
  url_or_quote: '"BSI advises replacing 256-bit curves and sees no acute danger ([BSI, 2026-12-15])"'
  summary: 'The 256-bit replacement advice is not in the 15 December text: it sits under "Update vom 18. Dezember 2026" on the page. The clause names no revision, so it dates the advice to 15 December. Fix: "BSI''s 18 December update advises replacing 256-bit curves ...".'
- code: F8
  category: needs-more-research
  entry: 2026-12-31/us-agencies-name-public-key-algorithms-to-migrate-first
  url_or_quote: 'action: "Inventory every public TLS chain, root included, for ECDSA P-256 CA keys" / headline: "Check public TLS chains ..."'
  summary: 'Misses who else is exposed. The cited BSI page tells Windows IT and application owners to check whether applications rely on Windows for certificate validation and need a path to a public P-256 root ("Windows IT- und Anwendungsverantwortliche sollten schnellstmöglich prüfen, ob Anwendungen ... einen Pfad zu einer öffentlichen P-256-Root-CA benötigen"). The Microsoft removal hits Windows clients and apps, not only your own servers'' chains. Fix: extend the action or the Exposure line with that check.'
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-31/ncsc-nl-ai-tool-probing-of-account-onboarding-apis-at-dutch
  claim_id: f9ee831631
  url_or_quote: '"Attackers use AI tools such as [ARTEX] to register customer accounts through APIs, skip onboarding steps through a hidden function and probe systems."'
  summary: 'Attempts are stated as done: NCSC-NL says "aanvallers proberen met behulp van AI-tools zoals ARTEX nieuwe klantaccounts te registreren, onboardingflows te omzeilen en systemen te verkennen" and "In veel gevallen zijn de aanvallen niet succesvol". Fix: "Attackers try to ... ; NCSC-NL says many attempts fail."'
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-31/ncsc-nl-ai-tool-probing-of-account-onboarding-apis-at-dutch
  claim_id: 12aa3d08bd
  url_or_quote: '"Municipalities found other ways to pay" (https://www.binnenlandsbestuur.nl/financien/liveblog-bng-bank-ook-woensdag-nog-geen-herstel-verwacht)'
  summary: 'The page is narrower and hedged: "Inmiddels hebben veel gemeenten een manier gevonden om het geld toch over te kunnen maken, zo lijkt het" and "Veel gemeenten melden inmiddels een oplossing te hebben gevonden". Fix: "Many municipalities report having found other ways to pay."'
- code: F8
  category: needs-more-research
  entry: 2026-12-31/ncsc-nl-ai-tool-probing-of-account-onboarding-apis-at-dutch
  url_or_quote: '"**Detection:** registration and onboarding endpoint logs for bursts per IP address or device, accounts created without a valid identity check, and temporary e-mail accounts"'
  summary: 'Drops the one distinctive sign on the cited NCSC-NL page: "Soms worden e-mailadressen met daarin namen van medewerkers met vakspecifieke kennis gebruikt (bijv. naam met een cijfer erachter)", that is, sign-ups with addresses built from names of staff with specialist knowledge, often followed by a digit. A defender can match this against staff names. Add it to the Detection line.'
- code: F11
  category: editorial-advisory
  entry: 2026-12-31/ncsc-nl-ai-tool-probing-of-account-onboarding-apis-at-dutch
  url_or_quote: 'regions: [europe, switzerland]'
  summary: No cited page and no sentence of the entry names Switzerland. NCSC-NL says other sectors without naming a country. Drop "switzerland" unless the tag is meant as constituency relevance.
- code: F11
  category: editorial-advisory
  entry: 2026-12-31/ncsc-nl-ai-tool-probing-of-account-onboarding-apis-at-dutch
  url_or_quote: 'references: "2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net"'
  summary: 'Neither the body nor any cited page connects the Dutch activity to NemesIIS or CVE-2026-142748: the only shared element is the ARTEX tool. A related link suggests a connection nobody states. Drop it and keep the ARTEX reference.'
- code: F11
  category: editorial-advisory
  entry: 2026-12-31/mobiliar-raises-data-exposure-to-nearly-700-000-customers
  url_or_quote: 'sourcing_note: "Both reports relay Mobiliar''s own release, which no transport could read."'
  summary: '"No transport could read" is fetch workflow language in a reader-facing field. Fix: "Both reports rest on Mobiliar''s own statements. The company release itself was not available."'
- code: F4
  category: hallucinated-fact
  entry: 2026-12-31/mobiliar-raises-data-exposure-to-nearly-700-000-customers
  claim_id: f64e5053fd
  url_or_quote: 'techniques: [T1190]'
  summary: '(low confidence) Neither cited page states a flaw or exploitation: cash.ch reports "ungewöhnliche Zugriffe auf eine technische Schnittstelle zur Kundenidentifikation", SRF names no method. Netzwoche of 11 December (https://www.netzwoche.ch/news/2026-12-11/mobiliar-sperrt-kundenportal-und-app-nach-cyberangriff, not cited) reports the restriction lasting until the "Sicherheitslücke" is closed. Cite it or drop T1190.'
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-31/mobiliar-raises-data-exposure-to-nearly-700-000-customers
  claim_id: 6cac882ee4
  url_or_quote: '"names, customer numbers and e-mail addresses could be viewed, in some cases also contract and claims documents"'
  summary: '(low confidence) The page bounds this "nach aktuellem Kenntnisstand" (as far as currently known). "The insurer now says" carries the date but not that the scope is provisional, after the count already rose from 10,000 to 700,000. Fix: add "on current knowledge".'
- code: F8
  category: needs-more-research
  class: version
  entry: 2026-12-25/cve-2026-126983-windows-smb-signing-nonce-reuse-with-no
  url_or_quote: '"Debian has a bookworm fix for the Samba side of this flaw, samba 2:4.17.12+dfsg-0+deb12u5" / actions[1] "(Debian bookworm 2:4.17.12+dfsg-0+deb12u5)"'
  summary: The cited Debian tracker page also lists the trixie fix, "samba | source | trixie | 2:4.22.11+dfsg-0+deb13u2 | DSA-6701-1". A Debian 13 admin reading only bookworm and upstream 4.25.3, 4.24.10, 4.23.14 cannot tell that the 4.22 package is fixed. Add the trixie version to the action, cves[].fixed and the section.
```

## Retro

The worst defects sat in unchanged sentences and the title of updated entries, which have no scope row; a row for each unchanged sentence that cites a page a new source or revision note supersedes would surface them without a full read.
mobiliar.ch and the Debian LTS announcement are walled to every transport; the BSI WID advisory already cached was the only way to date DLA-5016-1.
