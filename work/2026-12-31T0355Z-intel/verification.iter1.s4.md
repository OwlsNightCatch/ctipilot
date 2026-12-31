**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-31T05:08:05Z · ended_at=2026-12-31T05:15:45Z · duration_seconds=460

## Verification report: 2026-12-31T0355Z-intel (iter1.s4, role first)

### F3 Citation does not support the claim

#3 · 2026-12-29/city-of-lausanne-detected-a-cyberattack-website-and-velobox · claim 9aa6114cea · "Lausanne now confirms personal data was stolen: expect notifications and phishing that uses it; external access stays closed."
  The change line is wider than its section. Neither the section nor blue News or watson says anything about phishing: blue News says affected people will be notified, watson says the criminals threaten to publish the data. Fix: "expect notifications to affected people; the group threatens to publish the data", or add a cited phishing statement to the section.
  class: modality

#4 · 2026-12-24/starface-phone-systems-takeover-without-login-hotfixes-do · claim 3ae2f7332e · "STARFACE's partners now have clean-up modules ... ([STARFACE, 2026-12-23])"
  The clean-up modules are the current state of a page revised in place ("23. Dezember 2026 | Aktualisiert am 30. Dezember 2026", modified 2026-12-30). The clause is labelled 2026-12-23 and names no revision, so it reads as said on 23 December. Fix: "STARFACE's page, updated 30 December 2026, says its partners now have ...".
  class: revision

#5 · 2026-12-31/cve-2026-113588-redcap-unauthenticated-visitors-can-be · claim b086673c40 · "CERT Polska coordinated the disclosure; CCB Belgium relays it and states the scores."
  CCB Belgium states one score only ("CVE/CVSS: CVE-2026-113588: 9.2"), none for the other flaws. Fix: "states the score of CVE-2026-113588".
  class: scope

#6 · 2026-12-31/hyflock-ransomware-intrusion-from-a-fortigate-vpn-account · claim 68484564cb · "DCSync from hosts that are not domain controllers"
  The cited page's sign is account-based, not host-based: event 4662, replication rights "used by an account that is not a domain controller". Fix: "DCSync (event 4662 replication rights) by accounts that are not domain controllers".
  class: scope

### F4 Unsupported / hallucinated facts

#1 · 2026-12-29/cve-2026-145722-and-cve-2026-145723-systancia-cyberelements · "Defender takeaway: treat a mediation server that was reachable before patching as possibly compromised, because the chain ends in root and no compromise check is published."
  The takeaway is now false against this fire's own section and action. NCSC Switzerland post 13426 (read fresh) publishes a check: "Review gateway logs and changes since early December 2026. Check the zope-owned, root-executed systemd script for unauthorized modifications." What it says is missing is indicators ("no IOCs have been published"). Fix: replace "no compromise check is published" with "no indicators are published".
  class: fix

#2 · 2026-12-29/city-of-lausanne-detected-a-cyberattack-website-and-velobox · "sourcing_note: "Press relays of one city statement; the group's claim is not confirmed.""
  Superseded by this fire. The sources now relay two city statements: Monday 28 December (swissinfo, Le Matin) and Wednesday 30 December (blue News, watson: "wie die Stadt am Mittwoch mitteilte"). The Wasp attribution is watson's own reporting, not a city statement. Fix: "Press relays of two city statements; the Wasp attribution comes from press reporting and is not confirmed by the city."
  class: count

### F5 Claims missing inline citation

#7 · 2026-12-31/cve-2026-113588-redcap-unauthenticated-visitors-can-be · claim e467cd0c8c · "REDCap is a web platform for research data capture."
  Minor. Neither CERT Polska nor CCB says what REDCap is, so the covering citation does not carry the sentence. Fix: cite the vendor page https://projectredcap.org/ (read now: "Surveys Multi-site studies Secure data collection") or drop the sentence.
  class: uncited

### F8 Needs more research

#8 · 2026-12-31/cve-2026-113588-redcap-unauthenticated-visitors-can-be · claim 1c19285c80 · "Through that flaw, the SQL injection CVE-2026-113590 and the configuration write CVE-2026-113586 also need no account"
  The summary says three further flaws become reachable without login, but the body and cves[] name two. The missing one, CVE-2026-113591 (CERT Polska), lets the same unauthenticated attacker retrieve the protected-patient list with MRNs and patient IDs and delete entries, in EHR-configured projects. This changes the data-exposure decision for hospitals. Fix: add it to that sentence and to cves[] (fixed 17.5.1, cvss null).
  class: count

#9 · 2026-12-29/city-of-lausanne-detected-a-cyberattack-website-and-velobox · "On 30 December 2026 the city confirmed that personal data was exfiltrated"
  Dropped limit: blue News says the city confirmed the theft "sans donner de précision sur leur nature et leur volume". Without it a reader cannot tell who is exposed, and the takeaway's "against residents and staff" suggests a known population. Fix: add "without saying what data or how much" to that sentence (and to the section).
  class: scope

#10 · 2026-12-31/hyflock-ransomware-intrusion-from-a-fortigate-vpn-account · "Ransom-ISAC analysed an exposed server holding a CyberStrikeAI project of the Hyflock ransomware-as-a-service"
  Title, summary and body never say that CyberStrikeAI is an AI attack platform, which is the transferable ground for an intrusion at Mexican energy bodies (the page: "Treat an AI attack platform as fast"; "The whole intrusion ran from one CyberStrikeAI project, an AI attack platform"). Without it the six-day tempo has no lesson. Fix: "a project of CyberStrikeAI, an AI attack platform that ran the intrusion", and say so in the summary.
  class: attribution

#11 · 2026-12-31/hyflock-ransomware-intrusion-from-a-fortigate-vpn-account · claim c8966dd85c · "A public exploit kit for two old FortiOS SSL-VPN flaws was run against one firewall with no success shown"
  The reader cannot check exposure without the ids. The page names CVE-2024-21762 and CVE-2023-27997. Fix: "the FortiOS SSL-VPN flaws CVE-2024-21762 and CVE-2023-27997" (with cves[] records if the schema requires them).
  class: fix

#12 · 2026-12-29/cve-2026-145722-and-cve-2026-145723-systancia-cyberelements · "NCSC Switzerland advises reviewing gateway logs and changes since early December 2026"
  This fire added NCSC Switzerland as a source but dropped its interim mitigation from the same list: "Temporary: Restrict network access to the mediation server to trusted networks only." It changes what a team does when it cannot patch at once, above all on unsupported releases. Fix: add it to the first action or the section.
  class: fix

#13 · 2026-12-24/starface-phone-systems-takeover-without-login-hotfixes-do · "STARFACE's partners now have clean-up modules that remove the malware known so far"
  Low. The same vendor page says who must act: "Die Installation und Überprüfung erfolgen ausschließlich durch den betreuenden IT-Dienstleister" and urges all customers to contact their STARFACE partner now. The entry never tells a customer to call the partner. Fix: add to the section "STARFACE says installation and checks are done only by the partner, so customers should contact theirs".
  class: actions

### F9 Surface contradiction

#14 · 2026-12-29/cve-2026-145722-and-cve-2026-145723-systancia-cyberelements · "title: ... chained to root (CVSS 9.3)"
  Low impact. The NCSC Switzerland post this fire added says of CVE-2026-145722: "CVSS4.0: 9.3 ... Orange rates it CVSS3.1 9.8, and the CVE record lists CVSS4.0 10.0" (the CNA record does show 10.0). The entry states 9.3 (Systancia, Orange advisory 171) and resolves the difference silently. Fix: one clause citing NCSC, keeping 9.3.
  class: cvss

### F11 Editorial / less-is-more flags

#16 · 2026-12-29/city-of-lausanne-detected-a-cyberattack-website-and-velobox · "On 30 December 2026 the city confirmed that personal data was exfiltrated ... / Lausanne confirmed on 30 December 2026 that personal data was exfiltrated ..."
  The rewritten main paragraph and the new section state the same facts (confirmation, notification, closed access, Wasp threat) almost word for word; trim the main paragraph this fire wrote. Also the summary's "keeps all external internet access closed" adds "internet" to the sources' "all external access" ("tous les accès externes").

#17 · 2026-12-29/cve-2026-145722-and-cve-2026-145723-systancia-cyberelements · claim 526b1b8d36 · "Review mediation-server gateway logs and changes back to early December, not only after patching."
  "Not only after patching" is unclear (the earlier action already covered servers reachable before patching): say "also on servers already patched". The second Detection bullet repeats the section and actions[1] word for word; cut it.

#18 · 2026-12-31/hyflock-ransomware-intrusion-from-a-fortigate-vpn-account · "print jobs sent to printers from servers"
  The body never says the operator printed its ransom note on the victim's printer, so this Detection sign has no reason a reader can see. Add "and printed the ransom note" to the narrative.

### F18 Action-item discipline

#15 · 2026-12-31/cve-2026-113588-redcap-unauthenticated-visitors-can-be · claim 165e5a1abe · "where an LTS branch cannot move, ask the vendor whether it receives the fix and restrict survey URLs until then"
  No cited page (nor the CVE record) mentions any LTS branch or a backport question. CERT Polska says "All before 17.5.1". The clause is conditional and tells the reader to ask a question the entry cannot support. Fix: "Upgrade every REDCap instance to 17.5.1 or later; until then, restrict access to survey URLs."
  class: actions

### Verdict

NEEDS_FIXES (truth: 6, editorial: 9, advisory: 3)

Coverage: no missed angle found (shard s4; whole-run checks 19 and 20 belong to shard s1)
Claims: 52 in scope, 52 with a verdict row (F18 1, F3 4, F5 1, ok 46)

### Findings summary (machine-readable)

```yaml
- code: F4
  category: hallucinated-fact
  class: fix
  entry: 2026-12-29/cve-2026-145722-and-cve-2026-145723-systancia-cyberelements
  url_or_quote: "Defender takeaway: treat a mediation server that was reachable before patching as possibly compromised, because the chain ends in root and no compromise check is published."
  summary: >-
    The takeaway is now false against this fire's own section and action. NCSC Switzerland post 13426 (read fresh) publishes a check:
    "Review gateway logs and changes since early December 2026. Check the zope-owned, root-executed systemd script for unauthorized
    modifications." What it says is missing is indicators ("no IOCs have been published"). Fix: replace "no compromise check is
    published" with "no indicators are published".
- code: F4
  category: hallucinated-fact
  class: count
  entry: 2026-12-29/city-of-lausanne-detected-a-cyberattack-website-and-velobox
  url_or_quote: "sourcing_note: \"Press relays of one city statement; the group's claim is not confirmed.\""
  summary: >-
    Superseded by this fire. The sources now relay two city statements: Monday 28 December (swissinfo, Le Matin) and Wednesday
    30 December (blue News, watson: "wie die Stadt am Mittwoch mitteilte"). The Wasp attribution is watson's own reporting, not a
    city statement. Fix: "Press relays of two city statements; the Wasp attribution comes from press reporting and is not confirmed
    by the city."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-29/city-of-lausanne-detected-a-cyberattack-website-and-velobox
  claim_id: "9aa6114cea"
  url_or_quote: "Lausanne now confirms personal data was stolen: expect notifications and phishing that uses it; external access stays closed."
  summary: >-
    The change line is wider than its section. Neither the section nor blue News or watson says anything about phishing: blue News
    says affected people will be notified, watson says the criminals threaten to publish the data. Fix: "expect notifications to
    affected people; the group threatens to publish the data", or add a cited phishing statement to the section.
- code: F3
  category: claim-not-supported
  class: revision
  entry: 2026-12-24/starface-phone-systems-takeover-without-login-hotfixes-do
  claim_id: "3ae2f7332e"
  url_or_quote: "STARFACE's partners now have clean-up modules ... ([STARFACE, 2026-12-23])"
  summary: >-
    The clean-up modules are the current state of a page revised in place ("23. Dezember 2026 | Aktualisiert am 30. Dezember 2026",
    modified 2026-12-30). The clause is labelled 2026-12-23 and names no revision, so it reads as said on 23 December. Fix: "STARFACE's
    page, updated 30 December 2026, says its partners now have ...".
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-31/cve-2026-113588-redcap-unauthenticated-visitors-can-be
  claim_id: "b086673c40"
  url_or_quote: "CERT Polska coordinated the disclosure; CCB Belgium relays it and states the scores."
  summary: >-
    CCB Belgium states one score only ("CVE/CVSS: CVE-2026-113588: 9.2"), none for the other flaws. Fix: "states the score of
    CVE-2026-113588".
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-31/hyflock-ransomware-intrusion-from-a-fortigate-vpn-account
  claim_id: "68484564cb"
  url_or_quote: "DCSync from hosts that are not domain controllers"
  summary: >-
    The cited page's sign is account-based, not host-based: event 4662, replication rights "used by an account that is not a domain
    controller". Fix: "DCSync (event 4662 replication rights) by accounts that are not domain controllers".
- code: F5
  category: missing-citation
  class: uncited
  entry: 2026-12-31/cve-2026-113588-redcap-unauthenticated-visitors-can-be
  claim_id: "e467cd0c8c"
  url_or_quote: "REDCap is a web platform for research data capture."
  summary: >-
    Minor. Neither CERT Polska nor CCB says what REDCap is, so the covering citation does not carry the sentence. Fix: cite the vendor
    page https://projectredcap.org/ (read now: "Surveys Multi-site studies Secure data collection") or drop the sentence.
- code: F8
  category: needs-more-research
  class: count
  entry: 2026-12-31/cve-2026-113588-redcap-unauthenticated-visitors-can-be
  claim_id: "1c19285c80"
  url_or_quote: "Through that flaw, the SQL injection CVE-2026-113590 and the configuration write CVE-2026-113586 also need no account"
  summary: >-
    The summary says three further flaws become reachable without login, but the body and cves[] name two. The missing one,
    CVE-2026-113591 (CERT Polska), lets the same unauthenticated attacker retrieve the protected-patient list with MRNs and patient IDs
    and delete entries, in EHR-configured projects. This changes the data-exposure decision for hospitals. Fix: add it to that
    sentence and to cves[] (fixed 17.5.1, cvss null).
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-12-29/city-of-lausanne-detected-a-cyberattack-website-and-velobox
  url_or_quote: "On 30 December 2026 the city confirmed that personal data was exfiltrated"
  summary: >-
    Dropped limit: blue News says the city confirmed the theft "sans donner de précision sur leur nature et leur volume". Without it a
    reader cannot tell who is exposed, and the takeaway's "against residents and staff" suggests a known population. Fix: add "without
    saying what data or how much" to that sentence (and to the section).
- code: F8
  category: needs-more-research
  class: attribution
  entry: 2026-12-31/hyflock-ransomware-intrusion-from-a-fortigate-vpn-account
  url_or_quote: "Ransom-ISAC analysed an exposed server holding a CyberStrikeAI project of the Hyflock ransomware-as-a-service"
  summary: >-
    Title, summary and body never say that CyberStrikeAI is an AI attack platform, which is the transferable ground for an intrusion
    at Mexican energy bodies (the page: "Treat an AI attack platform as fast"; "The whole intrusion ran from one CyberStrikeAI
    project, an AI attack platform"). Without it the six-day tempo has no lesson. Fix: "a project of CyberStrikeAI, an AI attack
    platform that ran the intrusion", and say so in the summary.
- code: F8
  category: needs-more-research
  class: fix
  entry: 2026-12-31/hyflock-ransomware-intrusion-from-a-fortigate-vpn-account
  claim_id: "c8966dd85c"
  url_or_quote: "A public exploit kit for two old FortiOS SSL-VPN flaws was run against one firewall with no success shown"
  summary: >-
    The reader cannot check exposure without the ids. The page names CVE-2024-21762 and CVE-2023-27997. Fix: "the FortiOS SSL-VPN
    flaws CVE-2024-21762 and CVE-2023-27997" (with cves[] records if the schema requires them).
- code: F8
  category: needs-more-research
  class: fix
  entry: 2026-12-29/cve-2026-145722-and-cve-2026-145723-systancia-cyberelements
  url_or_quote: "NCSC Switzerland advises reviewing gateway logs and changes since early December 2026"
  summary: >-
    This fire added NCSC Switzerland as a source but dropped its interim mitigation from the same list: "Temporary: Restrict network
    access to the mediation server to trusted networks only." It changes what a team does when it cannot patch at once, above all on
    unsupported releases. Fix: add it to the first action or the section.
- code: F8
  category: needs-more-research
  class: actions
  entry: 2026-12-24/starface-phone-systems-takeover-without-login-hotfixes-do
  url_or_quote: "STARFACE's partners now have clean-up modules that remove the malware known so far"
  summary: >-
    Low. The same vendor page says who must act: "Die Installation und Überprüfung erfolgen ausschließlich durch den betreuenden
    IT-Dienstleister" and urges all customers to contact their STARFACE partner now. The entry never tells a customer to call the
    partner. Fix: add to the section "STARFACE says installation and checks are done only by the partner, so customers should
    contact theirs".
- code: F9
  category: surface-contradiction
  class: cvss
  entry: 2026-12-29/cve-2026-145722-and-cve-2026-145723-systancia-cyberelements
  url_or_quote: "title: ... chained to root (CVSS 9.3)"
  summary: >-
    Low impact. The NCSC Switzerland post this fire added says of CVE-2026-145722: "CVSS4.0: 9.3 ... Orange rates it CVSS3.1 9.8, and
    the CVE record lists CVSS4.0 10.0" (the CNA record does show 10.0). The entry states 9.3 (Systancia, Orange advisory 171) and
    resolves the difference silently. Fix: one clause citing NCSC, keeping 9.3.
- code: F18
  category: action-item-discipline
  class: actions
  entry: 2026-12-31/cve-2026-113588-redcap-unauthenticated-visitors-can-be
  claim_id: "165e5a1abe"
  url_or_quote: "where an LTS branch cannot move, ask the vendor whether it receives the fix and restrict survey URLs until then"
  summary: >-
    No cited page (nor the CVE record) mentions any LTS branch or a backport question. CERT Polska says "All before 17.5.1". The clause
    is conditional and tells the reader to ask a question the entry cannot support. Fix: "Upgrade every REDCap instance to 17.5.1 or
    later; until then, restrict access to survey URLs."
- code: F11
  category: editorial-advisory
  entry: 2026-12-29/city-of-lausanne-detected-a-cyberattack-website-and-velobox
  url_or_quote: "On 30 December 2026 the city confirmed that personal data was exfiltrated ... / Lausanne confirmed on 30 December 2026 that personal data was exfiltrated ..."
  summary: >-
    The rewritten main paragraph and the new section state the same facts (confirmation, notification, closed access, Wasp threat)
    almost word for word; trim the main paragraph this fire wrote. Also the summary's "keeps all external internet access closed" adds
    "internet" to the sources' "all external access" ("tous les accès externes").
- code: F11
  category: editorial-advisory
  entry: 2026-12-29/cve-2026-145722-and-cve-2026-145723-systancia-cyberelements
  claim_id: "526b1b8d36"
  url_or_quote: "Review mediation-server gateway logs and changes back to early December, not only after patching."
  summary: >-
    "Not only after patching" is unclear (the earlier action already covered servers reachable before patching): say "also on servers
    already patched". The second Detection bullet repeats the section and actions[1] word for word; cut it.
- code: F11
  category: editorial-advisory
  entry: 2026-12-31/hyflock-ransomware-intrusion-from-a-fortigate-vpn-account
  url_or_quote: "print jobs sent to printers from servers"
  summary: >-
    The body never says the operator printed its ransom note on the victim's printer, so this Detection sign has no reason a reader
    can see. Add "and printed the ransom note" to the narrative.
```

## Retro

The Ransom-ISAC page (1,000+ lines) was the main cost; a heading and section index in the pages block would let a shard jump to the intrusion and hunting tables.
The cached Systancia extract holds only sidebar marketing text, so claims on that page cannot be settled from cache.
Scope files omit unchanged reader-facing fields of updated entries (takeaway, sourcing_note) that this fire made stale; listing them as supersession rows would surface those defects directly.
